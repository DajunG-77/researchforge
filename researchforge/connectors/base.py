"""Base connector models and HTTP helpers."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from typing import Any, Protocol
from urllib import parse, request
import json


def utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


@dataclass
class SearchResult:
    source: str
    title: str
    authors: list[str] = field(default_factory=list)
    year: int | None = None
    abstract: str = ""
    url: str = ""
    pdf_url: str = ""
    venue: str = ""
    source_ids: dict[str, str] = field(default_factory=dict)
    tldr: str = ""
    citation_count: int = 0
    influential_citation_count: int = 0
    references: list[str] = field(default_factory=list)
    citations: list[str] = field(default_factory=list)
    categories: list[str] = field(default_factory=list)
    concepts: list[str] = field(default_factory=list)
    open_access_status: str = "unknown"
    source_provenance: dict[str, Any] = field(default_factory=dict)
    raw: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class PaperRecord:
    paper_id: str
    title: str
    source_ids: dict[str, str] = field(default_factory=dict)
    authors: list[str] = field(default_factory=list)
    year: int | None = None
    venue: str = ""
    abstract: str = ""
    tldr: str = ""
    url: str = ""
    pdf_url: str = ""
    open_access_status: str = "unknown"
    citation_count: int = 0
    influential_citation_count: int = 0
    references: list[str] = field(default_factory=list)
    citations: list[str] = field(default_factory=list)
    methods: list[str] = field(default_factory=list)
    datasets: list[str] = field(default_factory=list)
    baselines: list[str] = field(default_factory=list)
    metrics: list[str] = field(default_factory=list)
    main_claims: list[str] = field(default_factory=list)
    limitations: list[str] = field(default_factory=list)
    code_links: list[str] = field(default_factory=list)
    source_provenance: list[dict[str, Any]] = field(default_factory=list)
    verification_status: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


class Connector(Protocol):
    def search(self, query: str, limit: int, year_from: int | None = None, year_to: int | None = None) -> list[SearchResult]:
        ...

    def get_paper(self, identifier: str) -> PaperRecord | None:
        ...

    def normalize(self, record: dict[str, Any]) -> SearchResult:
        ...


class HTTPConnector:
    source_name = "unknown"

    def _url(self, endpoint: str, params: dict[str, Any] | None = None) -> str:
        if not params:
            return endpoint
        return endpoint + "?" + parse.urlencode({k: v for k, v in params.items() if v is not None})

    def _fetch(self, url: str, headers: dict[str, str] | None = None) -> bytes:
        req = request.Request(url, headers=headers or {"User-Agent": "ResearchForge-Codex/0.2 (mailto:researchforge@example.org)"})
        with request.urlopen(req, timeout=20) as response:
            return response.read()

    def _get_json(self, url: str, params: dict[str, Any] | None = None, headers: dict[str, str] | None = None) -> dict[str, Any]:
        payload = self._fetch(self._url(url, params), headers=headers)
        return json.loads(payload.decode("utf-8"))


def provenance(source_name: str, query: str = "", endpoint: str = "", raw_record_path: str = "") -> dict[str, Any]:
    return {
        "source_name": source_name,
        "retrieved_at": utc_now(),
        "query": query,
        "api_endpoint_or_url": endpoint,
        "raw_record_path": raw_record_path,
    }

