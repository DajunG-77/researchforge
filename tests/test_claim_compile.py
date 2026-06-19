from researchforge.operations.claim_audit import check_claim_support
from researchforge.operations.claim_compile import compile_claims
from researchforge.operations.add_paper import add_paper
from researchforge.core.io import write_json


def test_literature_claim_requires_evidence_id(project_root):
    status, issues = check_claim_support(project_root, {"claim_id":"C001","claim_type":"literature","support_status":"literature_supported","support":{"paper_id":"P001"}})
    assert status == "unsupported"
    assert any("evidence_id" in issue for issue in issues)


def test_compile_claims_uses_registered_evidence(project_root):
    add_paper(project_root, title="Paper", authors="A", year=2024, venue="V")
    write_json(project_root / "literature" / "evidence_graph.json", {"evidence_items":[{"paper_id":"P001","evidence_id":"EV001","text":"Evidence text"}]})
    result = compile_claims(project_root)
    assert result["total_claims"] == 1
    assert result["supported_claims"] == 1
