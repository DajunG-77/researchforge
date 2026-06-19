"""Collect registered metrics without inventing missing values."""

from __future__ import annotations

import csv
from pathlib import Path

from researchforge.core.io import write_json
from researchforge.core.paths import ensure_project_root
from researchforge.operations.run_registry import read_run_registry


def collect_metrics(root: str | Path | None = None) -> dict:
    project_root = ensure_project_root(root)
    registry = read_run_registry(project_root)
    summaries = []
    missing = []
    for run in registry.get("runs", []):
        metrics_file = run.get("metrics_file")
        if not metrics_file:
            missing.append(run.get("run_id", "unknown"))
            continue
        path = project_root / metrics_file
        if not path.exists():
            missing.append(run.get("run_id", "unknown"))
            continue
        if path.suffix == ".csv":
            with path.open("r", encoding="utf-8", newline="") as fh:
                rows = list(csv.DictReader(fh))
            summaries.append({"run_id": run.get("run_id"), "metrics_file": metrics_file, "rows": len(rows), "columns": list(rows[0].keys()) if rows else []})
        else:
            summaries.append({"run_id": run.get("run_id"), "metrics_file": metrics_file, "rows": "unknown", "columns": []})
    result = {"metrics": summaries, "missing_metrics": missing}
    write_json(project_root / "metrics" / "metrics_summary.json", result)
    return result
