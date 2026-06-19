import json
from pathlib import Path

from researchforge.connectors.semantic_scholar_client import SemanticScholarClient


def test_semantic_scholar_normalizes_mocked_response(monkeypatch):
    payload = json.loads(Path("tests/fixtures/semantic_search.json").read_text())
    client = SemanticScholarClient(api_key=None)
    monkeypatch.setattr(client, "_get_json", lambda url, params=None, headers=None: payload)

    results = client.search("native gate diffusion", limit=1)

    assert results[0].source_ids["semantic_scholar_id"] == "S2-001"
    assert results[0].tldr == "Short summary."
    assert results[0].citation_count == 11
    assert results[0].pdf_url == "https://example.org/open.pdf"


def test_semantic_scholar_missing_key_degrades_with_rate_limit_note():
    client = SemanticScholarClient(api_key=None)
    assert "rate limits" in client.availability_note().lower()
