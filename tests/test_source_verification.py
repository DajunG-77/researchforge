from researchforge.core.io import write_yaml
from researchforge.operations.source_verification import verify_sources


def test_source_verification_detects_inconsistent_title_year(project_root):
    write_yaml(project_root / "literature" / "papers" / "P001.yaml", {
        "paper_id": "P001",
        "title": "A Title",
        "year": 2024,
        "source_ids": {"doi": "10.1234/example"},
        "source_provenance": [{"source_name": "crossref"}],
        "verification_status": {"metadata_verified": False},
    })
    write_yaml(project_root / "literature" / "papers" / "P002.yaml", {
        "paper_id": "P002",
        "title": "Different Title",
        "year": 2022,
        "source_ids": {"doi": "10.1234/example"},
        "source_provenance": [{"source_name": "openalex"}],
        "verification_status": {"metadata_verified": False},
    })

    report = verify_sources(project_root)

    assert report["status"] == "issues_found"
    assert any("inconsistent metadata" in issue["issue"] for issue in report["issues"])
