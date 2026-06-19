"""Codex experiment implementation planning."""

from __future__ import annotations

from pathlib import Path

from researchforge.core.io import read_yaml
from researchforge.core.paths import ensure_project_root


def create_implementation_plan(root: str | Path | None = None, *, experiment_id: str) -> dict:
    """Create a conservative code implementation plan from a registered protocol."""
    project_root = ensure_project_root(root)
    protocol_path = project_root / "experiments" / experiment_id / "protocol.yaml"
    if not protocol_path.exists():
        raise FileNotFoundError(f"Missing protocol for {experiment_id}: {protocol_path}")
    protocol = read_yaml(protocol_path, default={})
    plan_path = project_root / "experiments" / experiment_id / "implementation_plan.md"
    metrics = protocol.get("metrics", [])
    outputs = protocol.get("expected_outputs", [])
    lines = [
        f"# Implementation Plan for {experiment_id}",
        "",
        "This plan is generated from the registered protocol and does not mark any run completed.",
        "",
        "## Tasks",
        "- Implement data/config loading from the registered config path.",
        "- Implement each baseline listed in the protocol.",
        "- Write metrics exactly to the expected output paths.",
        "- Register every execution with the run ledger before interpreting results.",
        "",
        "## Metrics",
        *[f"- {metric}" for metric in metrics],
        "",
        "## Expected Outputs",
        *[f"- {output}" for output in outputs],
    ]
    plan_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return {"experiment_id": experiment_id, "implementation_plan": str(plan_path)}
