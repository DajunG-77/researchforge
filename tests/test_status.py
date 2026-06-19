from researchforge.core.status import get_status
from tests.conftest import write_claims


def test_rf_status_counts_artifacts(project_root):
    write_claims(project_root, [{"claim_id":"C001","text":"unsupported","claim_type":"literature","support_status":"unsupported","support":{},"allowed_in_manuscript":False,"allowed_sections":[],"risk_level":"high","notes":"none"}])
    status = get_status(project_root)
    assert status["papers"] == 0
    assert status["claims"] == 1
    assert status["unsupported_claims"] == 1
    assert status["pending_actions"] == 1
