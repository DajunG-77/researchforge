"""Add literature metadata without inventing missing fields."""

from __future__ import annotations

from pathlib import Path
from typing import Iterable

from researchforge.core.ids import next_id
from researchforge.core.io import read_csv, read_yaml, write_csv, write_yaml
from researchforge.core.paths import ensure_project_root
from researchforge.operations.init_project import utc_now

PAPER_FIELDS = ["paper_id", "title", "authors", "year", "venue", "url", "doi", "citation_key", "summary", "methods", "limitations", "relevance_to_project"]


def add_paper(
    root: str | Path | None = None,
    *,
    title: str,
    authors: str | Iterable[str] = "unknown",
    year: str | int = "unknown",
    venue: str = "unknown",
    url: str = "",
    doi: str = "",
    citation_key: str = "",
    summary: str = "",
    methods: str = "",
    limitations: str = "",
    relevance_to_project: str = "",
    create_note: bool = True,
) -> dict:
    """Append a paper to literature_matrix.csv and project.yaml."""
    project_root = ensure_project_root(root)
    matrix = project_root / "literature" / "literature_matrix.csv"
    rows = read_csv(matrix)
    paper_id = next_id([row.get("paper_id", "") for row in rows], "P")
    author_text = "; ".join(authors) if not isinstance(authors, str) else authors
    row = {
        "paper_id": paper_id,
        "title": title,
        "authors": author_text or "unknown",
        "year": str(year) if year != "" else "unknown",
        "venue": venue or "unknown",
        "url": url or "",
        "doi": doi or "",
        "citation_key": citation_key or "",
        "summary": summary or "",
        "methods": methods or "",
        "limitations": limitations or "",
        "relevance_to_project": relevance_to_project or "",
    }
    rows.append(row)
    write_csv(matrix, rows, PAPER_FIELDS)

    project = read_yaml(project_root / "project.yaml", default={})
    project.setdefault("papers", []).append(paper_id)
    project["updated_at"] = utc_now()
    write_yaml(project_root / "project.yaml", project)

    if create_note:
        note = project_root / "literature" / "papers" / f"{paper_id}.md"
        note.parent.mkdir(parents=True, exist_ok=True)
        note.write_text(
            f"# {paper_id}: {title}\n\n"
            f"- Authors: {row['authors']}\n"
            f"- Year: {row['year']}\n"
            f"- Venue: {row['venue']}\n"
            f"- DOI: {row['doi'] or 'unknown'}\n"
            f"- URL: {row['url'] or 'unknown'}\n\n"
            f"## Summary\n{summary or 'TODO'}\n",
            encoding="utf-8",
        )
    return row
