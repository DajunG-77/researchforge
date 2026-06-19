from researchforge.core.io import read_json, read_yaml, write_json
from researchforge.operations.add_paper import add_paper
from researchforge.operations.claim_audit import audit_claims
from researchforge.operations.manuscript import compile_manuscript
from tests.conftest import write_claims


def add_literature_support(project_root):
    add_paper(project_root, title="Paper", authors="A", year=2024, venue="V")
    write_json(project_root / "literature" / "evidence_graph.json", {
        "papers": [{"paper_id": "P001"}],
        "evidence_items": [{"evidence_id": "EV001", "paper_id": "P001", "text": "traceable evidence"}],
        "orphan_evidence_items": [],
        "links": [{"paper_id": "P001", "evidence_id": "EV001", "strength": "strong"}],
    })


def test_claim_audit_records_blocked_state_transition(project_root):
    write_claims(project_root, [
        {"claim_id":"C001","text":"bad","claim_type":"experimental","support_status":"unsupported","support":{},"allowed_in_manuscript":True,"allowed_sections":["results"],"risk_level":"high","notes":""},
    ])
    audit_claims(project_root)
    state = read_json(project_root / "state.json")
    project = read_yaml(project_root / "project.yaml")
    assert state["current_stage"] == "10_claim_auditor"
    assert project["current_stage"] == "10_claim_auditor"
    assert "10_claim_auditor" in state["completed_stages"]
    assert "claim:C001 unsupported" in state["blocked_items"]
    assert state["integrity_status"] == "claims_blocked"


def test_manuscript_gate_records_export_transition(project_root):
    add_literature_support(project_root)
    write_claims(project_root, [
        {"claim_id":"C001","text":"lit","claim_type":"literature","support_status":"literature_supported","support":{"paper_id":"P001","evidence_id":"EV001"},"allowed_in_manuscript":True,"allowed_sections":["introduction"],"risk_level":"low","notes":""},
    ])
    compile_manuscript(project_root)
    state = read_json(project_root / "state.json")
    project = read_yaml(project_root / "project.yaml")
    assert state["current_stage"] == "11_manuscript_compiler"
    assert project["current_stage"] == "11_manuscript_compiler"
    assert "10_claim_auditor" in state["completed_stages"]
    assert "11_manuscript_compiler" in state["completed_stages"]
    assert state["integrity_status"] == "manuscript_gated"
