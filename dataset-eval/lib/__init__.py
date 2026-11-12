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
    CHAOS_ORDER,
    FLAVOUR_ORDER,
    LENGTH_COLOURS,
    CHAOS_COLOURS,
    LEVEL_COLOURS,
    CORPUS_COLOURS,
    REFERENCE_PAIR_COLOUR,
    OURS_CHAOS_COLOURS,
    STRUCTURAL_FEATURES,
    STRUCTURAL_LABELS,
    PRESENTATIONAL_FEATURES,
    parse_flavour,
    flavour_label,
)
from .loader import (
    load_dataset,
    load_schemas,
    load_validation_config,
    load_clean_manifest,
    load_failed_cases,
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
from .text_metrics import message_metrics, tokenize, ngrams
from .diversity import (
    distinct_n,
    self_bleu,
    vendi_score,
    diversity_groups,
    diversity_per_object,
    distinct_groups,
    distinct_per_scenario,
)
from . import references
from . import realism
from . import reliability
from .plotting import (
    apply_style, save_figure, save_table, save_values, macro_name,
    FIGURES_DIR, TABLES_DIR, FIG_WIDTH,
)

__all__ = [
    "constants",
    "SCENARIOS", "LEVELS", "LENGTH_ORDER", "LENGTH_RANK", "CHAOS_ORDER", "FLAVOUR_ORDER",
    "LENGTH_COLOURS", "CHAOS_COLOURS", "LEVEL_COLOURS", "CORPUS_COLOURS", "REFERENCE_PAIR_COLOUR", "OURS_CHAOS_COLOURS",
    "STRUCTURAL_FEATURES", "STRUCTURAL_LABELS", "PRESENTATIONAL_FEATURES",
    "parse_flavour", "flavour_label",
    "load_dataset", "load_schemas", "load_validation_config",
    "load_clean_manifest", "load_failed_cases", "available_levels", "default_level", "resolve_source_root",
    "json_structure", "schema_structure", "item_schema", "schema_fields",
    "count_null_leaves", "array_lengths", "array_cardinalities", "flatten_leaves",
    "message_metrics", "tokenize", "ngrams",
    "distinct_n", "self_bleu", "vendi_score",
    "diversity_groups", "diversity_per_object", "distinct_groups", "distinct_per_scenario",
    "references", "realism", "reliability",
    "apply_style", "save_figure", "save_table", "save_values", "macro_name",
    "FIGURES_DIR", "TABLES_DIR", "FIG_WIDTH",
]
