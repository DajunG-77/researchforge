"""State-machine helpers for ResearchForge projects."""

from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from typing import Iterable

from researchforge.core.io import read_json, read_yaml, write_json, write_yaml


def utc_now() -> str:
    """Return an ISO timestamp suitable for project state files."""
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def _merge_unique(existing: list[str], additions: Iterable[str]) -> list[str]:
    seen = set(existing)
    merged = list(existing)
    for item in additions:
        if item and item not in seen:
            merged.append(item)
            seen.add(item)
    return merged


def transition_stage(
    root: str | Path,
    stage: str,
    *,
    completed: Iterable[str] | None = None,
    pending_actions: Iterable[str] | None = None,
    blocked_items: Iterable[str] | None = None,
    integrity_status: str | None = None,
) -> dict:
    """Update project.yaml and state.json together for a workflow transition."""
    project_root = Path(root)
    now = utc_now()
    state = read_json(project_root / "state.json", default={}) or {}
    project = read_yaml(project_root / "project.yaml", default={}) or {}

    state["current_stage"] = stage
    state["completed_stages"] = _merge_unique(state.get("completed_stages", []), completed or [stage])
    if pending_actions is not None:
        state["pending_actions"] = list(pending_actions)
    if blocked_items is not None:
        state["blocked_items"] = _merge_unique([], blocked_items)
    if integrity_status is not None:
        state["integrity_status"] = integrity_status
    state["last_updated"] = now

    project["current_stage"] = stage
    project["updated_at"] = now

    write_json(project_root / "state.json", state)
    write_yaml(project_root / "project.yaml", project)
    return state
