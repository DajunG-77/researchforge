from researchforge.core.io import read_csv
from researchforge.operations.add_paper import add_paper


def test_add_paper_creates_p001_without_fabricating_doi(project_root):
    paper = add_paper(project_root, title="Paper", authors="A. Author", year=2024, venue="Venue")
    rows = read_csv(project_root / "literature" / "literature_matrix.csv")
    assert paper["paper_id"] == "P001"
    assert rows[0]["paper_id"] == "P001"
    assert rows[0]["doi"] == ""
    assert (project_root / "literature" / "papers" / "P001.md").exists()
