"""Standalone library for the dataset-quality evaluation.

This package evaluates the dataset itself (difficulty composition, coverage and
edge cases, label reliability and realism), not any model.
"""

from . import constants
from .constants import (
    SCENARIOS,
    LEVELS,
    LENGTH_ORDER,
    LENGTH_RANK,
    REQUESTED_WORDS,
    CHAOS_ORDER,
    FLAVOUR_ORDER,
    LENGTH_COLOURS,
    CHAOS_COLOURS,
    LEVEL_COLOURS,
    CORPUS_COLOURS,
    STRUCTURAL_FEATURES,
    STRUCTURAL_LABELS,
    PRESENTATIONAL_FEATURES,
    LENGTH_MEASURES,
    parse_flavour,
    flavour_label,
)
from .loader import (
    load_dataset,
    load_schemas,
    load_validation_config,
    load_clean_manifest,
    load_failed_cases,
    load_decisions,
    available_levels,
    default_level,
    resolve_source_root,
)
from .structure import (
    json_structure,
    schema_structure,
    item_schema,
    schema_fields,
    count_null_leaves,
    array_lengths,
    array_cardinalities,
    flatten_leaves,
)
from .text_metrics import (
    message_metrics, count_tokens, has_control_characters, off_target_times, TOKEN_ENCODING,
)
from .diversity import vendi_score, sampled_vendi
from . import references
from . import realism
from . import reliability
from .plotting import (
    apply_style, save_figure, save_table, save_values, macro_name,
    FIGURES_DIR, TABLES_DIR, FIG_WIDTH,
)

__all__ = [
    "constants",
    "SCENARIOS", "LEVELS", "LENGTH_ORDER", "LENGTH_RANK", "REQUESTED_WORDS", "CHAOS_ORDER", "FLAVOUR_ORDER",
    "LENGTH_COLOURS", "CHAOS_COLOURS", "LEVEL_COLOURS", "CORPUS_COLOURS",
    "STRUCTURAL_FEATURES", "STRUCTURAL_LABELS", "PRESENTATIONAL_FEATURES", "LENGTH_MEASURES",
    "parse_flavour", "flavour_label",
    "load_dataset", "load_schemas", "load_validation_config",
    "load_clean_manifest", "load_failed_cases", "load_decisions", "available_levels", "default_level", "resolve_source_root",
    "json_structure", "schema_structure", "item_schema", "schema_fields",
    "count_null_leaves", "array_lengths", "array_cardinalities", "flatten_leaves",
    "message_metrics", "count_tokens", "has_control_characters", "off_target_times", "TOKEN_ENCODING",
    "vendi_score", "sampled_vendi",
    "references", "realism", "reliability",
    "apply_style", "save_figure", "save_table", "save_values", "macro_name",
    "FIGURES_DIR", "TABLES_DIR", "FIG_WIDTH",
]
