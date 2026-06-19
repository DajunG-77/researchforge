"""Manuscript compilation with claim gates."""

from __future__ import annotations

import csv
from pathlib import Path
from typing import Any

from researchforge.core.io import read_yaml, write_yaml
from researchforge.core.paths import ensure_project_root
from researchforge.core.state import transition_stage
from researchforge.operations.claim_audit import audit_claims


def _claim_sections(claim: dict[str, Any]) -> list[str]:
    sections = claim.get("allowed_sections", [])
    return sections if isinstance(sections, list) else []


def _source_manuscript_files(project_root: Path) -> list[Path]:
    generated = {"paper_imrad.md"}
    return [
        path
        for path in sorted((project_root / "manuscript").glob("*.md"))
        if path.name not in generated
    ]


def _raise_if_sources_reference_blocked_claims(project_root: Path, blocked_claim_ids: set[str]) -> None:
    violations: list[str] = []
    for path in _source_manuscript_files(project_root):
        text = path.read_text(encoding="utf-8")
        leaked = sorted(claim_id for claim_id in blocked_claim_ids if claim_id and claim_id in text)
        if leaked:
            violations.append(f"{path.name}: {', '.join(leaked)}")
    if violations:
        raise ValueError("Manuscript source references unsupported claims: " + "; ".join(violations))


def compile_manuscript(root: str | Path | None = None) -> dict[str, Any]:
    """Write a manuscript draft using only allowed claims."""
    project_root = ensure_project_root(root)
    audit = audit_claims(project_root)
    doc = read_yaml(project_root / "claims" / "claims.yaml", default={"claims": []}) or {"claims": []}
    claims = doc.get("claims", [])
    unsupported = {claim.get("claim_id") for claim in claims if claim.get("support_status") == "unsupported" or claim.get("allowed_in_manuscript") is False}
    _raise_if_sources_reference_blocked_claims(project_root, unsupported)
    allowed = [claim for claim in claims if claim.get("allowed_in_manuscript")]
    sections = {"Introduction": [], "Methods": [], "Results": [], "Discussion": [], "Limitations": [], "Future Work": []}
    for claim in allowed:
        claim_text = f"- [{claim.get('claim_id')}] {claim.get('text')}"
        allowed_sections = set(_claim_sections(claim))
        if claim.get("support_status") == "weakly_supported":
            if "future_work" in allowed_sections:
                sections["Future Work"].append(claim_text)
            else:
                sections["Limitations"].append(claim_text)
        elif "results" in allowed_sections:
            sections["Results"].append(claim_text)
        elif "methods" in allowed_sections:
            sections["Methods"].append(claim_text)
        elif "limitations" in allowed_sections:
            sections["Limitations"].append(claim_text)
        else:
            sections["Introduction"].append(claim_text)
    manuscript_lines = ["# IMRaD Draft", "", "This draft includes only audited claims allowed for manuscript use.", ""]
    for section, lines in sections.items():
        manuscript_lines.append(f"## {section}")
        manuscript_lines.extend(lines or ["- TODO: add audited claims or prose for this section."])
        manuscript_lines.append("")
    draft_path = project_root / "manuscript" / "paper_imrad.md"
    draft_path.write_text("\n".join(manuscript_lines), encoding="utf-8")
    table_path = project_root / "manuscript" / "claim_traceability_table.csv"
    with table_path.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=["claim_id", "support_status", "support", "allowed_sections", "traceability_status"])
        writer.writeheader()
        for claim in allowed:
            writer.writerow({
                "claim_id": claim.get("claim_id", ""),
                "support_status": claim.get("support_status", ""),
                "support": claim.get("support", ""),
                "allowed_sections": ";".join(_claim_sections(claim)),
                "traceability_status": "allowed",
            })
    project = read_yaml(project_root / "project.yaml", default={}) or {}
    versions = project.setdefault("manuscript_versions", [])
    if "M001" not in versions:
        versions.append("M001")
    write_yaml(project_root / "project.yaml", project)
    transition_stage(
        project_root,
        "11_manuscript_compiler",
        completed=["10_claim_auditor", "11_manuscript_compiler"],
        pending_actions=[],
        blocked_items=[],
        integrity_status="manuscript_gated",
    )
    return {"draft": str(draft_path), "traceability_table": str(table_path), "audit": audit, "claims_used": [claim.get("claim_id") for claim in allowed]}
