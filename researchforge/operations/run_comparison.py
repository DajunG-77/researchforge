"""Run comparison helpers."""

from __future__ import annotations

from pathlib import Path

from researchforge.core.paths import ensure_project_root
from researchforge.operations.run_registry import read_run_registry


def compare_runs(root: str | Path | None, experiment_id: str) -> dict:
    project_root = ensure_project_root(root)
    runs = [r for r in read_run_registry(project_root).get("runs", []) if r.get("experiment_id") == experiment_id]
    return {"experiment_id": experiment_id, "runs": runs, "completed_runs": [r for r in runs if r.get("status") == "completed"]}

