from researchforge.operations.gap_map import generate_gap_map
from researchforge.core.io import write_json


def test_gap_hunt_uses_missing_code_and_weak_reproducibility(project_root):
    write_json(project_root / "literature" / "paper_graph.json", {
        "papers": [
            {"paper_id": "P001", "limitations": ["No public code"], "code_links": [], "metrics": [], "baselines": []}
        ],
        "citation_edges": [],
    })

    result = generate_gap_map(project_root)

    descriptions = " ".join(gap["description"] for gap in result["gaps"])
    assert "code" in descriptions.lower() or "reproduc" in descriptions.lower()
