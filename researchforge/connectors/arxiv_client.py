"""arXiv API connector."""

from __future__ import annotations

from typing import Any
from xml.etree import ElementTree

from researchforge.connectors.base import HTTPConnector, PaperRecord, SearchResult, provenance


class ArxivClient(HTTPConnector):
    source_name = "arxiv"
    endpoint = "https://export.arxiv.org/api/query"

    def search(self, query: str, limit: int, year_from: int | None = None, year_to: int | None = None) -> list[SearchResult]:
        params = {"search_query": f"all:{query}", "start": 0, "max_results": limit}
        url = self._url(self.endpoint, params)
        try:
            feed = self._fetch(url)
        except Exception:
            return []
        root = ElementTree.fromstring(feed)
        ns = {"atom": "http://www.w3.org/2005/Atom", "arxiv": "http://arxiv.org/schemas/atom"}
        results: list[SearchResult] = []
        for entry in root.findall("atom:entry", ns):
            title = " ".join((entry.findtext("atom:title", default="", namespaces=ns) or "").split())
            abstract = " ".join((entry.findtext("atom:summary", default="", namespaces=ns) or "").split())
            entry_id = entry.findtext("atom:id", default="", namespaces=ns) or ""
            arxiv_id = entry_id.rsplit("/", 1)[-1]
            published = entry.findtext("atom:published", default="", namespaces=ns) or ""
            year = int(published[:4]) if published[:4].isdigit() else None
            if year_from and year and year < year_from:
                continue
            if year_to and year and year > year_to:
                continue
            authors = [node.findtext("atom:name", default="", namespaces=ns) or "" for node in entry.findall("atom:author", ns)]
            categories = [node.attrib.get("term", "") for node in entry.findall("atom:category", ns)]
            pdf_url = ""
            for link in entry.findall("atom:link", ns):
                if link.attrib.get("title") == "pdf":
                    pdf_url = link.attrib.get("href", "")
            results.append(SearchResult(
                source="arxiv",
                title=title,
                authors=[a for a in authors if a],
                year=year,
                abstract=abstract,
                url=entry_id,
                pdf_url=pdf_url,
                source_ids={"arxiv_id": arxiv_id},
                categories=[c for c in categories if c],
                open_access_status="open",
                source_provenance=provenance("arxiv", query, url),
                raw={"id": entry_id},
            ))
        return results

    def get_paper(self, identifier: str) -> PaperRecord | None:
        results = self.search(f"id:{identifier}", 1)
        return self.normalize(results[0].to_dict()) if results else None

    def normalize(self, record: dict[str, Any]) -> PaperRecord:
        if isinstance(record, SearchResult):
            record = record.to_dict()
        return PaperRecord(
            paper_id="",
            title=record.get("title", ""),
            source_ids=record.get("source_ids", {}),
            authors=record.get("authors", []),
            year=record.get("year"),
            abstract=record.get("abstract", ""),
            url=record.get("url", ""),
            pdf_url=record.get("pdf_url", ""),
            open_access_status=record.get("open_access_status", "open"),
            source_provenance=[record.get("source_provenance", {})],
        )

