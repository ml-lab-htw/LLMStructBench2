"""Load the sanitized dataset into a per-case DataFrame plus schema and audit data.

The dataset evaluated here is the validation pipeline output under
``validation/cleaned/<tag>/<scenario>/<flavour>.json``, where the tag names the
validation run of a level (``constants.VALIDATION_TAGS``). Each flavour file holds
``{scenario, run_name, total_cases, cases: [{emailText, groundTruth}]}``.

While ``validation/cleaned`` is still being generated the loader falls back to the
generator output ``json-to-mail-generator/output`` which has the identical shape.
Set the ``DQ_SOURCE_ROOT`` environment variable to force a specific root.
"""

import copy
import hashlib
import json
import os
import re
from glob import glob

import pandas as pd

from . import constants as C
from .structure import json_structure, count_null_leaves, array_lengths
from .text_metrics import message_metrics


def resolve_source_root(source_root=None):
    """Pick where to read the per-case dataset from.

    Priority: explicit argument, then ``DQ_SOURCE_ROOT``, then the cleaned dataset
    if it exists, otherwise the generator output. Returns (path, label) where label
    is "cleaned", "generator", or "custom" so notebooks can state their source.
    """
    if source_root:
        return source_root, "custom"
    env = os.environ.get(C.SOURCE_ROOT_ENV)
    if env:
        return env, "custom"
    if os.path.isdir(C.CLEANED_ROOT) and glob(os.path.join(C.CLEANED_ROOT, "*", "*", "*.json")):
        return C.CLEANED_ROOT, "cleaned"
    return C.GENERATOR_ROOT, "generator"


def default_level():
    """Dataset level the notebooks report on.

    ``DQ_LEVEL`` wins when it is set, so the evaluation can look at another dataset
    than the pipeline. Otherwise the level is the ``RUN_NAME`` that all pipeline
    stages use, taken from the environment or from the ``.env`` file in the project
    root.
    """
    level = os.environ.get(C.LEVEL_ENV) or os.environ.get(C.RUN_NAME_ENV)
    if not level and os.path.isfile(C.ENV_FILE):
        from dotenv import dotenv_values  # only this lookup needs python-dotenv
        level = dotenv_values(C.ENV_FILE).get(C.RUN_NAME_ENV)
    if not level:
        raise RuntimeError(
            f"No dataset level set. Set {C.RUN_NAME_ENV} in the .env file of the project "
            f"root (see .env.example) or the {C.LEVEL_ENV} environment variable."
        )
    return level


def _gt_key(gt):
    """Stable hash of a ground-truth object.

    Renderings of the same object share this key across flavours. Cleaning can drop
    cases, so the positional index is not a reliable join, the content hash is. A
    repaired rendering is hashed with its nulled leaves restored (``_repair_index``).
    """
    canonical = json.dumps(gt, sort_keys=True, ensure_ascii=False)
    return hashlib.sha1(canonical.encode("utf-8")).hexdigest()[:12]


_PATH_TOKEN = re.compile(r"([^.\[\]]+)|\[(\d+)\]")


def _repair_index(root, level):
    """Leaves the cleaner nulled, keyed by (scenario/flavour.json, cleaned case index).

    A repair nulls an omitted optional leaf in a single rendering, which changes the
    content hash of that rendering only. The manifest records the original value and
    the source case index, so the original object can be restored for the join. The
    cleaned index is the source index minus the removed cases that preceded it.
    """
    path = os.path.join(root, level, "_clean_manifest.json")
    if not os.path.isfile(path):
        return {}
    with open(path, "r", encoding="utf-8") as fh:
        manifest = json.load(fh)
    out = {}
    for entry in manifest.get("files", []):
        removed = entry.get("removed_cases", [])
        for edit in entry.get("nulled", []):
            idx = edit["case_id"] - sum(r < edit["case_id"] for r in removed)
            out.setdefault((entry["file"], idx), []).append((edit["key"], edit["value"]))
    return out


def _restore_leaves(gt, edits):
    """Copy of ``gt`` with the nulled leaves set back to their original values."""
    gt = copy.deepcopy(gt)
    for path, value in edits:
        tokens = [int(i) if i else k for k, i in _PATH_TOKEN.findall(path)]
        node = gt
        for t in tokens[:-1]:
            node = node[t]
        node[tokens[-1]] = value
    return gt


def _level_dirs(root, label, levels=None):
    """(level, directory) pairs under a source root.

    The cleaned dataset holds one directory per validation run, named by its tag
    (``C.validation_tag``), the generator output one directory per level. Rows are
    labelled with the level in both cases.
    """
    present = {d for d in os.listdir(root) if os.path.isdir(os.path.join(root, d))}
    if label == "cleaned":
        wanted = levels if levels is not None else [lv for lv in C.LEVELS if C.validation_tag(lv) in present]
        pairs = [(lv, C.validation_tag(lv)) for lv in wanted]
    else:
        wanted = levels if levels is not None else sorted(present)
        pairs = [(lv, lv) for lv in wanted]
    return [(lv, d) for lv, d in pairs if d in present]


def load_dataset(levels=None, source_root=None):
    """Read every flavour file into one row per email.

    Columns: level, scenario, flavour, length, chaos, case_idx, object_key,
    email_text, gt, then structural features (L, D, A, total_keys), the realized
    null-leaf count and max array length, and text features (chars, words, tokens, lines,
    sentences). One row is one rendering of one ground-truth object.
    """
    root, label = resolve_source_root(source_root)
    if not os.path.isdir(root):
        raise FileNotFoundError(f"Dataset source not found: {root}")

    rows = []
    for level, run_dir in _level_dirs(root, label, levels):
        repairs = _repair_index(root, run_dir)
        for path in sorted(glob(os.path.join(root, run_dir, "*", "*.json"))):
            base = os.path.basename(path)
            if base.startswith("_"):
                continue  # skip manifests and other underscore-prefixed files
            with open(path, "r", encoding="utf-8") as fh:
                payload = json.load(fh)
            scenario = payload.get("scenario") or os.path.basename(os.path.dirname(path))
            flavour = base[: -len(".json")]
            length, chaos = C.parse_flavour(flavour)
            rel = f"{os.path.basename(os.path.dirname(path))}/{base}"
            for idx, case in enumerate(payload.get("cases", []) or []):
                gt = case.get("groundTruth")
                email = case.get("emailText") or ""
                struct = json_structure(gt) if gt is not None else {"L": 0, "D": 0, "A": 0, "total_keys": 0}
                lengths = array_lengths(gt) if gt is not None else []
                text = message_metrics(email)
                rows.append({
                    "level": level,
                    "scenario": scenario,
                    "flavour": flavour,
                    "length": length,
                    "chaos": chaos,
                    "case_idx": idx,
                    # a repaired rendering joins its object via the pre-repair content
                    "object_key": _gt_key(_restore_leaves(gt, repairs.get((rel, idx), [])))
                                  if gt is not None else None,
                    "email_text": email,
                    "ground_truth": gt,
                    "L": struct["L"],
                    "D": struct["D"],
                    "A": struct["A"],
                    "total_keys": struct["total_keys"],
                    "n_null_leaves": count_null_leaves(gt) if gt is not None else 0,
                    "max_array_len": max(lengths) if lengths else 0,
                    **text,
                })

    df = pd.DataFrame(rows)
    if df.empty:
        return df
    df["length"] = pd.Categorical(df["length"], categories=C.LENGTH_ORDER, ordered=True)
    df["chaos"] = pd.Categorical(df["chaos"], categories=C.CHAOS_ORDER, ordered=True)
    df["flavour"] = pd.Categorical(df["flavour"], categories=C.FLAVOUR_ORDER, ordered=True)
    df["source_label"] = label
    return df


def load_schemas():
    """Map each scenario to its JSON Schema.

    Schema file names are matched case-insensitively.
    """
    by_lower = {}
    for path in glob(os.path.join(C.SCHEMA_DIR, "*.json")):
        name = os.path.basename(path)[: -len(".json")]
        with open(path, "r", encoding="utf-8") as fh:
            by_lower[name.lower()] = json.load(fh)
    return {s: by_lower[s.lower()] for s in C.SCENARIOS if s.lower() in by_lower}


def load_validation_config():
    """The validation field-type map (scenario -> type -> field names)."""
    if not os.path.isfile(C.VALIDATION_CONFIG):
        return {}
    with open(C.VALIDATION_CONFIG, "r", encoding="utf-8") as fh:
        return json.load(fh)


def load_clean_manifest(level):
    """The cleaning manifest of the validation run of a level, or None if cleaning has not run yet."""
    path = os.path.join(C.CLEANED_ROOT, C.validation_tag(level), "_clean_manifest.json")
    if not os.path.isfile(path):
        return None
    with open(path, "r", encoding="utf-8") as fh:
        return json.load(fh)


def load_failed_cases(level):
    """The failed-case audit log of the validation run of a level, or None if not present."""
    path = os.path.join(C.REPORTS_DIR, f"{C.validation_tag(level)}_failed_cases.json")
    if not os.path.isfile(path):
        return None
    with open(path, "r", encoding="utf-8") as fh:
        return json.load(fh)


def load_decisions(level):
    """The decision log of the model stage of the validation run of a level, or None if not present."""
    path = os.path.join(C.REPORTS_DIR, f"{C.validation_tag(level)}_decisions.json")
    if not os.path.isfile(path):
        return None
    with open(path, "r", encoding="utf-8") as fh:
        return json.load(fh)


def available_levels(source_root=None):
    """Levels present under the resolved dataset source."""
    root, label = resolve_source_root(source_root)
    if not os.path.isdir(root):
        return []
    return [lv for lv, _ in _level_dirs(root, label)]
