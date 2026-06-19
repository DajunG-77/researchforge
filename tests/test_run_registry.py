from researchforge.operations.run_registry import audit_runs, register_run


def test_completed_run_requires_metrics_file(project_root):
    run = register_run(project_root, experiment_id="E001", command="python run.py", status="completed", metrics_file="metrics/missing.csv")
    assert run["status"] == "invalid"
    assert "metrics_file" in run["notes"]


def test_pending_run_may_omit_metrics(project_root):
    run = register_run(project_root, experiment_id="E001", command="python run.py", status="pending")
    assert run["status"] == "pending"
    assert audit_runs(project_root)["valid"]


def test_completed_run_with_missing_command_is_reported(project_root):
    (project_root / "metrics" / "m.csv").write_text("metric,value\nloss,1\n", encoding="utf-8")
    run = register_run(project_root, experiment_id="E001", command="", status="completed", metrics_file="metrics/m.csv")
    assert run["status"] == "invalid"
