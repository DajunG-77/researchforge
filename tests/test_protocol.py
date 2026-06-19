import pytest

from researchforge.operations.protocol import create_hypothesis, create_protocol, validate_protocol


def test_protocol_requires_hypothesis_metrics_and_outputs(project_root):
    with pytest.raises(ValueError):
        validate_protocol({"experiment_id":"E001","title":"bad","objective":"x","baselines":[],"datasets":[],"metrics":[],"ablations":[],"expected_outputs":[],"acceptance_criteria":[],"failure_modes":[]})
    hyp = create_hypothesis(project_root, "Hypothesis text", ["G001"])
    protocol = create_protocol(project_root, hyp["hypothesis_id"], "Experiment", "Objective", ["baseline"], ["dataset"], ["accuracy"], ["runs/E001/RUN001/metrics.csv"])
    assert protocol["hypothesis_id"] == "H001"
    assert protocol["metrics"]
    assert protocol["expected_outputs"]
