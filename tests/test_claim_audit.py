from researchforge.core.io import read_yaml, write_json
from researchforge.operations.claim_audit import audit_claims
from researchforge.operations.add_paper import add_paper
from researchforge.operations.run_registry import register_run
from tests.conftest import write_claims


def add_literature_support(project_root):
    add_paper(project_root, title="Paper", authors="A", year=2024, venue="V")
    write_json(project_root / "literature" / "evidence_graph.json", {
        "papers": [{"paper_id": "P001"}],
        "evidence_items": [{"evidence_id": "EV001", "paper_id": "P001", "text": "traceable evidence"}],
        "orphan_evidence_items": [],
        "links": [{"paper_id": "P001", "evidence_id": "EV001", "strength": "strong"}],
    })


def test_claim_audit_blocks_unsupported_and_restricts_weak(project_root):
    add_literature_support(project_root)
    write_claims(project_root, [
        {"claim_id":"C001","text":"lit","claim_type":"literature","support_status":"literature_supported","support":{"paper_id":"P001","evidence_id":"EV001"},"allowed_in_manuscript":False,"allowed_sections":["introduction"],"risk_level":"low","notes":""},
        {"claim_id":"C002","text":"weak","claim_type":"limitation","support_status":"weakly_supported","support":{},"allowed_in_manuscript":True,"allowed_sections":["introduction","limitations"],"risk_level":"medium","notes":""},
        {"claim_id":"C003","text":"bad","claim_type":"experimental","support_status":"unsupported","support":{},"allowed_in_manuscript":True,"allowed_sections":["results"],"risk_level":"high","notes":""},
    ])
    report = audit_claims(project_root)
    claims = read_yaml(project_root / "claims" / "claims.yaml")["claims"]
    assert report["blocked_claims"] == ["C003"]
    assert claims[0]["allowed_in_manuscript"] is True
    assert claims[1]["allowed_sections"] == ["limitations"]
    assert claims[2]["allowed_in_manuscript"] is False


def test_literature_claim_requires_existing_paper_and_evidence(project_root):
    write_claims(project_root, [
        {"claim_id":"C001","text":"missing evidence","claim_type":"literature","support_status":"literature_supported","support":{"paper_id":"P999","evidence_id":"EV999"},"allowed_in_manuscript":True,"allowed_sections":["introduction"],"risk_level":"high","notes":""},
    ])
    report = audit_claims(project_root)
    claims = read_yaml(project_root / "claims" / "claims.yaml")["claims"]
    assert report["blocked_claims"] == ["C001"]
    assert claims[0]["support_status"] == "unsupported"
    assert claims[0]["allowed_in_manuscript"] is False
    assert "paper P999 is not registered" in report["issues"]["C001"]
    assert "evidence EV999 is not registered" in report["issues"]["C001"]


def test_experimental_claim_requires_run_experiment_and_metrics_match(project_root):
    (project_root / "metrics" / "m.csv").write_text("metric,value\nloss,1\n", encoding="utf-8")
    run = register_run(project_root, experiment_id="E001", command="python run.py", status="completed", metrics_file="metrics/m.csv")
    write_claims(project_root, [
        {"claim_id":"C001","text":"wrong experiment","claim_type":"experimental","support_status":"experiment_supported","support":{"experiment_id":"E002","run_id":run["run_id"],"metrics_file":"metrics/m.csv"},"allowed_in_manuscript":True,"allowed_sections":["results"],"risk_level":"high","notes":""},
    ])
    report = audit_claims(project_root)
    claims = read_yaml(project_root / "claims" / "claims.yaml")["claims"]
    assert claims[0]["support_status"] == "unsupported"
    assert claims[0]["allowed_in_manuscript"] is False
    assert f"run {run['run_id']} belongs to experiment E001, not E002" in report["issues"]["C001"]
