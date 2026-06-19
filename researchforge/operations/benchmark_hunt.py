"""Baseline, dataset, and code artifact discovery from paper records."""

from __future__ import annotations

from pathlib import Path

from researchforge.connectors.base import PaperRecord
from researchforge.connectors.github_client import GitHubClient
from researchforge.core.io import read_json, write_csv, write_json
from researchforge.core.paths import ensure_project_root


def _papers_from_graph(root: Path) -> list[PaperRecord]:
    graph = read_json(root / "literature" / "paper_graph.json", default={}) or {}
    return [PaperRecord(**{k: v for k, v in p.items() if k in PaperRecord.__dataclass_fields__}) for p in graph.get("papers", [])]


def find_baselines(root: str | Path | None, topic: str, papers: list[PaperRecord] | None = None) -> list[dict]:
    project_root = ensure_project_root(root)
    rows = []
    for paper in papers or _papers_from_graph(project_root):
        for baseline in paper.baselines:
            rows.append({"baseline": baseline, "paper_id": paper.paper_id, "topic": topic, "notes": "extracted from paper record"})
    write_csv(project_root / "literature" / "baseline_table.csv", rows, ["baseline", "paper_id", "topic", "notes"])
    return rows


def find_datasets(root: str | Path | None, topic: str, papers: list[PaperRecord] | None = None) -> list[dict]:
    project_root = ensure_project_root(root)
    rows = []
    for paper in papers or _papers_from_graph(project_root):
        for dataset in paper.datasets:
            rows.append({"dataset": dataset, "paper_id": paper.paper_id, "topic": topic, "metrics": ";".join(paper.metrics), "notes": "extracted from paper record"})
    write_csv(project_root / "literature" / "dataset_metric_table.csv", rows, ["dataset", "paper_id", "topic", "metrics", "notes"])
    return rows


def find_code(root: str | Path | None, paper_id: str) -> dict:
    project_root = ensure_project_root(root)
    graph = read_json(project_root / "literature" / "paper_graph.json", default={}) or {}
    paper = next((p for p in graph.get("papers", []) if p.get("paper_id") == paper_id), {})
    query = " ".join([paper.get("title", ""), paper_id]).strip()
    results = GitHubClient().search_repositories(query or paper_id, limit=5)
    output = {"paper_id": paper_id, "results": results, "note": GitHubClient().availability_note()}
    write_json(project_root / "literature" / "code_artifacts.json", output)
    return output

