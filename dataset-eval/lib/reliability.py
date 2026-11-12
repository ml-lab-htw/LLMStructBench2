"""Label reliability from the validation audit.

Labels are correct by construction because every email is generated from an
explicit ground-truth object, yet construction alone is not a guarantee. The
validation pipeline re-checks every case and removes or repairs any email that does
not faithfully express its object. This module reads the two audit artifacts the
pipeline writes and reports the share of cases it acted on and the reliability of
the released set.

    validation/cleaned/<level>/_clean_manifest.json   what was removed or nulled
    validation/reports/<level>_failed_cases.json      every rejected element

Both functions accept the already-loaded JSON (see loader.load_clean_manifest and
loader.load_failed_cases) and tolerate None when the pipeline has not run yet.
"""

import os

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
