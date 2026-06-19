"""Semantic Scholar Academic Graph connector."""

from __future__ import annotations

import os
from typing import Any

from researchforge.connectors.base import HTTPConnector, PaperRecord, SearchResult, provenance


class SemanticScholarClient(HTTPConnector):
    source_name = "semantic_scholar"
    search_endpoint = "https://api.semanticscholar.org/graph/v1/paper/search"
    paper_endpoint = "https://api.semanticscholar.org/graph/v1/paper"
    fields = "paperId,title,authors,year,abstract,tldr,citationCount,influentialCitationCount,references,citations,openAccessPdf"

    def __init__(self, api_key: str | None = None):
        self.api_key = api_key if api_key is not None else os.environ.get("SEMANTIC_SCHOLAR_API_KEY")

    def availability_note(self) -> str:
        if self.api_key:
            return "Semantic Scholar API key configured."
        return "SEMANTIC_SCHOLAR_API_KEY is not set; basic mode may hit public rate limits."

    def _headers(self) -> dict[str, str]:
        headers = {"User-Agent": "ResearchForge-Codex/0.2"}
        if self.api_key:
            headers["x-api-key"] = self.api_key
        return headers

    def search(self, query: str, limit: int, year_from: int | None = None, year_to: int | None = None) -> list[SearchResult]:
        params = {"query": query, "limit": limit, "fields": self.fields}
        try:
            payload = self._get_json(self.search_endpoint, params=params, headers=self._headers())
        except Exception:
            return []
        results = []
        for item in payload.get("data", []):
            result = self._normalize_result(item, query)
            if year_from and result.year and result.year < year_from:
                continue
            if year_to and result.year and result.year > year_to:
                continue
            results.append(result)
        return results

    def get_paper(self, identifier: str) -> PaperRecord | None:
        try:
            payload = self._get_json(f"{self.paper_endpoint}/{identifier}", params={"fields": self.fields}, headers=self._headers())
        except Exception:
            return None
        return self.normalize(payload)

    def _normalize_result(self, item: dict[str, Any], query: str) -> SearchResult:
        pdf = item.get("openAccessPdf") or {}
        return SearchResult(
            source="semantic_scholar",
            title=item.get("title") or "",
            authors=[a.get("name", "") for a in item.get("authors", []) if a.get("name")],
            year=item.get("year"),
            abstract=item.get("abstract") or "",
            tldr=(item.get("tldr") or {}).get("text", ""),
            citation_count=item.get("citationCount") or 0,
            influential_citation_count=item.get("influentialCitationCount") or 0,
            references=[r.get("paperId", "") for r in item.get("references", []) if r.get("paperId")],
            citations=[c.get("paperId", "") for c in item.get("citations", []) if c.get("paperId")],
            pdf_url=pdf.get("url", ""),
            open_access_status="open" if pdf.get("url") else "unknown",
            source_ids={"semantic_scholar_id": item.get("paperId", "")},
            source_provenance=provenance("semantic_scholar", query, self.search_endpoint),
            raw=item,
        )

    def normalize(self, record: dict[str, Any]) -> PaperRecord:
        result = self._normalize_result(record, "")
        return PaperRecord(
            paper_id="",
            title=result.title,
            source_ids=result.source_ids,
            authors=result.authors,
            year=result.year,
            abstract=result.abstract,
            tldr=result.tldr,
            pdf_url=result.pdf_url,
            open_access_status=result.open_access_status,
            citation_count=result.citation_count,
            influential_citation_count=result.influential_citation_count,
            references=result.references,
            citations=result.citations,
            source_provenance=[result.source_provenance],
        )

