"""Source and citation verification."""

from __future__ import annotations

from collections import defaultdict
from pathlib import Path
from typing import Any

from researchforge.core.io import read_json, read_yaml, write_json
from researchforge.core.paths import ensure_project_root


def _papers(root: Path) -> list[dict[str, Any]]:
    papers = []
    for path in sorted((root / "literature" / "papers").glob("P*.yaml")):
        paper = read_yaml(path, default={}) or {}
        paper["_path"] = str(path)
        papers.append(paper)
    graph = read_json(root / "literature" / "paper_graph.json", default={}) or {}
    papers.extend(graph.get("papers", []))
    unique = {}
    for paper in papers:
        unique[paper.get("paper_id") or paper.get("_path")] = paper
    return list(unique.values())


def verify_sources(root: str | Path | None = None) -> dict[str, Any]:
    project_root = ensure_project_root(root)
    issues = []
    by_doi: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for paper in _papers(project_root):
        doi = (paper.get("source_ids") or {}).get("doi")
        if doi:
            by_doi[doi.lower()].append(paper)
        if not paper.get("source_provenance"):
            issues.append({"paper_id": paper.get("paper_id", "unknown"), "issue": "missing provenance"})
    for doi, papers in by_doi.items():
        titles = {str(p.get("title", "")).lower() for p in papers if p.get("title")}
        years = {p.get("year") for p in papers if p.get("year")}
        if len(titles) > 1 or len(years) > 1:
            issues.append({"paper_id": ",".join(p.get("paper_id", "unknown") for p in papers), "doi": doi, "issue": "inconsistent metadata for DOI"})
    report = {"status": "verified" if not issues else "issues_found", "issues": issues}
    write_json(project_root / "literature" / "source_verification_report.json", report)
    lines = ["# Source Verification Report", "", f"Status: {report['status']}", ""]
    lines.extend([f"- {i.get('paper_id')}: {i.get('issue')}" for i in issues] or ["- no issues"])
    (project_root / "literature" / "source_verification_report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return report


def verify_citations(root: str | Path | None = None) -> dict[str, Any]:
    return verify_sources(root)


def verify_claim_support(root: str | Path | None = None) -> dict[str, Any]:
    from researchforge.operations.claim_audit import audit_claims
    return audit_claims(root)

