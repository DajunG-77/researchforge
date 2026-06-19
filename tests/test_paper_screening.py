from researchforge.connectors.base import PaperRecord
from researchforge.operations.screening import screen_papers


def test_screening_uses_multiple_signals_not_only_citations(project_root):
    papers = [
        PaperRecord(paper_id="P001", title="Relevant baseline paper", year=2024, abstract="diffusion baseline dataset metric", citation_count=1, baselines=["random"], metrics=["accuracy"]),
        PaperRecord(paper_id="P002", title="Highly cited unrelated", year=2015, abstract="biology", citation_count=999),
    ]

    rows = screen_papers(project_root, papers, topic="diffusion baseline")

    assert rows[0]["paper_id"] == "P001"
    assert rows[0]["relevance_score"] > rows[1]["relevance_score"]
    assert (project_root / "literature" / "screening_table.csv").exists()
