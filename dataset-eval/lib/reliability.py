"""Label reliability from the validation audit.

The label of an email is fixed before its text is written, because every email is
generated from an explicit ground-truth object. A label can then be wrong only when
the email fails to express its object. The validation pipeline checks every case and
removes or repairs an email that fails. This module reads the audit artifacts the
pipeline writes and reports the share of cases it acted on. It also runs a negative
control of the rule stage, which measures how often the rules accept a value that
the email was not written from, the provoked mismatches.

    validation/cleaned/<tag>/_clean_manifest.json     what was removed or nulled
    validation/reports/<tag>_failed_cases.json        every rejected element

Both functions accept the already-loaded JSON (see loader.load_clean_manifest and
loader.load_failed_cases) and tolerate None when the pipeline has not run yet.
"""

import importlib.util
import json
import os
import re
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
    enum_first_match_share is the share of the enums for which the first blind read
    of the enum judge named the expected value, and enum_rejected counts the enums
    that the judge still did not confirm after its recovery read.
    """
    if not decisions or not n_values:
        return None
    rows = decisions.get("decisions", [])
    booleans = [r for r in rows if r.get("type") == "boolean"]
    expected_false = [r for r in booleans if r.get("value") is False]
    evidence_only = [r for r in expected_false if r.get("accepted") and not r.get("evidence_found")]
    enums = [r for r in rows if r.get("type") == "enum"]
    enum_first_match = [r for r in enums if str(r.get("enum_first_choice")) == str(r.get("value")).strip()]
    return {
        "values": int(n_values),
        "model_decided": len(rows),
        "rule_settled": int(n_values) - len(rows),
        "rule_settled_share": (int(n_values) - len(rows)) / int(n_values),
        "booleans": len(booleans),
        "false_booleans": len(expected_false),
        "false_boolean_evidence_only": len(evidence_only),
        "false_boolean_evidence_only_share": len(evidence_only) / len(expected_false) if expected_false else 0.0,
        "enums": len(enums),
        "enum_first_match": len(enum_first_match),
        "enum_first_match_share": len(enum_first_match) / len(enums) if enums else 0.0,
        "enum_rejected": sum(1 for r in enums if not r.get("accepted")),
    }


# Value types that the rule stage decides, in the order of their priority. Booleans and
# enums are left out, because the validator passes them to the model without any rule
# (MODEL_DECIDED_TYPES of the validation handler).
RULE_TYPES = ["name", "mail", "date", "time", "price", "number", "count",
              "currency", "iban", "text"]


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


def _field_values(node, out, field=None):
    """Map every field name to the non-null scalar values it holds in ``node``.

    A scalar item of an array belongs to the field of its array, as in the
    validator, so ``attendees`` collects the names of all attendees.
    """
    if isinstance(node, dict):
        for k, v in node.items():
            _field_values(v, out, str(k))
    elif isinstance(node, list):
        for v in node:
            _field_values(v, out, field)
    elif node is not None and field is not None:
        out.setdefault(field, []).append(node)
    return out


def _words(value):
    """The lower-case words of a value, split at every character that is not a letter or digit."""
    return {w for w in re.split(r"[\W_]+", str(value).lower()) if w}


# Value types whose values are words, for which a shared word already counts as an
# overlap. For the other types, such as dates or prices, a shared digit group is
# common and harmless, so only an equal value counts.
WORD_TYPES = {"text"}


def _overlaps(candidate, value_type, own_values, own_field_values):
    """Whether a candidate value overlaps the own target of an email.

    A candidate overlaps when it equals any value of the own target, compared without
    regard to case. For a text field it also overlaps when it shares a word with a
    value that the own target holds in the same field. Such a value could be stated in
    the email without being wrong, so it cannot serve as a provoked mismatch.
    """
    if json.dumps(candidate, ensure_ascii=False).lower() in own_values:
        return True
    if value_type in WORD_TYPES:
        own_words = set().union(*(_words(v) for v in own_field_values)) if own_field_values else set()
        if _words(candidate) & own_words:
            return True
    return False


def _mismatch_target(node, handler, pools, own_values, own_fields, rng, dropped, field=None):
    """A copy of ``node`` in which every non-null value that the rules decide is replaced.

    Each value is replaced by a value drawn at random from ``pools[field]``, the values
    that the same field takes in the objects of the scenario, among those that do not
    overlap the own target. A value without such a candidate becomes ``None`` and is
    counted in ``dropped``. Values of the types that the validator passes to the model
    stay as they are.
    """
    if isinstance(node, dict):
        return {k: _mismatch_target(v, handler, pools, own_values, own_fields, rng, dropped, str(k))
                for k, v in node.items()}
    if isinstance(node, list):
        return [_mismatch_target(v, handler, pools, own_values, own_fields, rng, dropped, field) for v in node]
    if node is None or isinstance(node, bool) or field is None:
        return node
    value_type = handler.get_key_type(field)
    if value_type not in RULE_TYPES:
        return node
    own_field_values = own_fields.get(field, [])
    candidates = [c for c in pools.get(field, [])
                  if not _overlaps(c, value_type, own_values, own_field_values)]
    if not candidates:
        dropped[value_type] = dropped.get(value_type, 0) + 1
        return None
    return candidates[int(rng.integers(len(candidates)))]


def negative_control(df, validation_config, seed=0):
    """Positive and negative control of the rule stage, per value type.

    ``df`` is the per-email frame of ``load_dataset`` and ``validation_config`` the
    field-type map of the validator. Every email is checked twice with the rule stage
    of the pipeline.

    Only the value types of ``RULE_TYPES`` are counted. Booleans and enums are left
    out, because the validator passes them to the model without any rule.

    The positive control checks the email against its own target. ``own_matched``
    counts the non-null values of the target that the rules match in the email, the
    true positives of the rules. The remaining values are the ones the pipeline passes
    to the model.

    The negative control checks the same email against a mismatch target. It keeps
    the structure of the own target and replaces every counted value by a provoked
    mismatch, a value drawn at random with ``seed`` from the values that the same
    field takes in the other objects of the scenario. Only candidates that do not overlap the own target are
    drawn (see ``_overlaps``), so the email was not written from any value of the
    mismatch target, and the rules should match none of them. ``mismatch_accepted``
    counts the mismatches that the rules match nevertheless, the false positives of
    the rules. A mismatch can occur in an email by coincidence, for example a common
    department name or a round clock time, so the accepted share is an upper bound of
    the false acceptance rate of the rules. A value for which no candidate exists is
    left out and counted in ``n_no_mismatch``.

    Returns one row per value type with n_own, own_matched, own_matched_share,
    n_mismatch, mismatch_accepted, mismatch_accepted_share, and n_no_mismatch, in the
    order of ``RULE_TYPES``.
    """
    handler_cls = _rule_validator_class()
    model_decided = set(getattr(handler_cls, "MODEL_DECIDED_TYPES", {"boolean"}))
    if model_decided & set(RULE_TYPES):
        raise ValueError(f"RULE_TYPES holds types the validator passes to the model: {model_decided & set(RULE_TYPES)}")
    rng = np.random.default_rng(seed)
    counts = {t: {"n_own": 0, "own_matched": 0, "n_mismatch": 0, "mismatch_accepted": 0}
              for t in RULE_TYPES}
    dropped = {}

    def checked_leaves(handler, target, email):
        """(type, value, matched) of every non-null leaf of ``target`` that the rules decide."""
        handler.validate_recursive(target, email, mask_output=False)
        missing = {m.key for m in handler.missing_elements}
        leaves = []
        handler._collect_leaves(target, leaves)
        return [(t, v, key not in missing) for key, v, t, _ in leaves
                if v is not None and t in counts]

    order = df.sort_values(["scenario", "flavour", "case_idx"])
    for scenario, group in order.groupby("scenario", sort=True, observed=True):
        handler = handler_cls(validation_config[scenario])
        objects = {}
        for key, gt in zip(group["object_key"], group["ground_truth"]):
            objects.setdefault(key, gt)
        pools = {}
        for gt in objects.values():
            for field, values in _field_values(gt, {}).items():
                pools.setdefault(field, set()).update(json.dumps(v, ensure_ascii=False) for v in values)
        pools = {f: [json.loads(v) for v in sorted(vs)] for f, vs in pools.items()}
        for gt, email in zip(group["ground_truth"], group["email_text"]):
            for t, _, matched in checked_leaves(handler, gt, email):
                counts[t]["n_own"] += 1
                counts[t]["own_matched"] += int(matched)
            mismatch = _mismatch_target(gt, handler, pools, _scalar_values(gt, set()),
                                        _field_values(gt, {}), rng, dropped)
            for t, _, matched in checked_leaves(handler, mismatch, email):
                counts[t]["n_mismatch"] += 1
                counts[t]["mismatch_accepted"] += int(matched)

    frame = pd.DataFrame.from_dict(counts, orient="index").rename_axis("type").reset_index()
    frame["n_no_mismatch"] = frame["type"].map(dropped).fillna(0).astype(int)
    frame = frame[frame["n_own"] + frame["n_mismatch"] > 0].reset_index(drop=True)
    frame["own_matched_share"] = frame["own_matched"] / frame["n_own"].where(frame["n_own"] > 0)
    frame["mismatch_accepted_share"] = frame["mismatch_accepted"] / frame["n_mismatch"].where(frame["n_mismatch"] > 0)
    return frame
