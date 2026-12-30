"""Export a cleaned dataset version as a Hugging Face dataset repository.

Reads the validated release under ``validation/cleaned/<level>/`` and the scenario
schemas under ``gt-generator/schemas/`` and writes a Hugging Face dataset layout
into ``dataset/`` at the repository root:

    dataset/
      README.md              dataset card with the subset configuration
      LICENSE                CC BY 4.0 legal code
      data/<scenario>.jsonl  one row per email
      schemas/<scenario>.json  JSON Schema of one ground-truth object
      schemas.jsonl          the same schemas, one row per scenario

The output folder may be a clone of the Hugging Face repository. Only the files
listed above are replaced, everything else (``.git`` among them) is left alone.

Usage:
    python dataset-exporter/main.py [--level D5] [--repo-id HTW-KI-Werkstatt/LlmStructBench2]
                                    [--code-url URL] [--paper-url URL]
"""

import argparse
import copy
import json
import os
import re
import shutil
import sys
from glob import glob

from jinja2 import Environment, FileSystemLoader
from jsonschema import Draft202012Validator

HERE = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.dirname(HERE)
CLEANED_ROOT = os.path.join(REPO_ROOT, "validation", "cleaned")
SCHEMA_DIR = os.path.join(REPO_ROOT, "gt-generator", "schemas")
GT_CONFIG = os.path.join(REPO_ROOT, "gt-generator", "configurations", "general.yaml")
OUT_DIR = os.path.join(REPO_ROOT, "dataset")
DATA_LICENSE = os.path.join(HERE, "LICENSE-CC-BY-4.0.txt")
TEMPLATE_DIR = os.path.join(HERE, "template")

SPLIT = "test"
LENGTH_ORDER = ["short", "mid_short", "mid", "mid_long", "long"]
FORMATTING_ORDER = ["clean", "messy"]
JSON_SCHEMA_DIALECT = "https://json-schema.org/draft/2020-12/schema"

# Display name and description of each scenario, as in the scenario table of the paper.
SCENARIOS = {
    "borrowed_item_reminder": (
        "Borrowed item reminder",
        "Internal reminder to return borrowed company assets, including overdue cases, return extensions, and late fees."),
    "employee_sickleave_request": (
        "Sick leave request",
        "Employee notification about sickness, expected absence duration, doctor notes, remote work, and possible partial-day absence."),
    "employee_summit_requests": (
        "Summit request",
        "Employee request to attend one or more professional summits, including travel needs and participant counts."),
    "invoice_payment_request": (
        "Invoice payment request",
        "Vendor email requesting or clarifying payment for one or more invoices, including invoice status, VAT, payment channels, and late fees."),
    "meeting_reschedule": (
        "Meeting reschedule",
        "Email about cancelling, confirming, or proposing a new time for an existing meeting."),
    "permissions_change": (
        "Permissions change",
        "Request or decision email about changing access permissions for one or more systems."),
    "shift_swap": (
        "Shift swap",
        "Employee request for shift coverage or confirmation that another person has agreed to cover a shift."),
    "visitor_access_notification": (
        "Visitor access notification",
        "Short notification to reception or security about an expected visitor, access window, ID information, escort requirement, and permitted areas."),
}

_PATH_TOKEN = re.compile(r"([^.\[\]]+)|\[(\d+)\]")
# C0 control characters without tab, line feed, and carriage return, plus DEL and C1.
CONTROL_CHARS = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f-\x9f]")


def parse_flavour(filename):
    """``config_mid_short_messy.json`` gives ``("mid_short", "messy")``."""
    stem = os.path.basename(filename)[: -len(".json")]
    length, formatting = stem[len("config_"):].rsplit("_", 1)
    if length not in LENGTH_ORDER or formatting not in FORMATTING_ORDER:
        raise ValueError(f"Unknown flavour file {filename}")
    return length, formatting


def item_schema(schema):
    """The schema of one ground-truth object, unwrapped from the batch array of the generator."""
    items = schema.get("properties", {}).get("requests", {}).get("items")
    unit = items if isinstance(items, dict) else schema
    return {"$schema": JSON_SCHEMA_DIALECT, **unit}


def load_schemas():
    """Map each scenario to the schema of one object (file names match case-insensitively)."""
    by_lower = {}
    for path in glob(os.path.join(SCHEMA_DIR, "*.json")):
        with open(path, encoding="utf-8") as fh:
            by_lower[os.path.basename(path)[: -len(".json")].lower()] = item_schema(json.load(fh))
    missing = [s for s in SCENARIOS if s not in by_lower]
    if missing:
        sys.exit(f"No schema for {missing} in {SCHEMA_DIR}")
    return {s: by_lower[s] for s in SCENARIOS}


def reference_date():
    """The ``base_date`` of the ground-truth generator, which anchors every date-dependent field."""
    with open(GT_CONFIG, encoding="utf-8") as fh:
        match = re.search(r"^base_date:\s*([0-9.]+)", fh.read(), re.M)
    if not match:
        sys.exit(f"No base_date in {GT_CONFIG}")
    return match.group(1)


def count_text_repairs(level):
    """Number of emails in which the cleaner replaced control characters, from its manifest."""
    with open(os.path.join(CLEANED_ROOT, level, "_clean_manifest.json"), encoding="utf-8") as fh:
        return sum(len(e.get("text_repairs", [])) for e in json.load(fh)["files"])


def restore_leaves(gt, edits):
    """Copy of ``gt`` with the leaves the cleaner set to null put back, for the object check."""
    gt = copy.deepcopy(gt)
    for path, value in edits:
        tokens = [int(i) if i else k for k, i in _PATH_TOKEN.findall(path)]
        node = gt
        for t in tokens[:-1]:
            node = node[t]
        node[tokens[-1]] = value
    return gt


def load_rows(level, schemas):
    """One row per released email, with the object it was rendered from.

    Case ``i`` of every flavour file of a scenario is rendered from ground-truth object
    ``i``. Cleaning removed some cases, so the cleaned index is mapped back to the
    source index through the removed cases in the cleaning manifest. Two checks guard
    the mapping. All renderings of one object must agree once the leaves the cleaner
    set to null are restored, and every ground truth must validate against its schema.
    An email that still holds a control character also aborts the export.
    """
    root = os.path.join(CLEANED_ROOT, level)
    with open(os.path.join(root, "_clean_manifest.json"), encoding="utf-8") as fh:
        manifest = {e["file"]: e for e in json.load(fh)["files"]}

    rows, problems = [], []
    for scenario in SCENARIOS:
        validator = Draft202012Validator(schemas[scenario])
        restored_by_object = {}
        paths = sorted(glob(os.path.join(root, scenario, "config_*.json")))
        if not paths:
            sys.exit(f"No flavour files for {scenario} under {root}")
        for path in paths:
            length, formatting = parse_flavour(path)
            entry = manifest.get(f"{scenario}/{os.path.basename(path)}", {})
            removed = set(entry.get("removed_cases", []))
            nulled = {}
            for edit in entry.get("nulled", []):
                nulled.setdefault(edit["case_id"], []).append((edit["key"], edit["value"]))
            with open(path, encoding="utf-8") as fh:
                cases = json.load(fh)["cases"]
            source = [i for i in range(len(cases) + len(removed)) if i not in removed]
            for case, obj in zip(cases, source):
                gt = case["groundTruth"]
                if CONTROL_CHARS.search(case["emailText"]):
                    problems.append(f"{scenario} object {obj} {length} {formatting}: control character in the email text")
                for err in validator.iter_errors(gt):
                    problems.append(f"{scenario} object {obj} {length} {formatting}: {err.json_path} {err.message}")
                restored = json.dumps(restore_leaves(gt, nulled.get(obj, [])), sort_keys=True, ensure_ascii=False)
                restored_by_object.setdefault(obj, set()).add(restored)
                rows.append({
                    "id": f"{scenario}-{obj:03d}-{length}-{formatting}",
                    "object_id": f"{scenario}-{obj:03d}",
                    "scenario": scenario,
                    "length_tier": length,
                    "formatting": formatting,
                    "email_text": case["emailText"],
                    "ground_truth": json.dumps(gt, ensure_ascii=False),
                })
        problems += [f"{scenario} object {obj}: renderings disagree on the ground truth"
                     for obj, keys in restored_by_object.items() if len(keys) != 1]
    if problems:
        sys.exit("Export aborted:\n" + "\n".join(problems[:20]))
    order = {s: i for i, s in enumerate(SCENARIOS)}
    rows.sort(key=lambda r: (order[r["scenario"]], r["object_id"],
                             LENGTH_ORDER.index(r["length_tier"]), FORMATTING_ORDER.index(r["formatting"])))
    if len({r["id"] for r in rows}) != len(rows):
        sys.exit("Export aborted: duplicate row ids")
    return rows


def size_category(n):
    for upper, label in [(1_000, "n<1K"), (10_000, "1K<n<10K"), (100_000, "10K<n<100K"), (1_000_000, "100K<n<1M")]:
        if n < upper:
            return label
    return "n>1M"


def write_jsonl(path, records):
    with open(path, "w", encoding="utf-8") as fh:
        for r in records:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")


def export(level, repo_id, code_url, paper_url):
    schemas = load_schemas()
    rows = load_rows(level, schemas)

    os.makedirs(OUT_DIR, exist_ok=True)
    for sub in ("data", "schemas"):
        shutil.rmtree(os.path.join(OUT_DIR, sub), ignore_errors=True)
        os.makedirs(os.path.join(OUT_DIR, sub))
    for scenario in SCENARIOS:
        write_jsonl(os.path.join(OUT_DIR, "data", f"{scenario}.jsonl"), [r for r in rows if r["scenario"] == scenario])
        with open(os.path.join(OUT_DIR, "schemas", f"{scenario}.json"), "w", encoding="utf-8") as fh:
            json.dump(schemas[scenario], fh, ensure_ascii=False, indent=2)
            fh.write("\n")
    write_jsonl(os.path.join(OUT_DIR, "schemas.jsonl"),
                [{"scenario": s, "json_schema": json.dumps(schemas[s], ensure_ascii=False)} for s in SCENARIOS])
    shutil.copyfile(DATA_LICENSE, os.path.join(OUT_DIR, "LICENSE"))

    subsets = [{
        "name": s, "title": SCENARIOS[s][0], "description": SCENARIOS[s][1],
        "objects": len({r["object_id"] for r in rows if r["scenario"] == s}),
        "emails": sum(r["scenario"] == s for r in rows),
    } for s in SCENARIOS]
    example = next(r for r in rows if r["scenario"] == "shift_swap" and r["length_tier"] == "short" and r["formatting"] == "clean")
    env = Environment(loader=FileSystemLoader(TEMPLATE_DIR), keep_trailing_newline=True)
    card = env.get_template("README.md.j2").render(
        repo_id=repo_id, split=SPLIT, subsets=subsets,
        n_emails=len(rows), n_objects=len({r["object_id"] for r in rows}),
        n_scenarios=len(SCENARIOS), n_flavours=len(LENGTH_ORDER) * len(FORMATTING_ORDER),
        length_tiers=LENGTH_ORDER, formattings=FORMATTING_ORDER,
        size_category=size_category(len(rows)),
        example=json.dumps(example, ensure_ascii=False, indent=2),
        code_url=code_url, paper_url=paper_url,
        base_date=reference_date(), n_text_repairs=count_text_repairs(level),
    )
    with open(os.path.join(OUT_DIR, "README.md"), "w", encoding="utf-8") as fh:
        fh.write(card)

    print(f"Exported {len(rows)} emails of {len({r['object_id'] for r in rows})} objects "
          f"in {len(SCENARIOS)} scenarios from {level} to {OUT_DIR}")
    if not code_url:
        print("No --code-url given, the card does not link the code repository yet.")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--level", default="D5", help="dataset version under validation/cleaned (default D5)")
    parser.add_argument("--repo-id", default="HTW-KI-Werkstatt/LlmStructBench2", help="Hugging Face dataset repository")
    parser.add_argument("--code-url", default=None, help="public URL of the code repository, linked in the card")
    parser.add_argument("--paper-url", default=None, help="URL of the paper, linked in the card")
    args = parser.parse_args()
    export(args.level, args.repo_id, args.code_url, args.paper_url)


if __name__ == "__main__":
    main()
