"""Project status summaries."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from .io import read_json, read_yaml
from .paths import ensure_project_root


def _len(value: Any) -> int:
    return len(value) if isinstance(value, list) else 0


def get_status(start: str | Path | None = None) -> dict[str, Any]:
    """Return counts and integrity status for a project."""
    project_root = ensure_project_root(start)
    project = read_yaml(project_root / "project.yaml", default={})
    state = read_json(project_root / "state.json", default={})
    claims_doc = read_yaml(project_root / "claims" / "claims.yaml", default={})
    claims = claims_doc.get("claims", []) if isinstance(claims_doc, dict) else project.get("claims", [])
    unsupported = [c for c in claims if c.get("support_status") == "unsupported" or c.get("allowed_in_manuscript") is False]
    evidence_graph = read_json(project_root / "literature" / "evidence_graph.json", default={})
    evidence_items = evidence_graph.get("evidence_items", project.get("evidence_items", [])) if isinstance(evidence_graph, dict) else []
    gaps_doc = read_yaml(project_root / "gaps" / "gaps.yaml", default={})
    gaps = gaps_doc.get("gaps", project.get("gaps", [])) if isinstance(gaps_doc, dict) else project.get("gaps", [])
    run_registry = read_yaml(project_root / "runs" / "run_registry.yaml", default={})
    runs = run_registry.get("runs", project.get("runs", [])) if isinstance(run_registry, dict) else project.get("runs", [])
    return {
        "root": str(project_root),
        "current_stage": state.get("current_stage", project.get("current_stage", "unknown")),
        "papers": _len(project.get("papers", [])),
        "evidence_items": _len(evidence_items),
        "gaps": _len(gaps),
        "hypotheses": _len(project.get("hypotheses", [])),
        "experiments": _len(project.get("experiments", [])),
        "runs": _len(runs),
        "claims": _len(claims),
        "unsupported_claims": len(unsupported),
        "pending_actions": _len(state.get("pending_actions", [])),
        "integrity_status": state.get("integrity_status", "unknown"),
    }


def format_status(status: dict[str, Any]) -> str:
    lines = [
        f"ResearchForge project: {status['root']}",
        f"Current stage: {status['current_stage']}",
        f"Integrity status: {status['integrity_status']}",
        "Counts:",
    ]
    for key in ["papers", "evidence_items", "gaps", "hypotheses", "experiments", "runs", "claims", "unsupported_claims", "pending_actions"]:
        lines.append(f"  {key}: {status[key]}")
    return "\n".join(lines)
