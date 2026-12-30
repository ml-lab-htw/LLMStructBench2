"""Shared constants, paths, and flavour parsing for the dataset-quality evaluation.

This module is standalone. The dataset evaluated here is the sanitized output of
the validation pipeline under ``validation/cleaned/<level>/``. While that folder is
still being generated the loader can fall back to the generator output under
``json-to-mail-generator/output/<level>/`` which has the identical file shape.
"""

import os

# --- repository paths (resolved from this file, repo-root relative) -----------
_LIB_DIR = os.path.dirname(os.path.abspath(__file__))
DATASET_EVAL_DIR = os.path.dirname(_LIB_DIR)
REPO_ROOT = os.path.dirname(DATASET_EVAL_DIR)

CLEANED_ROOT = os.path.join(REPO_ROOT, "validation", "cleaned")
GENERATOR_ROOT = os.path.join(REPO_ROOT, "json-to-mail-generator", "output")
SCHEMA_DIR = os.path.join(REPO_ROOT, "gt-generator", "schemas")
REPORTS_DIR = os.path.join(REPO_ROOT, "validation", "reports")
VALIDATION_CONFIG = os.path.join(REPO_ROOT, "validation", "configurations", "config.json")
VALIDATION_RULES = os.path.join(REPO_ROOT, "validation", "utils", "validation_handler.py")

# Environment overrides let a notebook point at live data without editing code.
# DQ_SOURCE_ROOT overrides where the per-case dataset is read from.
SOURCE_ROOT_ENV = "DQ_SOURCE_ROOT"
# DQ_TAG overrides which validation run of a level is read (see VALIDATION_TAGS).
VALIDATION_TAG_ENV = "DQ_TAG"

# The dataset level to report on is the run name of the pipeline, RUN_NAME in the
# .env file of the project root. DQ_LEVEL overrides it for the evaluation only.
ENV_FILE = os.path.join(REPO_ROOT, ".env")
RUN_NAME_ENV = "RUN_NAME"
LEVEL_ENV = "DQ_LEVEL"

# --- the eight business scenarios ---------------------------------------------
# Sorted alphabetically so plots are deterministic. The loader matches schema file
# names case-insensitively.
SCENARIOS = [
    "borrowed_item_reminder",
    "employee_sickleave_request",
    "employee_summit_requests",
    "invoice_payment_request",
    "meeting_reschedule",
    "permissions_change",
    "shift_swap",
    "visitor_access_notification",
]

# --- difficulty levels --------------------------------------------------------
# Released dataset versions. The loader auto-discovers whichever levels are
# present on disk.
LEVELS = ["D2", "D3", "D5"]

# Validation run that belongs to each level. The cleaned dataset lives under
# validation/cleaned/<tag> and the reports under validation/reports/<tag>_*.json,
# so several validation runs of the same generated level can sit side by side.
# A level without an entry uses its own name as tag, as the released run D5 does.
VALIDATION_TAGS = {}


def validation_tag(level):
    """The validation run tag for a level, DQ_TAG first, then VALIDATION_TAGS."""
    return os.environ.get(VALIDATION_TAG_ENV) or VALIDATION_TAGS.get(level, level)

# --- presentational flavour axis ----------------------------------------------
# Flavour file names look like ``config_<length>_<chaos>``. The length token is one
# of five ordered tiers, the chaos token is clean or messy.
LENGTH_ORDER = ["short", "mid_short", "mid", "mid_long", "long"]
LENGTH_RANK = {name: i + 1 for i, name in enumerate(LENGTH_ORDER)}
CHAOS_ORDER = ["clean", "messy"]

# Word count range that the email prompt requests for each length tier, from the
# e_length rule in json-to-mail-generator/template/base.jinja. The prompt counts the
# greeting, the body, and the signature of an email.
REQUESTED_WORDS = {
    "short": (40, 80),
    "mid_short": (80, 130),
    "mid": (130, 200),
    "mid_long": (200, 300),
    "long": (300, 450),
}

# The full flavour grid is length crossed with chaos, ordered by length then chaos
# so paired clean and messy bars sit next to each other in every figure.
FLAVOUR_ORDER = [f"config_{length}_{chaos}" for length in LENGTH_ORDER for chaos in CHAOS_ORDER]


def flavour_label(flavour):
    """Short human label for a flavour file stem, e.g. ``mid_long / messy``."""
    length, chaos = parse_flavour(flavour)
    return f"{length} / {chaos}" if length and chaos else flavour


def parse_flavour(flavour):
    """Split a flavour name into its (length, chaos) tokens.

    ``config_mid_long_clean`` -> ("mid_long", "clean"). Returns (None, None) when
    the name does not follow the expected pattern.
    """
    name = flavour
    if name.endswith(".json"):
        name = name[: -len(".json")]
    if name.startswith("config_"):
        name = name[len("config_"):]
    chaos = None
    for token in CHAOS_ORDER:
        if name.endswith("_" + token) or name == token:
            chaos = token
            name = name[: -(len(token) + 1)] if name != token else ""
            break
    length = name if name in LENGTH_RANK else None
    return length, chaos


# --- colour palettes ----------------------------------------------------------
# Length tiers run light to dark, chaos uses a calm/alert pair. Scenario colours
# come from seaborn deep so they match the project look without hard coding eight
# values here (resolved in plotting at call time).
LENGTH_COLOURS = {
    "short": "#BFD7EA",
    "mid_short": "#7FB0D3",
    "mid": "#4A89BB",
    "mid_long": "#27619B",
    "long": "#143C66",
}
CHAOS_COLOURS = {
    "clean": "#4C9F70",
    "messy": "#B4451F",
}
LEVEL_COLOURS = {
    "D2": "#6FA8DC",
    "D3": "#1C4587",
    "D5": "#0B2545",
}
# The two human references keep one colour in every figure. The dataset is always
# shown by formatting condition in CHAOS_COLOURS, so clean and messy read the same in
# every figure. The four colours are distinct for every pair under protanopia,
# deuteranopia, and tritanopia.
CORPUS_COLOURS = {
    "Enron": "#1C4587",
    "IDL": "#E0A800",
}

# --- structural / presentational feature names --------------------------------
# L, D, A are reported separately, never as a single weighted index.
STRUCTURAL_FEATURES = ["L", "D", "A", "total_keys"]
STRUCTURAL_LABELS = {
    "L": "leaf values (L)",
    "D": "max nesting depth (D)",
    "A": "array-typed nodes (A)",
    "total_keys": "total keys",
}
PRESENTATIONAL_FEATURES = ["chars", "words", "lines", "sentences"]
# The two length measures of the length figure. Tokens are counted with tiktoken, see
# text_metrics.TOKEN_ENCODING.
LENGTH_MEASURES = ["words", "tokens"]
