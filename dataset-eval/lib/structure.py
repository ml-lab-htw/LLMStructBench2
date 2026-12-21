"""Structural complexity of the ground-truth objects and schemas.

Implements the structural axis of the dataset difficulty. A schema or a
ground-truth object is treated as a tree and summarized by three features that are
reported separately, never combined into a single weighted index:

    L  number of leaf values to be recovered
    D  maximum nesting depth
    A  number of array-typed nodes

The same three features are computed two ways. ``json_structure`` measures a
realized ground-truth object (array lengths included, so it varies per case).
``schema_structure`` measures the schema itself (each array ``items`` subtree
counted once), giving one canonical profile per scenario.
"""


def json_structure(obj):
    """Tree features of a realized ground-truth object.

    Returns a dict with L (leaf_values), D (max_depth), A (array_nodes), and
    total_keys. Depth counts nesting levels from the root object at depth 1.

    L and total_keys expand every array element, so they grow with array length
    and vary across the cases of a scenario. A is the number of array-typed nodes
    and is counted the same way ``schema_structure`` counts it, once per array
    field rather than once per element. We collect the distinct array paths with
    their element indices collapsed, so a nested array such as
    ``invoices[].lineItems`` is counted once however many invoices the object
    holds. The realized A therefore matches the schema A and stays constant across
    the cases of a scenario, since the number of array-typed nodes is a property of
    the schema and not of how many elements an array carries.
    """
    stats = {"L": 0, "D": 0, "total_keys": 0}
    array_paths = set()

    def recurse(node, depth, path):
        stats["D"] = max(stats["D"], depth)
        if isinstance(node, dict):
            stats["total_keys"] += len(node)
            for key, value in node.items():
                recurse(value, depth + 1, f"{path}.{key}" if path else key)
        elif isinstance(node, list):
            array_paths.add(path)
            for item in node:
                recurse(item, depth + 1, f"{path}[]")
        else:
            stats["L"] += 1

    recurse(obj, 1, "")
    stats["A"] = len(array_paths)
    return stats


def item_schema(schema):
    """The per-email unit schema.

    Each email renders a single business item, while several schemas wrap the items
    in a single batch array (for example ``{"requests": [ ... ]}``). When the root
    object has exactly one property and that property is an array, the per-email unit
    is the array ``items`` subtree. Otherwise the schema is already the unit.
    """
    if isinstance(schema, dict):
        props = schema.get("properties")
        if isinstance(props, dict) and len(props) == 1:
            (only,) = props.values()
            only_type = only.get("type")
            types = only_type if isinstance(only_type, list) else [only_type]
            if ("array" in types or "items" in only) and isinstance(only.get("items"), dict):
                return only["items"]
    return schema


def schema_structure(schema):
    """Tree features of a JSON Schema, counting each array ``items`` subtree once.

    Returns L, D, A, total_keys for the canonical shape of the schema, independent
    of how many elements any array holds in a given case.
    """
    stats = {"L": 0, "D": 0, "A": 0, "total_keys": 0}

    def recurse(node, depth):
        if not isinstance(node, dict):
            return
        stats["D"] = max(stats["D"], depth)
        node_type = node.get("type")
        types = node_type if isinstance(node_type, list) else [node_type]

        if "object" in types or "properties" in node:
            props = node.get("properties") or {}
            stats["total_keys"] += len(props)
            for sub in props.values():
                recurse(sub, depth + 1)
        elif "array" in types or "items" in node:
            stats["A"] += 1
            items = node.get("items")
            if isinstance(items, dict):
                recurse(items, depth + 1)
        else:
            stats["L"] += 1

    recurse(schema, 1)
    return stats


def _is_nullable(node):
    node_type = node.get("type")
    types = node_type if isinstance(node_type, list) else [node_type]
    return "null" in types


def schema_fields(schema):
    """Flatten a schema into one entry per leaf field.

    Each entry carries the dotted path, whether the field is optional (its parent
    object does not list it in ``required``), whether it is nullable (its ``type``
    includes ``null``), whether it declares an ``enum``, and whether it is a Boolean
    (its ``type`` includes ``boolean``). Feeds the edge-case inventory (empty optional
    fields, missing values) and coverage reporting.
    """
    fields = []

    def recurse(node, path, required_here):
        if not isinstance(node, dict):
            return
        node_type = node.get("type")
        types = node_type if isinstance(node_type, list) else [node_type]

        if "object" in types or "properties" in node:
            props = node.get("properties") or {}
            required = set(node.get("required") or [])
            for name, sub in props.items():
                child_path = f"{path}.{name}" if path else name
                recurse(sub, child_path, name in required)
        elif "array" in types or "items" in node:
            items = node.get("items")
            if isinstance(items, dict):
                recurse(items, f"{path}[]", True)
        else:
            fields.append({
                "path": path,
                "optional": not required_here,
                "nullable": _is_nullable(node),
                "enum": "enum" in node,
                "boolean": "boolean" in types,
            })

    recurse(schema, "", True)
    return fields


def count_null_leaves(obj):
    """Number of leaf values in a realized object that are null.

    Used as the measurable signal for empty optional fields and missing values in
    the edge-case inventory.
    """
    count = 0

    def recurse(node):
        nonlocal count
        if isinstance(node, dict):
            for value in node.values():
                recurse(value)
        elif isinstance(node, list):
            for item in node:
                recurse(item)
        elif node is None:
            count += 1

    recurse(obj)
    return count


def flatten_leaves(obj):
    """Map each leaf path to the list of values seen at that path.

    Array indices are collapsed to ``[]`` so the same logical field across array
    elements shares one key. Used to compute per-field null rates for the edge-case
    inventory.
    """
    out = {}

    def recurse(node, path):
        if isinstance(node, dict):
            for key, value in node.items():
                recurse(value, f"{path}.{key}" if path else key)
        elif isinstance(node, list):
            for item in node:
                recurse(item, f"{path}[]")
        else:
            out.setdefault(path, []).append(node)

    recurse(obj, "")
    return out


def array_lengths(obj):
    """Lengths of every array encountered in a realized object.

    A length above one marks a repeated sub-structure, which is among the
    deliberately stressed edge cases.
    """
    lengths = []

    def recurse(node):
        if isinstance(node, dict):
            for value in node.values():
                recurse(value)
        elif isinstance(node, list):
            lengths.append(len(node))
            for item in node:
                recurse(item)

    recurse(obj)
    return lengths


def array_cardinalities(obj):
    """(path, length) for every array in a realized object, indices collapsed to ``[]``.

    The path convention matches ``flatten_leaves``, so a nested array such as
    ``invoices[].lineItems`` yields one entry per enclosing invoice.
    """
    out = []

    def recurse(node, path):
        if isinstance(node, dict):
            for key, value in node.items():
                recurse(value, f"{path}.{key}" if path else key)
        elif isinstance(node, list):
            out.append((path, len(node)))
            for item in node:
                recurse(item, f"{path}[]")

    recurse(obj, "")
    return out
