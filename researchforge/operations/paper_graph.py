"""Paper record import, deduplication, and graph construction."""

from __future__ import annotations

from pathlib import Path
import re
from typing import Any

from researchforge.connectors.base import PaperRecord
from researchforge.core.ids import next_id
from researchforge.core.io import read_json, read_yaml, write_json, write_yaml
from researchforge.core.paths import ensure_project_root


def title_key(title: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", title.lower()).strip()


def record_key(record: PaperRecord) -> str:
    ids = record.source_ids or {}
    for key in ["doi", "arxiv_id", "semantic_scholar_id", "openalex_id"]:
        if ids.get(key):
            return f"{key}:{ids[key].lower()}"
    return f"title:{title_key(record.title)}:{record.year or ''}"


def deduplicate_records(records: list[PaperRecord]) -> list[PaperRecord]:
    seen: dict[str, PaperRecord] = {}
    for record in records:
        key = record_key(record)
        if key not in seen:
            seen[key] = record
            continue
        existing = seen[key]
        existing.references = sorted(set(existing.references) | set(record.references))
        existing.citations = sorted(set(existing.citations) | set(record.citations))
        existing.source_provenance.extend(record.source_provenance)
    return list(seen.values())


def paper_from_search_result(item: dict[str, Any], paper_id: str) -> PaperRecord:
    return PaperRecord(
        paper_id=paper_id,
        title=item.get("title", ""),
        source_ids=item.get("source_ids", {}),
        authors=item.get("authors", []),
        year=item.get("year"),
        venue=item.get("venue", ""),
        abstract=item.get("abstract", ""),
        tldr=item.get("tldr", ""),
        url=item.get("url", ""),
        pdf_url=item.get("pdf_url", ""),
        open_access_status=item.get("open_access_status", "unknown"),
        citation_count=item.get("citation_count", 0),
        influential_citation_count=item.get("influential_citation_count", 0),
        references=item.get("references", []),
        citations=item.get("citations", []),
        source_provenance=[item.get("source_provenance", {})],
        verification_status={
            "metadata_verified": False,
            "doi_verified": bool(item.get("source_ids", {}).get("doi")),
            "title_author_year_consistent": None,
            "open_access_checked": bool(item.get("pdf_url")),
            "notes": "Imported from search results; verify before citation use.",
        },
    )


def add_search_results(root: str | Path | None, search_results_path: str | Path) -> dict:
    project_root = ensure_project_root(root)
    path = Path(search_results_path)
    if not path.is_absolute():
        path = project_root / path
    payload = read_json(path, default={}) or {}
    existing_ids = [p.stem for p in (project_root / "literature" / "papers").glob("P*.yaml")]
    records = []
    for item in payload.get("results", []):
        paper_id = next_id(existing_ids, "P")
        existing_ids.append(paper_id)
        records.append(paper_from_search_result(item, paper_id))
    return build_paper_graph(project_root, records)


def build_paper_graph(root: str | Path | None, records: list[PaperRecord] | None = None) -> dict[str, Any]:
    project_root = ensure_project_root(root)
    if records is None:
        records = []
        for path in sorted((project_root / "literature" / "papers").glob("P*.yaml")):
            data = read_yaml(path, default={}) or {}
            records.append(PaperRecord(**{k: v for k, v in data.items() if k in PaperRecord.__dataclass_fields__}))
    papers = deduplicate_records(records)
    paper_dir = project_root / "literature" / "papers"
    paper_dir.mkdir(parents=True, exist_ok=True)
    for paper in papers:
        if not paper.paper_id:
            paper.paper_id = next_id([p.stem for p in paper_dir.glob("P*.yaml")], "P")
        write_yaml(paper_dir / f"{paper.paper_id}.yaml", paper.to_dict())
    edges = []
    for paper in papers:
        edges.extend({"from": paper.paper_id, "to": ref, "relation": "reference"} for ref in paper.references)
        edges.extend({"from": cite, "to": paper.paper_id, "relation": "citation"} for cite in paper.citations)
    graph = {"papers": [paper.to_dict() for paper in papers], "citation_edges": edges}
    write_json(project_root / "literature" / "paper_graph.json", graph)
    write_json(project_root / "literature" / "citation_graph.json", {"edges": edges})
    return graph

