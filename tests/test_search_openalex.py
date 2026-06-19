import json
from pathlib import Path

from researchforge.connectors.openalex_client import OpenAlexClient


def test_openalex_normalizes_mocked_response(monkeypatch):
    payload = json.loads(Path("tests/fixtures/openalex_search.json").read_text())
    client = OpenAlexClient()
    monkeypatch.setattr(client, "_get_json", lambda url, params=None, headers=None: payload)

    results = client.search("native gate", limit=1)

    assert results[0].source_ids["openalex_id"] == "https://openalex.org/W123"
    assert results[0].source_ids["doi"] == "10.1234/example"
    assert results[0].venue == "Journal of Examples"
    assert results[0].open_access_status == "open"
