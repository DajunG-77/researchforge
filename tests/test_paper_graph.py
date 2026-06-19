from researchforge.connectors.base import PaperRecord
from researchforge.operations.paper_graph import build_paper_graph, deduplicate_records


def test_paper_graph_deduplicates_by_doi_and_links_citations(project_root):
    records = [
        PaperRecord(paper_id="P001", title="Same Paper", year=2024, source_ids={"doi": "10.1/x"}, references=["P003"]),
        PaperRecord(paper_id="P999", title="Same Paper", year=2024, source_ids={"doi": "10.1/x"}, citations=["P004"]),
    ]

    deduped = deduplicate_records(records)
    graph = build_paper_graph(project_root, records)

    assert len(deduped) == 1
    assert len(graph["papers"]) == 1
    assert graph["citation_edges"]
