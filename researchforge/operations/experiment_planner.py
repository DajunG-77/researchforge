"""Experiment planning beyond run registration."""

from __future__ import annotations

from pathlib import Path

from researchforge.core.ids import next_id
from researchforge.core.io import read_yaml, write_yaml
from researchforge.core.paths import ensure_project_root
from researchforge.operations.protocol import create_protocol


def plan_experiment(
    root: str | Path | None,
    *,
    hypothesis_id: str,
    baselines: list[str],
    metrics: list[str],
    datasets: list[str] | None = None,
) -> dict:
    if not baselines:
        raise ValueError("Experiment planner requires baselines.")
    if not metrics:
        raise ValueError("Experiment planner requires metrics.")
    project_root = ensure_project_root(root)
    hypothesis_path = project_root / "hypotheses" / f"{hypothesis_id}.yaml"
    hypothesis = read_yaml(hypothesis_path, default={}) or {}
    if not hypothesis:
        raise FileNotFoundError(f"Missing hypothesis: {hypothesis_id}")
    protocol = create_protocol(
        project_root,
        hypothesis_id,
        f"Experiment for {hypothesis_id}",
        hypothesis.get("text", "Test registered hypothesis."),
        baselines,
        datasets or ["TODO dataset"],
        metrics,
        [f"runs/{next_id([], 'E')}/RUN001/metrics.csv"],
    )
    exp_dir = project_root / "experiments" / protocol["experiment_id"]
    (exp_dir / "implementation_plan.md").write_text(
        "# Implementation Plan\n\n- Implement baseline checklist.\n- Write metrics to the registered metrics path.\n- Register runs before analysis.\n",
        encoding="utf-8",
    )
    (exp_dir / "run_template.py").write_text('"""Run template. Fill in real experiment code before execution."""\n\nraise SystemExit("Template only: implement experiment before running.")\n', encoding="utf-8")
    (exp_dir / "evaluate_template.py").write_text('"""Evaluation template. Do not fabricate metrics."""\n', encoding="utf-8")
    (exp_dir / "plot_template.py").write_text('"""Plot template. Generate figures only from metrics files."""\n', encoding="utf-8")
    write_yaml(exp_dir / "baseline_checklist.yaml", {"baselines": [{"name": b, "status": "planned"} for b in baselines], "metrics": metrics})
    return protocol

