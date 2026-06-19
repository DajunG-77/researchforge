"""Build literature evidence graphs."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from researchforge.core.io import read_csv, read_json, read_yaml, write_json
from researchforge.core.paths import ensure_project_root


def _read_evidence(path: Path) -> dict[str, Any] | list[dict[str, Any]] | None:
    if path.suffix == ".json":
        return read_json(path, default=None)
    if path.suffix in {".yaml", ".yml"}:
        return read_yaml(path, default=None)
    return None


def collect_evidence(root: Path) -> list[dict[str, Any]]:
    evidence: list[dict[str, Any]] = []
    for directory in [root / "evidence", root / "literature" / "evidence"]:
        if directory.exists():
            for path in sorted([*directory.glob("*.yaml"), *directory.glob("*.yml"), *directory.glob("*.json")]):
                data = _read_evidence(path)
                if isinstance(data, dict):
                    if "evidence_items" in data and isinstance(data["evidence_items"], list):
                        evidence.extend([item for item in data["evidence_items"] if isinstance(item, dict)])
                    else:
                        evidence.append(data)
                elif isinstance(data, list):
                    evidence.extend([item for item in data if isinstance(item, dict)])
    return evidence


def build_literature_graph(root: str | Path | None = None) -> dict[str, Any]:
    """Create literature/evidence_graph.json and report orphan evidence."""
    project_root = ensure_project_root(root)
    papers = read_csv(project_root / "literature" / "literature_matrix.csv")
    paper_ids = {paper.get("paper_id") for paper in papers}
    evidence_items = collect_evidence(project_root)
    orphan = [item for item in evidence_items if item.get("paper_id") not in paper_ids]
    graph = {
        "papers": papers,
        "evidence_items": evidence_items,
        "orphan_evidence_items": [item.get("evidence_id", "unknown") for item in orphan],
        "links": [
            {"paper_id": item.get("paper_id"), "evidence_id": item.get("evidence_id"), "strength": item.get("strength", "weak")}
            for item in evidence_items
            if item.get("paper_id") in paper_ids
        ],
    }
    write_json(project_root / "literature" / "evidence_graph.json", graph)
    return graph
