"""Experiment run registry operations."""

from __future__ import annotations

from pathlib import Path
import platform
import subprocess
import sys
from typing import Any

from researchforge.core.ids import next_id
from researchforge.core.io import read_yaml, write_json, write_yaml
from researchforge.core.paths import ensure_project_root
from researchforge.core.validation import validate_data
from researchforge.operations.init_project import utc_now


def _git_commit(root: Path) -> str:
    try:
        result = subprocess.run(["git", "rev-parse", "HEAD"], cwd=root, check=True, capture_output=True, text=True)
        return result.stdout.strip()
    except Exception:
        return "unknown"


def _environment_snapshot() -> dict[str, str]:
    return {"python_version": sys.version.split()[0], "platform": platform.platform(), "machine": platform.machine()}


def read_run_registry(root: Path) -> dict[str, Any]:
    return read_yaml(root / "runs" / "run_registry.yaml", default={"runs": []}) or {"runs": []}


def register_run(
    root: str | Path | None = None,
    *,
    experiment_id: str,
    command: str,
    config_file: str = "",
    status: str = "pending",
    outputs: list[str] | None = None,
    metrics_file: str = "",
    logs: list[str] | None = None,
    figures: list[str] | None = None,
    notes: str = "",
    run_id: str | None = None,
) -> dict[str, Any]:
    """Register a run and enforce completed-run metric requirements."""
    project_root = ensure_project_root(root)
    registry = read_run_registry(project_root)
    runs = registry.setdefault("runs", [])
    run_id = run_id or next_id([run.get("run_id", "") for run in runs], "RUN")
    effective_status = status
    problems: list[str] = []
    if status == "completed" and (not metrics_file or not (project_root / metrics_file).exists()):
        effective_status = "invalid"
        problems.append("Completed runs require an existing metrics_file.")
    if status == "completed" and not command:
        effective_status = "invalid"
        problems.append("Completed runs require a command.")
    now = utc_now()
    run = {
        "run_id": run_id,
        "experiment_id": experiment_id,
        "status": effective_status,
        "git_commit": _git_commit(project_root),
        "command": command,
        "config_file": config_file,
        "environment": _environment_snapshot(),
        "started_at": now,
        "finished_at": now if effective_status in {"completed", "failed", "invalid"} else "",
        "outputs": outputs or [],
        "metrics_file": metrics_file,
        "logs": logs or [],
        "figures": figures or [],
        "notes": "; ".join([notes, *problems]).strip("; "),
    }
    validate_data(run, "run.schema.json")
    runs.append(run)
    write_yaml(project_root / "runs" / "run_registry.yaml", registry)
    run_dir = project_root / "runs" / experiment_id / run_id
    run_dir.mkdir(parents=True, exist_ok=True)
    write_yaml(run_dir / "run.yaml", run)
    write_json(run_dir / "environment.json", run["environment"])
    project = read_yaml(project_root / "project.yaml", default={})
    project.setdefault("runs", []).append(run_id)
    project["updated_at"] = now
    write_yaml(project_root / "project.yaml", project)
    return run


def audit_runs(root: str | Path | None = None) -> dict[str, Any]:
    project_root = ensure_project_root(root)
    registry = read_run_registry(project_root)
    issues: list[dict[str, str]] = []
    for run in registry.get("runs", []):
        if run.get("status") == "completed":
            if not run.get("command"):
                issues.append({"run_id": run.get("run_id", "unknown"), "issue": "missing command"})
            metrics = run.get("metrics_file", "")
            if not metrics or not (project_root / metrics).exists():
                issues.append({"run_id": run.get("run_id", "unknown"), "issue": "missing metrics file"})
    return {"valid": not issues, "issues": issues}
