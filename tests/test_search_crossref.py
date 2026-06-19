import json
from pathlib import Path

from researchforge.connectors.crossref_client import CrossrefClient
from researchforge.connectors.doi_client import DOIClient


def test_crossref_normalizes_mocked_response(monkeypatch):
    payload = json.loads(Path("tests/fixtures/crossref_search.json").read_text())
    client = CrossrefClient(mailto="test@example.org")
    monkeypatch.setattr(client, "_get_json", lambda url, params=None, headers=None: payload)

    results = client.search("native gate", limit=1)

    assert results[0].source_ids["doi"] == "10.1234/example"
    assert results[0].title == "Crossref Native Gate Work"
    assert results[0].venue == "Example Proceedings"


def test_doi_client_validates_and_resolves_with_crossref(monkeypatch):
    payload = json.loads(Path("tests/fixtures/crossref_search.json").read_text())
    client = DOIClient()
    monkeypatch.setattr(client.crossref, "_get_json", lambda url, params=None, headers=None: payload)

    record = client.get_paper("10.1234/example")

    assert record.source_ids["doi"] == "10.1234/example"
    assert DOIClient.is_valid_doi("10.1234/example")
