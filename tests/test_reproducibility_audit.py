from researchforge.core.io import write_yaml
from researchforge.operations.reproducibility import reproducibility_audit


def test_completed_runs_missing_metrics_fail_audit(project_root):
    write_yaml(project_root / "runs" / "run_registry.yaml", {"runs":[{"run_id":"RUN001","experiment_id":"E001","status":"completed","git_commit":"unknown","command":"python run.py","config_file":"config.yaml","environment":{"python":"3"},"started_at":"now","finished_at":"now","outputs":[],"metrics_file":"metrics/missing.csv","logs":["logs/run.log"],"figures":[],"notes":""}]})
    report = reproducibility_audit(project_root)
    assert report["reproducibility_status"] == "fail"
    assert "RUN001:metrics_file" in report["missing_items"]


def test_pending_runs_do_not_fail_whole_project(project_root):
    write_yaml(project_root / "runs" / "run_registry.yaml", {"runs":[{"run_id":"RUN001","experiment_id":"E001","status":"pending","git_commit":"unknown","command":"","config_file":"","environment":{},"started_at":"","finished_at":"","outputs":[],"metrics_file":"","logs":[],"figures":[],"notes":""}]})
    report = reproducibility_audit(project_root)
    assert "RUN001:metrics_file" not in report["missing_items"]


def test_completed_run_requires_registered_protocol(project_root):
    (project_root / "metrics" / "m.csv").write_text("metric,value\nloss,1\n", encoding="utf-8")
    (project_root / "config.yaml").write_text("seed: 1\n", encoding="utf-8")
    (project_root / "logs" / "run.log").write_text("ok\n", encoding="utf-8")
    write_yaml(project_root / "runs" / "run_registry.yaml", {"runs":[{"run_id":"RUN001","experiment_id":"E001","status":"completed","git_commit":"unknown","command":"python run.py","config_file":"config.yaml","environment":{"python":"3"},"started_at":"now","finished_at":"now","outputs":[],"metrics_file":"metrics/m.csv","logs":["logs/run.log"],"figures":[],"notes":""}]})
    report = reproducibility_audit(project_root)
    assert report["reproducibility_status"] == "fail"
    assert "RUN001:protocol" in report["missing_items"]
