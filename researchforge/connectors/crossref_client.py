"""Crossref REST connector."""

from __future__ import annotations

from typing import Any

from researchforge.connectors.base import HTTPConnector, PaperRecord, SearchResult, provenance


class CrossrefClient(HTTPConnector):
    source_name = "crossref"
    endpoint = "https://api.crossref.org/works"

    def __init__(self, mailto: str | None = None):
        self.mailto = mailto

    def _headers(self) -> dict[str, str]:
        agent = "ResearchForge-Codex/0.2"
        if self.mailto:
            agent += f" (mailto:{self.mailto})"
        return {"User-Agent": agent}

    def search(self, query: str, limit: int, year_from: int | None = None, year_to: int | None = None) -> list[SearchResult]:
        params = {"query.bibliographic": query, "rows": limit}
        try:
            payload = self._get_json(self.endpoint, params=params, headers=self._headers())
        except Exception:
            return []
        results = []
        for item in payload.get("message", {}).get("items", []):
            result = self._normalize_result(item, query)
            if year_from and result.year and result.year < year_from:
                continue
            if year_to and result.year and result.year > year_to:
                continue
            results.append(result)
        return results

    def get_paper(self, identifier: str) -> PaperRecord | None:
        doi = identifier.replace("https://doi.org/", "")
        try:
            payload = self._get_json(f"{self.endpoint}/{doi}", headers=self._headers())
        except Exception:
            return None
        message = payload.get("message", payload)
        item = message.get("items", [message])[0] if isinstance(message, dict) else payload
        return self.normalize(item)

    def _year(self, item: dict[str, Any]) -> int | None:
        for key in ["published-print", "published-online", "issued"]:
            parts = (item.get(key) or {}).get("date-parts", [])
            if parts and parts[0]:
                return parts[0][0]
        return None

    def _normalize_result(self, item: dict[str, Any], query: str) -> SearchResult:
        title = (item.get("title") or [""])[0]
        authors = [" ".join([a.get("given", ""), a.get("family", "")]).strip() for a in item.get("author", [])]
        return SearchResult(
            source="crossref",
            title=title,
            authors=[a for a in authors if a],
            year=self._year(item),
            venue=(item.get("container-title") or [""])[0],
            url=item.get("URL", ""),
            source_ids={"doi": (item.get("DOI") or "").lower()},
            source_provenance=provenance("crossref", query, self.endpoint),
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
            venue=result.venue,
            url=result.url,
            source_provenance=[result.source_provenance],
        )
