"""Deterministic artifact ID helpers."""

from __future__ import annotations

import re
from typing import Any, Iterable, Mapping


def _coerce_id(item: Any, field: str | None = None) -> str:
    if isinstance(item, str):
        return item
    if isinstance(item, Mapping):
        if field and field in item:
            return str(item[field])
        for value in item.values():
            if isinstance(value, str):
                return value
    return ""


def next_id(existing: Iterable[Any], prefix: str, width: int = 3, field: str | None = None) -> str:
    """Return the next deterministic ID such as P001 or RUN001."""
    pattern = re.compile(rf"^{re.escape(prefix)}(\d+)$")
    highest = 0
    for item in existing:
        value = _coerce_id(item, field)
        match = pattern.match(value)
        if match:
            highest = max(highest, int(match.group(1)))
    return f"{prefix}{highest + 1:0{width}d}"
