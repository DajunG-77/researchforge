"""Compile conservative candidate claims."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from researchforge.core.ids import next_id
from researchforge.core.io import read_json, read_yaml, write_yaml
from researchforge.core.paths import ensure_project_root
from researchforge.operations.claim_audit import audit_claims
from researchforge.operations.run_registry import read_run_registry


def compile_claims(root: str | Path | None = None) -> dict[str, Any]:
    """Create candidate claims only from registered evidence and completed runs."""
    project_root = ensure_project_root(root)
    existing_doc = read_yaml(project_root / "claims" / "claims.yaml", default={"claims": []}) or {"claims": []}
    claims = existing_doc.setdefault("claims", [])
    existing_ids = [claim.get("claim_id", "") for claim in claims]
    graph = read_json(project_root / "literature" / "evidence_graph.json", default={}) or {}
    for item in graph.get("evidence_items", []):
        if item.get("paper_id") and item.get("evidence_id"):
            claim_id = next_id(existing_ids, "C")
            existing_ids.append(claim_id)
            claims.append({
                "claim_id": claim_id,
                "text": item.get("text", "Registered literature evidence exists."),
                "claim_type": "literature",
                "support_status": "literature_supported",
                "support": {"paper_id": item.get("paper_id"), "evidence_id": item.get("evidence_id")},
                "allowed_in_manuscript": True,
                "allowed_sections": ["related_work", "introduction"],
                "risk_level": "medium",
                "notes": "Compiled from registered evidence.",
            })
    registry = read_run_registry(project_root)
    for run in registry.get("runs", []):
        if run.get("status") == "completed" and run.get("metrics_file"):
            claim_id = next_id(existing_ids, "C")
            existing_ids.append(claim_id)
            claims.append({
                "claim_id": claim_id,
                "text": f"Experiment {run.get('experiment_id')} produced registered metrics in {run.get('metrics_file')}.",
                "claim_type": "experimental",
                "support_status": "experiment_supported",
                "support": {"run_id": run.get("run_id"), "metrics_file": run.get("metrics_file"), "experiment_id": run.get("experiment_id")},
                "allowed_in_manuscript": True,
                "allowed_sections": ["results"],
                "risk_level": "medium",
                "notes": "Metric values must be interpreted manually before making comparative claims.",
            })
    write_yaml(project_root / "claims" / "claims.yaml", {"claims": claims})
    return audit_claims(project_root)
