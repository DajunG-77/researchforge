import pytest

from researchforge.core.io import write_json
from researchforge.operations.add_paper import add_paper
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


def test_manuscript_export_fails_if_outline_references_unsupported_claim(project_root):
    write_claims(project_root, [{"claim_id":"C001","text":"bad","claim_type":"experimental","support_status":"unsupported","support":{},"allowed_in_manuscript":False,"allowed_sections":[],"risk_level":"high","notes":""}])
    (project_root / "manuscript" / "outline.md").write_text("Use C001 here", encoding="utf-8")
    with pytest.raises(ValueError):
        compile_manuscript(project_root)


def test_manuscript_generates_traceability_table(project_root):
    add_literature_support(project_root)
    write_claims(project_root, [{"claim_id":"C001","text":"lit","claim_type":"literature","support_status":"literature_supported","support":{"paper_id":"P001","evidence_id":"EV001"},"allowed_in_manuscript":True,"allowed_sections":["introduction"],"risk_level":"low","notes":""}])
    result = compile_manuscript(project_root)
    assert (project_root / "manuscript" / "claim_traceability_table.csv").exists()
    assert "C001" in (project_root / "manuscript" / "paper_imrad.md").read_text(encoding="utf-8")
    assert result["claims_used"] == ["C001"]


def test_manuscript_gate_scans_all_source_markdown_for_unsupported_claims(project_root):
    write_claims(project_root, [{"claim_id":"C001","text":"bad","claim_type":"experimental","support_status":"unsupported","support":{},"allowed_in_manuscript":False,"allowed_sections":[],"risk_level":"high","notes":""}])
    (project_root / "manuscript" / "draft_sections.md").write_text("A source draft mentions C001.", encoding="utf-8")
    with pytest.raises(ValueError, match="draft_sections.md"):
        compile_manuscript(project_root)
