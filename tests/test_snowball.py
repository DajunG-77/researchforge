from researchforge.core.io import write_yaml
from researchforge.operations.snowball import snowball


def test_snowball_builds_trace_from_seed_paper(project_root):
    write_yaml(project_root / "literature" / "papers" / "P001.yaml", {
        "paper_id": "P001",
        "title": "Seed",
        "references": ["P002"],
        "citations": ["P003"],
        "source_ids": {},
        "source_provenance": [{"source_name": "manual"}],
        "verification_status": {},
    })

    trace = snowball(project_root, "P001", depth=1)

    assert trace["seed_paper_id"] == "P001"
    assert {"from": "P001", "to": "P002", "relation": "reference"} in trace["edges"]
    assert {"from": "P003", "to": "P001", "relation": "citation"} in trace["edges"]
