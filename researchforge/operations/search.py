"""Scholarly search operations with provenance."""

from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from typing import Iterable

from researchforge.connectors.arxiv_client import ArxivClient
from researchforge.connectors.base import SearchResult
from researchforge.connectors.crossref_client import CrossrefClient
from researchforge.connectors.openalex_client import OpenAlexClient
from researchforge.connectors.semantic_scholar_client import SemanticScholarClient
from researchforge.core.io import write_csv, write_json
from researchforge.core.paths import ensure_project_root


CONNECTORS = {
    "arxiv": ArxivClient,
    "semantic_scholar": SemanticScholarClient,
    "semantic": SemanticScholarClient,
    "openalex": OpenAlexClient,
    "crossref": CrossrefClient,
}


def timestamp() -> str:
    return datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")


def connector_for(source: str):
    key = source.strip().lower()
    if key not in CONNECTORS:
        raise ValueError(f"Unsupported source: {source}")
    return CONNECTORS[key]()


def search_sources(
    root: str | Path | None,
    query: str,
    sources: Iterable[str],
    limit: int = 20,
    year_from: int | None = None,
    year_to: int | None = None,
) -> dict:
    """Search scholarly sources and persist raw normalized results."""
    project_root = ensure_project_root(root)
    results: list[SearchResult] = []
    errors: list[dict[str, str]] = []
    for source in sources:
        try:
            results.extend(connector_for(source).search(query, limit, year_from=year_from, year_to=year_to))
        except Exception as exc:
            errors.append({"source": source, "error": str(exc)})
    result_docs = [result.to_dict() for result in results]
    results_dir = project_root / "results"
    results_dir.mkdir(parents=True, exist_ok=True)
    output_path = results_dir / f"search_{timestamp()}.json"
    write_json(output_path, {"query": query, "sources": list(sources), "results": result_docs, "errors": errors})
    write_csv(
        project_root / "literature" / "candidates.csv",
        [{
            "title": r.get("title", ""),
            "year": r.get("year", ""),
            "source": r.get("source", ""),
            "doi": r.get("source_ids", {}).get("doi", ""),
            "arxiv_id": r.get("source_ids", {}).get("arxiv_id", ""),
            "url": r.get("url", ""),
            "pdf_url": r.get("pdf_url", ""),
            "open_access_status": r.get("open_access_status", "unknown"),
        } for r in result_docs],
        ["title", "year", "source", "doi", "arxiv_id", "url", "pdf_url", "open_access_status"],
    )
    return {"path": str(output_path), "results": result_docs, "errors": errors}

