"""Run execution placeholders with strict completion rules."""

from __future__ import annotations

from pathlib import Path

from researchforge.operations.run_registry import register_run


def run_experiment(root: str | Path | None, experiment_id: str, command: str, config_file: str = "") -> dict:
    return register_run(root, experiment_id=experiment_id, command=command, config_file=config_file, status="pending", notes="Execution must be performed explicitly; this command registers the intended run.")

