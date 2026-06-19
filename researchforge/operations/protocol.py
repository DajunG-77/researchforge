"""Hypothesis and protocol operations."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from researchforge.core.ids import next_id
from researchforge.core.io import read_yaml, write_yaml
from researchforge.core.paths import ensure_project_root
from researchforge.core.validation import validate_data
from researchforge.operations.init_project import utc_now


def create_hypothesis(root: str | Path | None, text: str, linked_gaps: list[str] | None = None) -> dict[str, Any]:
    project_root = ensure_project_root(root)
    existing = [p.stem for p in (project_root / "hypotheses").glob("H*.yaml")]
    hypothesis_id = next_id(existing, "H")
    hypothesis = {
        "hypothesis_id": hypothesis_id,
        "text": text,
        "motivation": "Derived from registered gaps and evidence.",
        "linked_gaps": linked_gaps or [],
        "required_experiments": [],
        "falsification_criteria": "A planned experiment fails to improve the primary metric against registered baselines.",
        "status": "proposed",
    }
    validate_data(hypothesis, "hypothesis.schema.json")
    write_yaml(project_root / "hypotheses" / f"{hypothesis_id}.yaml", hypothesis)
    project = read_yaml(project_root / "project.yaml", default={})
    project.setdefault("hypotheses", []).append(hypothesis_id)
    project["updated_at"] = utc_now()
    write_yaml(project_root / "project.yaml", project)
    return hypothesis


def validate_protocol(protocol: dict[str, Any]) -> None:
    validate_data(protocol, "protocol.schema.json")
    if not protocol.get("metrics"):
        raise ValueError("Protocol requires at least one metric.")
    if not protocol.get("expected_outputs"):
        raise ValueError("Protocol requires expected output paths.")


def create_protocol(
    root: str | Path | None,
    hypothesis_id: str,
    title: str,
    objective: str,
    baselines: list[str],
    datasets: list[str],
    metrics: list[str],
    expected_outputs: list[str],
    acceptance_criteria: list[str] | None = None,
    ablations: list[str] | None = None,
) -> dict[str, Any]:
    project_root = ensure_project_root(root)
    existing = [p.name for p in (project_root / "experiments").glob("E*") if p.is_dir()]
    experiment_id = next_id(existing, "E")
    protocol = {
        "experiment_id": experiment_id,
        "hypothesis_id": hypothesis_id,
        "title": title,
        "objective": objective,
        "baselines": baselines,
        "datasets": datasets,
        "metrics": metrics,
        "ablations": ablations or [],
        "expected_outputs": expected_outputs,
        "acceptance_criteria": acceptance_criteria or ["All expected outputs are produced and metrics are parseable."],
        "failure_modes": ["Missing metrics", "Unregistered configuration", "Baseline unavailable"],
    }
    validate_protocol(protocol)
    exp_dir = project_root / "experiments" / experiment_id
    exp_dir.mkdir(parents=True, exist_ok=True)
    write_yaml(exp_dir / "protocol.yaml", protocol)
    (exp_dir / "acceptance_criteria.md").write_text(
        "\n".join(["# Acceptance Criteria", *[f"- {item}" for item in protocol["acceptance_criteria"]]]),
        encoding="utf-8",
    )
    project = read_yaml(project_root / "project.yaml", default={})
    project.setdefault("experiments", []).append(experiment_id)
    project["updated_at"] = utc_now()
    write_yaml(project_root / "project.yaml", project)
    return protocol


def register_experiment(root: str | Path | None, protocol_path: str | Path) -> dict[str, Any]:
    project_root = ensure_project_root(root)
    path = Path(protocol_path)
    protocol = read_yaml(path if path.is_absolute() else project_root / path, default={})
    validate_protocol(protocol)
    project = read_yaml(project_root / "project.yaml", default={})
    experiments = project.setdefault("experiments", [])
    if protocol["experiment_id"] not in experiments:
        experiments.append(protocol["experiment_id"])
    project["updated_at"] = utc_now()
    write_yaml(project_root / "project.yaml", project)
    return protocol
