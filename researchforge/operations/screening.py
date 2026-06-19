"""Paper screening and ranking."""

from __future__ import annotations

from pathlib import Path

from researchforge.connectors.base import PaperRecord
from researchforge.core.io import write_csv
from researchforge.core.paths import ensure_project_root


def _contains_score(text: str, terms: list[str]) -> int:
    low = text.lower()
    return sum(1 for term in terms if term and term in low)


def screen_papers(root: str | Path | None, papers: list[PaperRecord], topic: str = "") -> list[dict]:
    project_root = ensure_project_root(root)
    topic_terms = topic.lower().split()
    rows = []
    for paper in papers:
        combined = " ".join([paper.title, paper.abstract, " ".join(paper.baselines), " ".join(paper.datasets), " ".join(paper.metrics)])
        topical = _contains_score(combined, topic_terms)
        method = int(bool(paper.baselines or "method" in combined.lower()))
        experiment = int(bool(paper.datasets or paper.metrics))
        baseline = int(bool(paper.baselines))
        recency = max(0, (paper.year or 0) - 2015) / 10
        citation_signal = min(paper.citation_count, 100) / 100
        score = topical * 3 + method + experiment + baseline + recency + citation_signal
        rows.append({
            "paper_id": paper.paper_id,
            "title": paper.title,
            "year": paper.year or "",
            "source": ",".join(p.get("source_name", "") for p in paper.source_provenance),
            "relevance_score": round(score, 3),
            "novelty_relevance": topical,
            "method_relevance": method,
            "experiment_relevance": experiment,
            "baseline_relevance": baseline,
            "include_decision": "include" if score >= 2 else "exclude",
            "exclude_reason": "" if score >= 2 else "low topical or experimental relevance",
            "notes": "Citation count used only as one signal.",
        })
    rows.sort(key=lambda row: row["relevance_score"], reverse=True)
    write_csv(project_root / "literature" / "screening_table.csv", rows, ["paper_id", "title", "year", "source", "relevance_score", "novelty_relevance", "method_relevance", "experiment_relevance", "baseline_relevance", "include_decision", "exclude_reason", "notes"])
    return rows

