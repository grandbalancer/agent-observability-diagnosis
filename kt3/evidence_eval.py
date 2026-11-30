"""Проверка заранее заданных содержательных условий по сохранённым значениям."""
from .evidence import lookup


def check(artifact, ref, op, target=None):
    try:
        value = lookup(artifact, ref)
    except (KeyError, IndexError):
        return op == "missing"
    if op == "missing":
        return False
    try:
        if op.endswith("_ref"):
            target = lookup(artifact, target)
        if op == "foreign_filter":
            filters = lookup(artifact, "search_documents.input.filters")
            source = artifact["source_manifest"] or {}
            return target in filters and any(
                row["doc_id"] in source and source[row["doc_id"]].get(target) != filters[target]
                for row in value
            )
        if op in {"contains_doc", "excludes_doc", "duplicate_docs"}:
            value = [row["doc_id"] for row in value]
        if op in {"eq", "eq_ref"}:
            return value == target
        if op == "ne_ref":
            return value != target
        if op in {"contains", "contains_ref", "contains_doc"}:
            return bool(target) and target in value
        if op in {"excludes", "excludes_doc"}:
            return target not in value
        if op == "same_size_ref":
            return len(value) == len(target)
        if op == "shorter_than_ref":
            return len(value) < len(target)
        if op == "empty":
            return value is None or value == [] or value == {} or value == ""
        if op == "nonempty":
            return isinstance(value, (dict, list, str)) and bool(value)
        if op == "gt":
            return value > target
        if op == "any_missing":
            return any(target not in row for row in value)
        if op == "any_value":
            return any(target in row.values() for row in value)
        if op == "duplicate_docs":
            return len(value) != len(set(value))
    except (KeyError, IndexError, TypeError):
        return False
    raise ValueError(f"Неизвестная операция {op}")
