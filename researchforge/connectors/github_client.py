"""Optional GitHub code artifact search."""

from __future__ import annotations

import os
from typing import Any

from researchforge.connectors.base import HTTPConnector, provenance


class GitHubClient(HTTPConnector):
    source_name = "github"
    endpoint = "https://api.github.com/search/repositories"

    def __init__(self, token: str | None = None):
        self.token = token if token is not None else os.environ.get("GITHUB_TOKEN")

    def availability_note(self) -> str:
        if self.token:
            return "GitHub token configured."
        return "GITHUB_TOKEN is not set; unauthenticated GitHub search is rate-limit constrained."

    def _headers(self) -> dict[str, str]:
        headers = {"User-Agent": "ResearchForge-Codex/0.2"}
        if self.token:
            headers["Authorization"] = f"Bearer {self.token}"
        return headers

    def search_repositories(self, query: str, limit: int = 5) -> list[dict[str, Any]]:
        try:
            payload = self._get_json(self.endpoint, params={"q": query, "per_page": limit}, headers=self._headers())
        except Exception:
            return []
        results = []
        for item in payload.get("items", []):
            results.append({
                "source": "github",
                "name": item.get("full_name", ""),
                "url": item.get("html_url", ""),
                "description": item.get("description") or "",
                "stars": item.get("stargazers_count", 0),
                "source_provenance": provenance("github", query, self.endpoint),
            })
        return results

