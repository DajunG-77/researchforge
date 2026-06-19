"""Snowball review graph construction."""

from __future__ import annotations

from pathlib import Path

from researchforge.core.io import read_yaml, write_json
from researchforge.core.paths import ensure_project_root


def snowball(root: str | Path | None, paper_id: str, depth: int = 1) -> dict:
    project_root = ensure_project_root(root)
    path = project_root / "literature" / "papers" / f"{paper_id}.yaml"
    paper = read_yaml(path, default={}) or {}
    edges = []
    for ref in paper.get("references", []):
        edges.append({"from": paper_id, "to": ref, "relation": "reference"})
    for cite in paper.get("citations", []):
        edges.append({"from": cite, "to": paper_id, "relation": "citation"})
    trace = {"seed_paper_id": paper_id, "depth": depth, "edges": edges}
    write_json(project_root / "literature" / "snowball_trace.json", trace)
    return trace

