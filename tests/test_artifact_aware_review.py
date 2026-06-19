from researchforge.operations.artifact_review import artifact_aware_review
from tests.conftest import write_claims


def test_artifact_aware_review_flags_unsupported_claims(project_root):
    write_claims(project_root, [
        {"claim_id":"C001","text":"bad","claim_type":"experimental","support_status":"unsupported","support":{},"allowed_in_manuscript":False,"allowed_sections":[],"risk_level":"high","notes":""}
    ])
    (project_root / "manuscript" / "outline.md").write_text("Draft with C001", encoding="utf-8")

    report = artifact_aware_review(project_root)

    assert any(issue["type"] == "unsupported_claim" for issue in report["issues"])
    assert (project_root / "reviews" / "artifact_aware_review.md").exists()
