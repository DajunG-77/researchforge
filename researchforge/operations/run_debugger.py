"""Run debugging summaries."""

from __future__ import annotations

from pathlib import Path

from researchforge.operations.run_monitor import monitor_run


def debug_run(root: str | Path | None, run_id: str) -> dict:
    status = monitor_run(root, run_id)
    suspected = []
    if status["missing"]:
        suspected.append("missing expected outputs")
    return {"run_id": run_id, "suspected_causes": suspected, "status": status}

