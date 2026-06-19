"""Ablation table generation."""

from __future__ import annotations

from pathlib import Path

from researchforge.core.io import write_csv
from researchforge.core.paths import ensure_project_root
from researchforge.operations.run_registry import read_run_registry


def ablation_table(root: str | Path | None, experiment_id: str) -> dict:
    project_root = ensure_project_root(root)
    runs = [r for r in read_run_registry(project_root).get("runs", []) if r.get("experiment_id") == experiment_id]
    rows = [{"run_id": r.get("run_id"), "status": r.get("status"), "metrics_file": r.get("metrics_file"), "notes": r.get("notes", "")} for r in runs]
    path = project_root / "experiments" / experiment_id / "ablation_table.csv"
    write_csv(path, rows, ["run_id", "status", "metrics_file", "notes"])
    return {"experiment_id": experiment_id, "rows": rows, "path": str(path)}

