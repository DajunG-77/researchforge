from pathlib import Path

from researchforge.connectors.arxiv_client import ArxivClient


def test_arxiv_connector_normalizes_mocked_feed(monkeypatch):
    xml = Path("tests/fixtures/arxiv_feed.xml").read_bytes()
    client = ArxivClient()
    monkeypatch.setattr(client, "_fetch", lambda url: xml)

    results = client.search("native gate diffusion", limit=1)

    assert results[0].source == "arxiv"
    assert results[0].source_ids["arxiv_id"] == "2401.01234v1"
    assert results[0].title == "Diffusion Native Gate Synthesis"
    assert results[0].pdf_url.endswith("2401.01234v1")
    assert results[0].source_provenance["query"] == "native gate diffusion"
