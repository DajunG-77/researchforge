import pytest

from researchforge.core.io import write_yaml
from researchforge.operations.experiment_planner import plan_experiment


def test_experiment_planner_requires_baselines_and_metrics(project_root):
    write_yaml(project_root / "hypotheses" / "H001.yaml", {
        "hypothesis_id": "H001",
        "text": "Test",
        "motivation": "Gap",
        "linked_gaps": ["G001"],
        "required_experiments": [],
        "falsification_criteria": "No improvement.",
        "status": "proposed",
    })

    with pytest.raises(ValueError, match="baselines"):
        plan_experiment(project_root, hypothesis_id="H001", baselines=[], metrics=["accuracy"])

    protocol = plan_experiment(project_root, hypothesis_id="H001", baselines=["random"], metrics=["accuracy"])
    assert protocol["experiment_id"] == "E001"
    assert (project_root / "experiments" / "E001" / "run_template.py").exists()
