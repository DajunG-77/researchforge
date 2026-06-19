"""Generate structured gap maps from evidence graphs."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from researchforge.core.ids import next_id
from researchforge.core.io import read_json, read_yaml, write_yaml
from researchforge.core.paths import ensure_project_root
from researchforge.operations.init_project import utc_now


def generate_gap_map(root: str | Path | None = None) -> dict[str, Any]:
    project_root = ensure_project_root(root)
    graph = read_json(project_root / "literature" / "evidence_graph.json", default={})
    evidence = graph.get("evidence_items", []) if isinstance(graph, dict) else []
    gaps = []
    for item in evidence:
        if item.get("evidence_type") in {"limitation", "contradiction"}:
            gap_id = next_id([gap["gap_id"] for gap in gaps], "G")
            gap_type = "reproducibility" if "reproduc" in str(item.get("text", "")).lower() else "methodological"
            gaps.append({
                "gap_id": gap_id,
                "gap_type": gap_type,
                "description": item.get("text", "Evidence indicates an unresolved limitation."),
                "linked_evidence": [item.get("evidence_id", "unknown")],
                "severity": "medium",
                "opportunity": "Convert the limitation into a testable research direction.",
            })
    paper_graph = read_json(project_root / "literature" / "paper_graph.json", default={}) or {}
    for paper in paper_graph.get("papers", []):
        for limitation in paper.get("limitations", []):
            gap_id = next_id([gap["gap_id"] for gap in gaps], "G")
            text = str(limitation)
            gap_type = "reproducibility" if "code" in text.lower() or "reproduc" in text.lower() else "methodological"
            gaps.append({
                "gap_id": gap_id,
                "gap_type": gap_type,
                "description": text,
                "linked_evidence": [paper.get("paper_id", "unknown")],
                "severity": "medium",
                "opportunity": "Convert the paper limitation into a testable experiment or reproducibility check.",
            })
        if not paper.get("code_links"):
            gap_id = next_id([gap["gap_id"] for gap in gaps], "G")
            gaps.append({
                "gap_id": gap_id,
                "gap_type": "reproducibility",
                "description": f"Paper {paper.get('paper_id', 'unknown')} has no registered code availability.",
                "linked_evidence": [paper.get("paper_id", "unknown")],
                "severity": "medium",
                "opportunity": "Require code or implementation details before relying on the result.",
            })
    if not gaps:
        gaps.append({
            "gap_id": "G001",
            "gap_type": "empirical",
            "description": "No explicit limitation evidence has been registered yet.",
            "linked_evidence": [],
            "severity": "unknown",
            "opportunity": "Add evidence before claiming novelty.",
        })
    write_yaml(project_root / "gaps" / "gaps.yaml", {"gaps": gaps})
    md = ["# Gap Map", ""]
    for gap in gaps:
        md.append(f"## {gap['gap_id']} - {gap['gap_type']}")
        md.append(gap["description"])
        md.append(f"Linked evidence: {', '.join(gap['linked_evidence']) or 'none'}")
        md.append("")
    (project_root / "gaps" / "gap_map.md").write_text("\n".join(md), encoding="utf-8")
    project = read_yaml(project_root / "project.yaml", default={})
    project["gaps"] = [gap["gap_id"] for gap in gaps]
    project["updated_at"] = utc_now()
    write_yaml(project_root / "project.yaml", project)
    return {"gaps": gaps}
