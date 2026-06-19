"""Run monitoring helpers."""

from __future__ import annotations

from pathlib import Path

from researchforge.core.paths import ensure_project_root
from researchforge.operations.run_registry import read_run_registry


def monitor_run(root: str | Path | None, run_id: str) -> dict:
    project_root = ensure_project_root(root)
    run = next((r for r in read_run_registry(project_root).get("runs", []) if r.get("run_id") == run_id), None)
    if not run:
        raise FileNotFoundError(f"Unknown run: {run_id}")
    missing = []
    if run.get("status") == "completed" and run.get("metrics_file") and not (project_root / run["metrics_file"]).exists():
        missing.append("metrics_file")
    return {"run": run, "missing": missing}

