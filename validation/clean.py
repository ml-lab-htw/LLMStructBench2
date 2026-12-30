import argparse
import json
import os
import re
from collections import defaultdict
from pathlib import Path
from dotenv import load_dotenv
from utils.colors import CliColors as cli
from utils.text_repair import repair_text, has_control_chars

# ============================================================================
# Cleaning the dataset based on the failed cases found by main.py.
#
# IMPORTANT: this only ever writes to validation/cleaned/. The original
# generated dataset under json-to-mail-generator/output is never modified.
#
# Two modes:
#   "remove" — drop the whole flagged case (the strictest option).
#   "null"   — null only the rejected leaf and keep the rest of the case, but
#              ONLY when it is safe to do so; otherwise fall back to removing
#              the whole case. A leaf is safe to null when ALL of these hold:
#                * case_id != 0          (the first case of a file is never edited)
#                * evidence_found == False (email truly omits the value, so
#                  null is the correct ground truth for this email)
#                * the scenario schema marks the field nullable
#                  ("type": [..., "null"]), so the edited object still
#                  validates against the schema
#                * the rejected path points at a scalar leaf (not a whole
#                  object or array item)
#              If any rejected element in a case is unsafe, the whole case is
#              removed instead.
#
# Independently of the mode, control characters that the mail generator left
# in an email through a broken escape of a typographic character are replaced
# by the intended character (utils/text_repair.py). The ground truth is not
# touched by this step.
#
# Every null edit, removal, and text repair is written to a manifest so the
# action is traceable.
# ============================================================================

# The default generator run is set once for all pipeline stages, as RUN_NAME in the
# .env file of the project root (see .env.example). --run overrides it.
load_dotenv(Path(__file__).resolve().parent.parent / ".env")
DEFAULT_RUN = os.getenv("RUN_NAME")
MODE = "null"  # "remove" or "null"

SCHEMAS_DIR = Path("../gt-generator/schemas")


# ---------------------------------------------------------------------------
# Schema helpers (only used in "null" mode)
# ---------------------------------------------------------------------------

def load_schemas(schemas_dir: Path) -> dict:
    """{lowercased_filename_stem: schema_dict} — folder names match schema files."""
    out = {}
    if not schemas_dir.exists():
        return out
    for fn in sorted(schemas_dir.glob("*.json")):
        with fn.open("r", encoding="utf-8") as f:
            out[fn.stem.lower()] = json.load(f)
    return out


def item_schema_for(scenario: str, schemas: dict):
    """A case's groundTruth is a single request object → use the inner items schema."""
    schema = schemas.get(scenario.lower())
    if schema is None:
        return None
    items = schema.get("properties", {}).get("requests", {}).get("items")
    return items if items is not None else schema


def schema_nullable(item_schema, path: str):
    """True/False if the field at `path` is/ isn't nullable, None if unresolved."""
    if item_schema is None:
        return None
    node = item_schema
    for part in path.split("."):
        base = re.match(r"^([^\[\]]*)", part).group(1)
        has_index = "[" in part
        props = node.get("properties") if isinstance(node, dict) else None
        if not props or base not in props:
            return None
        node = props[base]
        if has_index:
            node = node.get("items", {}) if isinstance(node, dict) else {}
    t = node.get("type") if isinstance(node, dict) else None
    if isinstance(t, list):
        return "null" in t
    return False


# ---------------------------------------------------------------------------
# Path navigation into a case's groundTruth
# ---------------------------------------------------------------------------

def tokenize(path: str):
    """'borrowedItems[0].quantity' → ['borrowedItems', 0, 'quantity']"""
    tokens = []
    for part in path.split("."):
        base = re.match(r"^([^\[\]]*)", part).group(1)
        if base != "":
            tokens.append(base)
        for idx in re.findall(r"\[(\d+)\]", part):
            tokens.append(int(idx))
    return tokens


def resolve_leaf(gt, path: str):
    """Return (found, value) for the leaf at `path` within `gt`."""
    node = gt
    try:
        for t in tokenize(path):
            node = node[t]
    except (KeyError, IndexError, TypeError):
        return False, None
    return True, node


def set_leaf_null(gt, path: str):
    """Set the leaf at `path` within `gt` to None (mutates `gt`)."""
    tokens = tokenize(path)
    node = gt
    for t in tokens[:-1]:
        node = node[t]
    node[tokens[-1]] = None


def safe_null_specs(case_id: int, rejected_elements: list, gt: dict, item_schema):
    """
    Return a list of {key, value} to null if EVERY rejected element in the case
    is safe to null, else None (→ remove the whole case).
    """
    if case_id == 0:
        return None  # the first case of a file is never edited
    specs = []
    for elem in rejected_elements:
        path = elem["key"]
        # email must truly omit the value (no evidence) for null to be correct
        if elem.get("evidence_found") is not False:
            return None
        # schema must allow null, otherwise the edited object would violate it
        if schema_nullable(item_schema, path) is not True:
            return None
        # must be a scalar leaf, not a whole object/array item
        found, val = resolve_leaf(gt, path)
        if not found or isinstance(val, (dict, list)):
            return None
        specs.append({"key": path, "value": elem.get("value")})
    return specs


def parse_args():
    p = argparse.ArgumentParser(description="Clean a generated dataset from the failed cases of a validation run.")
    p.add_argument("--run", default=DEFAULT_RUN,
                   help="generator run under json-to-mail-generator/output (default: %(default)s)")
    p.add_argument("--tag", default=None,
                   help="validation run tag: reads reports/<tag>_failed_cases.json and writes "
                        "cleaned/<tag> (default: the run name)")
    return p.parse_args()


if __name__ == "__main__":

    args = parse_args()
    run = args.run
    if not run:
        cli.error("RUN_NAME is not set. Set it in the .env file of the project root (see .env.example) or pass --run.")
        exit(1)
    tag = args.tag or run

    if MODE not in ("remove", "null"):
        cli.error(f"Unknown MODE: {MODE} (expected 'remove' or 'null')")
        exit(1)

    # Source dataset produced by json-to-mail-generator (read-only)
    outputs_root = Path("../json-to-mail-generator/output") / run
    # Failed cases JSON written by main.py under the same tag
    failed_path = Path("reports") / f"{tag}_failed_cases.json"
    # Destination for the cleaned dataset (same structure as the source)
    cleaned_root = Path("cleaned") / tag

    if not outputs_root.exists():
        cli.error(f"Output directory not found: {outputs_root}")
        exit(1)

    if not failed_path.exists():
        cli.error(f"Failed cases file not found: {failed_path} — run main.py first")
        exit(1)

    cli.headline(f"Cleaning dataset: {run} with validation {tag}  (mode: {MODE})")
    print(f"Source: {outputs_root}")
    print(f"Failed cases: {failed_path}")
    print(f"Destination: {cleaned_root}")

    # ---- Load flagged cases grouped per source file ----
    with failed_path.open("r", encoding="utf-8") as f:
        failed_payload = json.load(f)

    # { "scenario/flavour.json": { case_id: entry } }
    flagged_by_file = defaultdict(dict)
    for entry in failed_payload.get("failed_cases", []):
        flagged_by_file[entry["file"]][entry["case_id"]] = entry

    cli.info(
        f"{failed_payload.get('total_failed_cases', 0)} flagged cases "
        f"across {len(flagged_by_file)} file(s)"
    )

    schemas = load_schemas(SCHEMAS_DIR) if MODE == "null" else {}
    if MODE == "null" and not schemas:
        cli.warning(f"No schemas found under {SCHEMAS_DIR} — every case will fall back to removal")

    # ---- Counters / manifest ----
    files_written = 0
    cases_kept = 0
    cases_removed = 0
    fields_nulled = 0
    texts_repaired = 0
    manifest_files = []

    # ---- Copy every JSON file, applying the chosen cleaning mode ----
    for json_file in sorted(outputs_root.rglob("*.json")):
        rel = json_file.relative_to(outputs_root)
        scenario = rel.parts[0]
        flagged = flagged_by_file.get(str(rel), {})

        with json_file.open("r", encoding="utf-8") as f:
            scenario_json = json.load(f)

        cases = scenario_json.get("cases", [])
        item_schema = item_schema_for(scenario, schemas) if MODE == "null" else None

        remove_ids = set()
        null_actions = {}  # case_id -> [ {key, value}, ... ]

        for case_id, entry in flagged.items():
            if not isinstance(case_id, int) or case_id < 0 or case_id >= len(cases):
                cli.warning(f"  {rel}: stale case_id {case_id} (file has {len(cases)} cases) — skipped")
                continue

            if MODE == "remove":
                remove_ids.add(case_id)
                continue

            gt = cases[case_id].get("groundTruth", {})
            specs = safe_null_specs(case_id, entry.get("rejected_elements", []), gt, item_schema)
            if specs is None:
                remove_ids.add(case_id)
            else:
                null_actions[case_id] = specs

        # Apply null edits to the in-memory copy (source file stays untouched)
        for case_id, specs in null_actions.items():
            gt = cases[case_id].get("groundTruth", {})
            for spec in specs:
                set_leaf_null(gt, spec["key"])

        # Replace control characters from broken escapes in the kept emails.
        # The case id is the index in the source file, as for the other edits.
        text_repairs = []
        for case_id, case in enumerate(cases):
            if case_id in remove_ids:
                continue
            repaired, edits = repair_text(case.get("emailText", ""))
            if has_control_chars(repaired):
                cli.error(f"  {rel}: case {case_id} keeps a control character that no repair rule covers")
                exit(1)
            if edits:
                case["emailText"] = repaired
                text_repairs.append({"case_id": case_id, "replacements": edits})

        kept = [c for i, c in enumerate(cases) if i not in remove_ids]
        scenario_json["cases"] = kept
        scenario_json["total_cases"] = len(kept)

        dest = cleaned_root / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        with dest.open("w", encoding="utf-8") as f:
            json.dump(scenario_json, f, ensure_ascii=False, indent=2)

        n_nulled = sum(len(s) for s in null_actions.values())
        files_written += 1
        cases_kept += len(kept)
        cases_removed += len(remove_ids)
        fields_nulled += n_nulled
        texts_repaired += len(text_repairs)

        if remove_ids or null_actions or text_repairs:
            manifest_files.append({
                "file": str(rel),
                "removed_cases": sorted(remove_ids),
                "nulled": [
                    {"case_id": cid, "key": s["key"], "value": s["value"]}
                    for cid in sorted(null_actions)
                    for s in null_actions[cid]
                ],
                "text_repairs": text_repairs,
            })
            cli.warning(
                f"  {rel} — removed {len(remove_ids)} case(s), "
                f"nulled {n_nulled} field(s), repaired {len(text_repairs)} text(s), kept {len(kept)}"
            )
        else:
            cli.success(f"  {rel} — {len(kept)} case(s)")

    # ---- Manifest of every change (traceability) ----
    manifest = {
        "run_id": tag,
        "source_run": run,
        "mode": MODE,
        "source": str(outputs_root),
        "failed_cases_report": str(failed_path),
        "files_written": files_written,
        "cases_kept": cases_kept,
        "cases_removed": cases_removed,
        "fields_nulled": fields_nulled,
        "texts_repaired": texts_repaired,
        "files": manifest_files,
    }
    cleaned_root.mkdir(parents=True, exist_ok=True)
    manifest_path = cleaned_root / "_clean_manifest.json"
    with manifest_path.open("w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)

    # ---- Summary ----
    print("\n")
    print("=" * 40)
    cli.info(f"Mode:           {MODE}")
    cli.info(f"Files written:  {files_written}")
    cli.success(f"Cases kept:     {cases_kept}")
    cli.success(f"Fields nulled:  {fields_nulled}")
    cli.success(f"Texts repaired: {texts_repaired}")
    cli.error(f"Cases removed:  {cases_removed}")
    print("=" * 40)
    cli.success(f"Cleaned dataset written to {cleaned_root}")
    cli.success(f"Manifest written to {manifest_path}")
