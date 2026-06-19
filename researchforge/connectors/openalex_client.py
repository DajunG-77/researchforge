"""OpenAlex Works connector."""

from __future__ import annotations

from typing import Any

from researchforge.connectors.base import HTTPConnector, PaperRecord, SearchResult, provenance


class OpenAlexClient(HTTPConnector):
    source_name = "openalex"
    endpoint = "https://api.openalex.org/works"

    def search(self, query: str, limit: int, year_from: int | None = None, year_to: int | None = None) -> list[SearchResult]:
        params = {"search": query, "per-page": limit}
        if year_from or year_to:
            filters = []
            if year_from:
                filters.append(f"from_publication_date:{year_from}-01-01")
            if year_to:
                filters.append(f"to_publication_date:{year_to}-12-31")
            params["filter"] = ",".join(filters)
        try:
            payload = self._get_json(self.endpoint, params=params)
        except Exception:
            return []
        return [self._normalize_result(item, query) for item in payload.get("results", [])]

    def get_paper(self, identifier: str) -> PaperRecord | None:
        try:
            payload = self._get_json(f"{self.endpoint}/{identifier}")
        except Exception:
            return None
        return self.normalize(payload)

    def _normalize_result(self, item: dict[str, Any], query: str) -> SearchResult:
        doi = (item.get("doi") or "").replace("https://doi.org/", "")
        oa = item.get("open_access") or {}
        return SearchResult(
            source="openalex",
            title=item.get("title") or item.get("display_name") or "",
            authors=[a.get("author", {}).get("display_name", "") for a in item.get("authorships", []) if a.get("author", {}).get("display_name")],
            year=item.get("publication_year"),
            venue=(item.get("host_venue") or {}).get("display_name", ""),
            url=item.get("id", ""),
            pdf_url=oa.get("oa_url") or "",
            source_ids={"openalex_id": item.get("id", ""), "doi": doi},
            citation_count=item.get("cited_by_count") or 0,
            references=item.get("referenced_works", []) or [],
            concepts=[c.get("display_name", "") for c in item.get("concepts", []) if c.get("display_name")],
            open_access_status="open" if oa.get("is_oa") else "closed_or_unknown",
            source_provenance=provenance("openalex", query, self.endpoint),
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
            pdf_url=result.pdf_url,
            open_access_status=result.open_access_status,
            citation_count=result.citation_count,
            references=result.references,
            source_provenance=[result.source_provenance],
        )

