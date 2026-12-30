"""
Config <-> GT-schema alignment guard.

The regex validator (utils.validation_handler.ValidationHandler) is driven entirely
by validation/configurations/config.json, which maps each ground-truth leaf field to a
matching type (name, mail, date, time, price, number, count, enum, boolean). That config
is hand maintained and has no automatic link to the ground-truth structure defined in
gt-generator/schemas/*. If a schema field is renamed, an enum value changes, or a
person-name field is forgotten, the config silently drifts and the validator quietly
mis-types fields and over-flags to the LLM.

check_config_alignment() compares configurations/config.json against the schemas and
returns the drift it finds so a run can abort before validating. Schemas are read-only here.
"""

import json
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple

# Schemas live at <repo>/gt-generator/schemas relative to this file:
# parents[0]=utils, parents[1]=validation, parents[2]=repo root
DEFAULT_SCHEMAS_DIR = Path(__file__).resolve().parents[2] / "gt-generator" / "schemas"


def extract_schema_leaves(
    schema: Dict[str, Any]
) -> Tuple[Set[str], Dict[str, Set[Any]], Dict[str, str]]:
    """
    Walk a JSON schema and return (leaf_field_names, enums, formats).

    Only 'properties' maps and array 'items' are traversed, so JSON-schema
    keywords that share a property name (e.g. 'description') are never mistaken
    for leaves. A scalar array (e.g. attendees: [string]) registers the array's
    own field name as a leaf. enum value-sets have null stripped.
    """
    leaves: Set[str] = set()
    enums: Dict[str, Set[Any]] = {}
    formats: Dict[str, str] = {}

    def _add_leaf(name: str, sub: Dict[str, Any]) -> None:
        leaves.add(name)
        if "enum" in sub:
            enums[name] = {v for v in sub["enum"] if v is not None}
        if isinstance(sub.get("format"), str):
            formats[name] = sub["format"]

    def _walk(node: Any) -> None:
        if not isinstance(node, dict):
            return
        props = node.get("properties")
        if not isinstance(props, dict):
            return
        for name, sub in props.items():
            if not isinstance(sub, dict):
                continue
            if "properties" in sub:
                _walk(sub)                                  # nested object
            elif sub.get("type") == "array" or "items" in sub:
                items = sub.get("items")
                if isinstance(items, dict) and ("properties" in items or "items" in items):
                    _walk(items)                            # array of objects/arrays
                else:                                       # array of scalars -> leaf
                    leaf_sub = items if isinstance(items, dict) else {}
                    _add_leaf(name, leaf_sub)
            else:
                _add_leaf(name, sub)                        # scalar leaf

    _walk(schema)
    return leaves, enums, formats


def _config_leaf_keys(
    scenario_cfg: Dict[str, Any]
) -> Tuple[Set[str], Dict[str, Set[Any]]]:
    """Return (all config leaf keys, config enums) for one scenario config block."""
    keys: Set[str] = set()
    enums: Dict[str, Set[Any]] = {}

    def _record_enum(item: Any) -> None:
        if isinstance(item, dict):
            for ek, ev in item.items():
                keys.add(ek)
                enums[ek] = set(ev) if isinstance(ev, (list, tuple)) else {ev}

    for type_group, vals in scenario_cfg.items():
        if type_group == "enum":
            if isinstance(vals, list):
                for item in vals:
                    _record_enum(item)
            elif isinstance(vals, dict):
                _record_enum(vals)
        elif isinstance(vals, list):
            keys.update(vals)
    return keys, enums


def _suggest_type(leaf: str, fmt: Optional[str], is_enum: bool) -> Optional[str]:
    """Heuristic type for a schema leaf that config currently leaves as text."""
    low = leaf.lower()
    if is_enum:
        return "enum"
    if fmt == "email" or "email" in low or low.endswith("mail"):
        return "mail"
    if "date" in low:
        return "date"
    if "time" in low or low in ("start", "end"):
        return "time"
    if "name" in low or low == "visitor":
        return "name"
    return None


def check_enum_semantics(
    config: Dict[str, Any], enum_semantics: Dict[str, Dict[str, Any]]
) -> List[str]:
    """
    Compare the enum fields of the validation config with enum_semantics.toml.

    The enum judge describes every allowed value to the model, so every enum field
    needs a meaning, and every allowed value a meaning of its own. The semantics are
    keyed by leaf field name, so a field name that is an enum in two scenarios must
    allow the same values in both. Returns the hard issues, empty when aligned.
    """
    hard: List[str] = []
    seen: Dict[str, Tuple[str, Set[str]]] = {}
    for scenario, scenario_cfg in config.items():
        if not isinstance(scenario_cfg, dict):
            continue
        _, cfg_enums = _config_leaf_keys(scenario_cfg)
        for field, values in sorted(cfg_enums.items()):
            allowed = {str(v) for v in values}
            if field in seen and seen[field][1] != allowed:
                hard.append(
                    f"[{scenario}] enum '{field}' allows {sorted(allowed)} but is also an enum in "
                    f"[{seen[field][0]}] with {sorted(seen[field][1])}; enum_semantics.toml is keyed by "
                    f"field name, so rename one of them"
                )
            seen.setdefault(field, (scenario, allowed))
            entry = enum_semantics.get(field)
            if not isinstance(entry, dict):
                hard.append(f"[{scenario}] enum '{field}' has no entry in enum_semantics.toml")
                continue
            if not str(entry.get("meaning", "")).strip():
                hard.append(f"[{scenario}] enum '{field}' has no meaning in enum_semantics.toml")
            meanings = entry.get("values", {}) or {}
            for value in sorted(allowed):
                if not str(meanings.get(value, "")).strip():
                    hard.append(f"[{scenario}] enum '{field}' value '{value}' has no meaning in enum_semantics.toml")
            for value in sorted(set(meanings) - allowed):
                hard.append(f"[{scenario}] enum_semantics.toml describes '{field}' value '{value}', which the config does not allow")
    return hard


def check_config_alignment(
    config: Dict[str, Any], schemas_dir: Path = DEFAULT_SCHEMAS_DIR,
    enum_semantics: Optional[Dict[str, Dict[str, Any]]] = None,
) -> Tuple[List[str], List[str]]:
    """
    Compare the validation config against the gt-generator schemas.

    Returns (hard_issues, info_notes):
      hard_issues -- non-empty means config<->schema drift; the run should abort.
                     Covers: missing schema, config keys absent from the schema,
                     enum value-set mismatches, schema enums typed as non-enum,
                     and enum fields or values without a meaning in
                     enum_semantics.toml (see check_enum_semantics).
      info_notes  -- advisory only: schema leaves that fall back to 'text', each
                     with a heuristic type suggestion. Never a reason to abort.
    """
    hard: List[str] = []
    info: List[str] = []

    schemas_dir = Path(schemas_dir)
    if not schemas_dir.is_dir():
        hard.append(f"Schema directory not found: {schemas_dir}")
        return hard, info

    # stem.lower() == config scenario key for every schema file
    schema_by_key: Dict[str, Path] = {
        path.stem.lower(): path for path in sorted(schemas_dir.glob("*.json"))
    }

    for scenario, scenario_cfg in config.items():
        if not isinstance(scenario_cfg, dict):
            continue

        schema_path = schema_by_key.get(scenario.lower())
        if schema_path is None:
            hard.append(f"[{scenario}] no matching schema file in {schemas_dir}")
            continue

        try:
            schema = json.loads(schema_path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as e:
            hard.append(f"[{scenario}] could not read schema {schema_path.name}: {e}")
            continue

        leaves, schema_enums, formats = extract_schema_leaves(schema)
        cfg_keys, cfg_enums = _config_leaf_keys(scenario_cfg)

        # (hard) every config key must be a real schema field
        for key in sorted(cfg_keys):
            if key not in leaves:
                hard.append(f"[{scenario}] config key '{key}' is not a field in the schema")

        # (hard) enum value-sets must match the schema
        for ek in sorted(cfg_enums):
            if ek not in leaves:
                continue  # already reported as a stale key above
            if ek not in schema_enums:
                hard.append(f"[{scenario}] '{ek}' is typed as enum but is not an enum in the schema")
            elif cfg_enums[ek] != schema_enums[ek]:
                hard.append(
                    f"[{scenario}] enum '{ek}' values {sorted(map(str, cfg_enums[ek]))} "
                    f"!= schema {sorted(map(str, schema_enums[ek]))}"
                )

        # (hard) schema enum that config types as something other than enum
        for ek in sorted(schema_enums):
            if ek in cfg_keys and ek not in cfg_enums:
                hard.append(f"[{scenario}] '{ek}' is an enum in the schema but typed as non-enum in config")

        # (info) schema leaves not covered by config -> fall back to 'text'
        for leaf in sorted(leaves - cfg_keys):
            suggestion = _suggest_type(leaf, formats.get(leaf), leaf in schema_enums)
            note = f"[{scenario}] '{leaf}' falls back to text"
            if suggestion:
                note += f"  (suggest: {suggestion})"
            info.append(note)

    # (hard) every enum field and value needs a meaning for the enum judge
    if enum_semantics is None:
        from utils.llm_validator import load_enum_semantics
        enum_semantics = load_enum_semantics()
    hard.extend(check_enum_semantics(config, enum_semantics))

    return hard, info
