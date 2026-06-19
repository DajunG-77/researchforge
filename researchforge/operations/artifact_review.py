"""Artifact-aware manuscript review."""

from __future__ import annotations

from pathlib import Path

from researchforge.core.io import read_json, read_yaml
from researchforge.core.paths import ensure_project_root
from researchforge.operations.claim_audit import audit_claims
from researchforge.operations.reproducibility import reproducibility_audit


def artifact_aware_review(root: str | Path | None = None, mode: str = "artifact-aware") -> dict:
    project_root = ensure_project_root(root)
    claim_report = audit_claims(project_root)
    repro_report = reproducibility_audit(project_root)
    claims = (read_yaml(project_root / "claims" / "claims.yaml", default={}) or {}).get("claims", [])
    issues = []
    for claim in claims:
        if claim.get("support_status") == "unsupported" or not claim.get("allowed_in_manuscript", False):
            issues.append({"type": "unsupported_claim", "claim_id": claim.get("claim_id"), "message": "Claim is blocked by audit."})
    if repro_report.get("reproducibility_status") == "fail":
        issues.append({"type": "reproducibility_gap", "missing": repro_report.get("missing_items", [])})
    graph = read_json(project_root / "literature" / "paper_graph.json", default={}) or {}
    if not graph.get("papers"):
        issues.append({"type": "missing_paper_graph", "message": "No paper graph available for artifact-aware review."})
    report = {"mode": mode, "issues": issues, "claim_audit": claim_report, "reproducibility": repro_report}
    lines = ["# Artifact-Aware Review", "", f"Mode: {mode}", "", "## Issues"]
    lines.extend([f"- {issue['type']}: {issue}" for issue in issues] or ["- no issues"])
    (project_root / "reviews" / "artifact_aware_review.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return report

