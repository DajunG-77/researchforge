import pytest

from researchforge.core.io import read_yaml
from researchforge.core.validation import validate_data, validate_project


def test_example_project_and_core_artifacts_validate():
    result = validate_project("examples/mllm_visual_grounding")
    assert result["valid"], result["errors"]
    claim = read_yaml("examples/mllm_visual_grounding/claims/claims.yaml")["claims"][0]
    validate_data(claim, "claim.schema.json")


def test_invalid_claim_fails_validation():
    with pytest.raises(ValueError):
        validate_data({"claim_id": "C999", "text": "bad"}, "claim.schema.json")
