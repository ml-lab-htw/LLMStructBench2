"""Label reliability from the validation audit.

The label of an email is fixed before its text is written, because every email is
generated from an explicit ground-truth object. A label can then be wrong only when
the email fails to express its object. The validation pipeline checks every case and
removes or repairs an email that fails. This module reads the audit artifacts the
pipeline writes and reports the share of cases it acted on. It also runs a negative
control of the rule stage, which measures how often the rules accept a value that
the email was not written from.

    validation/cleaned/<level>/_clean_manifest.json   what was removed or nulled
    validation/reports/<level>_failed_cases.json      every rejected element

Both functions accept the already-loaded JSON (see loader.load_clean_manifest and
loader.load_failed_cases) and tolerate None when the pipeline has not run yet.
"""

import importlib.util
import json
import os
import sys

import numpy as np
import pandas as pd

from . import constants as C


def removal_summary(manifest):
    """The two label-reliability quantities, from the manifest.

    These are the share of cases the pipeline removed and the reliability of the
    released set that remains. Both follow from the cleaning manifest alone.

    A case the validator flagged is either removed (mode remove, or a null-mode case
    that could not be safely repaired) or repaired by nulling an omitted optional
    field (mode null). The released set is the kept cases.

    Returns a dict with:
      total, cases_kept, cases_removed, cases_repaired, fields_nulled
      removal_share        cases_removed / total
      released_reliability share of the released set that needed no repair,
                           (cases_kept - cases_repaired) / cases_kept
      generation_reliability share of all generated cases the validator passed
                           with no action, (total - removed - repaired) / total

    Returns None when no manifest exists.
    """
    if not manifest:
        return None
    kept = manifest.get("cases_kept", 0)
    removed = manifest.get("cases_removed", 0)
    total = kept + removed
    repaired = 0
    for entry in manifest.get("files", []) or []:
        repaired += len({n.get("case_id") for n in entry.get("nulled", []) or []})
    return {
        "mode": manifest.get("mode"),
        "total": total,
        "cases_kept": kept,
        "cases_removed": removed,
        "cases_repaired": repaired,
        "fields_nulled": manifest.get("fields_nulled", 0),
        "removal_share": (removed / total) if total else 0.0,
        "released_reliability": ((kept - repaired) / kept) if kept else float("nan"),
        "generation_reliability": ((total - removed - repaired) / total) if total else float("nan"),
    }


def changes_per_file(manifest):
    """Per-file removed, repaired, and nulled counts from a manifest.

    Returns a frame with file, scenario, flavour, n_removed, n_repaired, n_nulled.
    n_repaired counts the repaired cases and n_nulled the nulled fields, since one
    repaired case can have several fields nulled. Only files that had a change
    appear, matching what the manifest records.
    """
    if not manifest:
        return pd.DataFrame(columns=["file", "scenario", "flavour", "n_removed", "n_repaired", "n_nulled"])
    rows = []
    for entry in manifest.get("files", []) or []:
        rel = entry.get("file", "")
        scenario = rel.split("/")[0] if "/" in rel else rel
        flavour = os.path.basename(rel)[: -len(".json")] if rel.endswith(".json") else ""
        rows.append({
            "file": rel,
            "scenario": scenario,
            "flavour": flavour,
            "n_removed": len(entry.get("removed_cases", []) or []),
            "n_repaired": len({e["case_id"] for e in entry.get("nulled", []) or []}),
            "n_nulled": len(entry.get("nulled", []) or []),
        })
    return pd.DataFrame(rows)


def rejection_elements_frame(failed_cases):
    """One row per rejected element from the failed-cases audit.

    Columns: scenario, flavour, case_id, key, type, evidence_found, inconclusive,
    judgement_reason. ``inconclusive`` marks an infrastructure failure of the
    validator (its call failed) rather than a confirmed generation error.
    """
    cols = ["scenario", "flavour", "case_id", "key", "type",
            "evidence_found", "inconclusive", "judgement_reason"]
    if not failed_cases:
        return pd.DataFrame(columns=cols)
    rows = []
    for case in failed_cases.get("failed_cases", []) or []:
        for elm in case.get("rejected_elements", []) or []:
            rows.append({
                "scenario": case.get("scenario"),
                "flavour": case.get("flavour"),
                "case_id": case.get("case_id"),
                "key": elm.get("key"),
                "type": elm.get("type"),
                "evidence_found": elm.get("evidence_found"),
                "inconclusive": elm.get("inconclusive", False),
                "judgement_reason": elm.get("judgement_reason"),
            })
    return pd.DataFrame(rows, columns=cols)


def reliability_summary(failed_cases):
    """Headline reliability of the audited set.

    Returns total_cases, flagged_cases (cases with at least one rejected element),
    the released reliability (share of cases with no rejected element), and the
    split of rejected elements into confirmed errors and inconclusive validator
    failures. Returns None when no audit exists.
    """
    if not failed_cases:
        return None
    total = failed_cases.get("total_cases", 0)
    flagged = failed_cases.get("total_failed_cases", len(failed_cases.get("failed_cases", []) or []))
    elements = rejection_elements_frame(failed_cases)
    inconclusive = int(elements["inconclusive"].fillna(False).sum()) if not elements.empty else 0
    confirmed = (len(elements) - inconclusive) if not elements.empty else 0
    return {
        "total_cases": total,
        "flagged_cases": flagged,
        "released_reliability": ((total - flagged) / total) if total else float("nan"),
        "rejected_elements": len(elements),
        "confirmed_errors": confirmed,
        "inconclusive": inconclusive,
    }


def flagged_cases_frame(failed_cases):
    """One row per flagged case from the audit.

    Columns: scenario, flavour, case_id, n_rejected. A flagged case is one with at
    least one rejected element. Use this to count flagged cases per scenario or per
    flavour.
    """
    cols = ["scenario", "flavour", "case_id", "n_rejected"]
    if not failed_cases:
        return pd.DataFrame(columns=cols)
    rows = []
    for case in failed_cases.get("failed_cases", []) or []:
        rows.append({
            "scenario": case.get("scenario"),
            "flavour": case.get("flavour"),
            "case_id": case.get("case_id"),
            "n_rejected": len(case.get("rejected_elements", []) or []),
        })
    return pd.DataFrame(rows, columns=cols)


def removed_per_scenario(failed_cases):
    """Count of flagged cases per scenario from the audit."""
    frame = flagged_cases_frame(failed_cases)
    if frame.empty:
        return pd.DataFrame(columns=["scenario", "flagged_cases"])
    return (
        frame.groupby("scenario").size().reset_index(name="flagged_cases")
        .sort_values("scenario").reset_index(drop=True)
    )


def stage_shares(decisions, n_values):
    """How the two validation stages divide the values, from the decision log.

    ``decisions`` is the loaded ``<level>_decisions.json``. It lists every value that
    the rules did not settle and that the model stage therefore decided. ``n_values``
    is the number of non-null leaf values of all generated cases, which is the number
    of values that the validation checks. Returns None without a decision log.

    rule_settled_share is the share of the checked values that the rules settled.
    false_boolean_evidence_only_share is the share of the Booleans with the expected
    value false that the evidence pass accepted on its own, because it found no
    asserting language, so that the state judge was never called for them.
    """
    if not decisions or not n_values:
        return None
    rows = decisions.get("decisions", [])
    booleans = [r for r in rows if r.get("type") == "boolean"]
    expected_false = [r for r in booleans if r.get("value") is False]
    evidence_only = [r for r in expected_false if r.get("accepted") and not r.get("evidence_found")]
    return {
        "values": int(n_values),
        "model_decided": len(rows),
        "rule_settled": int(n_values) - len(rows),
        "rule_settled_share": (int(n_values) - len(rows)) / int(n_values),
        "booleans": len(booleans),
        "false_booleans": len(expected_false),
        "false_boolean_evidence_only": len(evidence_only),
        "false_boolean_evidence_only_share": len(evidence_only) / len(expected_false) if expected_false else 0.0,
    }


# Value types of the validation config in the order of their priority. Booleans are left
# out, because the rule stage never matches a Boolean.
RULE_TYPES = ["name", "mail", "date", "time", "price", "number", "count",
              "currency", "iban", "enum", "text"]


def _rule_validator_class():
    """The rule-based validator of the pipeline, loaded from ``validation/utils``.

    The negative control tests the validator itself, so it runs the released code
    and no copy of it. The module is loaded by path, because its package name
    ``utils`` is too generic to put on the import path.
    """
    name = "_dq_validation_handler"
    if name not in sys.modules:
        spec = importlib.util.spec_from_file_location(name, C.VALIDATION_RULES)
        module = importlib.util.module_from_spec(spec)
        sys.modules[name] = module
        spec.loader.exec_module(module)
    return sys.modules[name].ValidationHandler


def _scalar_values(node, out):
    if isinstance(node, dict):
        for v in node.values():
            _scalar_values(v, out)
    elif isinstance(node, list):
        for v in node:
            _scalar_values(v, out)
    elif node is not None:
        out.add(json.dumps(node, ensure_ascii=False).lower())
    return out


def negative_control(df, validation_config, seed=0):
    """Positive and negative control of the rule stage, per value type.

    ``df`` is the per-email frame of ``load_dataset`` and ``validation_config`` the
    field-type map of the validator. Every email is checked twice with the rule stage
    of the pipeline.

    The positive control checks the email against its own target. ``own_matched``
    counts the non-null, non-Boolean values of the target that the rules match in
    the email. The remaining values are the ones the pipeline passes to the model.

    The negative control checks the same email against the target of another object
    of its scenario, drawn at random with ``seed``. A value of that object is foreign
    when it does not occur among the values of the own target of the email, compared
    without regard to case. The email was not written from a foreign value, so the
    rules should not match it. ``foreign_accepted`` counts the foreign values that
    the rules match nevertheless. A foreign value can occur in an email by
    coincidence, for example a common department name or a round clock time, so the
    accepted share is an upper bound of the false acceptance rate of the rules.

    Returns one row per value type with n_own, own_matched, own_matched_share,
    n_foreign, foreign_accepted, and foreign_accepted_share, in the order of
    ``RULE_TYPES``.
    """
    handler_cls = _rule_validator_class()
    rng = np.random.default_rng(seed)
    counts = {t: {"n_own": 0, "own_matched": 0, "n_foreign": 0, "foreign_accepted": 0} for t in RULE_TYPES}

    def checked_leaves(handler, target, email):
        """(type, value, matched) of every non-null, non-Boolean leaf of ``target``."""
        handler.validate_recursive(target, email, mask_output=False)
        missing = {m.key for m in handler.missing_elements}
        leaves = []
        handler._collect_leaves(target, leaves)
        return [(t, v, key not in missing) for key, v, t, _ in leaves
                if v is not None and t != "boolean"]

    order = df.sort_values(["scenario", "flavour", "case_idx"])
    for scenario, group in order.groupby("scenario", sort=True, observed=True):
        handler = handler_cls(validation_config[scenario])
        objects = {}
        for key, gt in zip(group["object_key"], group["ground_truth"]):
            objects.setdefault(key, gt)
        keys = sorted(objects)
        for key, gt, email in zip(group["object_key"], group["ground_truth"], group["email_text"]):
            for t, _, matched in checked_leaves(handler, gt, email):
                counts[t]["n_own"] += 1
                counts[t]["own_matched"] += int(matched)
            donor = keys[int(rng.integers(len(keys) - 1))]
            if donor == key:
                donor = keys[-1]
            own_values = _scalar_values(gt, set())
            for t, v, matched in checked_leaves(handler, objects[donor], email):
                if json.dumps(v, ensure_ascii=False).lower() in own_values:
                    continue
                counts[t]["n_foreign"] += 1
                counts[t]["foreign_accepted"] += int(matched)

    frame = pd.DataFrame.from_dict(counts, orient="index").rename_axis("type").reset_index()
    frame = frame[frame["n_own"] + frame["n_foreign"] > 0].reset_index(drop=True)
    frame["own_matched_share"] = frame["own_matched"] / frame["n_own"].where(frame["n_own"] > 0)
    frame["foreign_accepted_share"] = frame["foreign_accepted"] / frame["n_foreign"].where(frame["n_foreign"] > 0)
    return frame
