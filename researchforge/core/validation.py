"""JSON Schema validation for ResearchForge artifacts."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator

from .io import read_json, read_yaml
from .paths import PROJECT_FILE, STATE_FILE, ensure_project_root, schema_root


def load_schema(schema_name: str) -> dict[str, Any]:
    path = schema_root() / schema_name
    if not path.exists():
        raise FileNotFoundError(f"Schema not found: {path}")
    return read_json(path)


def validation_errors(data: Any, schema_name: str) -> list[str]:
    schema = load_schema(schema_name)
    validator = Draft202012Validator(schema)
    return [f"{list(error.path)}: {error.message}" for error in sorted(validator.iter_errors(data), key=str)]


def validate_data(data: Any, schema_name: str) -> None:
    errors = validation_errors(data, schema_name)
    if errors:
        raise ValueError("; ".join(errors))


def _read_artifact(path: Path) -> Any:
    if path.suffix == ".json":
        return read_json(path)
    return read_yaml(path)


def validate_file(path: str | Path, schema_name: str) -> list[str]:
    p = Path(path)
    if not p.exists():
        return [f"missing required file: {p}"]
    try:
        return validation_errors(_read_artifact(p), schema_name)
    except Exception as exc:
        return [f"{p}: {exc}"]


def validate_project(start: str | Path | None = None) -> dict[str, Any]:
    """Validate known files in a ResearchForge project."""
    project_root = ensure_project_root(start)
    errors: list[str] = []
    for filename, schema_name in [(PROJECT_FILE, "project.schema.json"), (STATE_FILE, "state.schema.json")]:
        for error in validate_file(project_root / filename, schema_name):
            errors.append(f"{filename}: {error}")

    claims_file = project_root / "claims" / "claims.yaml"
    claims_doc = read_yaml(claims_file, default={})
    for claim in claims_doc.get("claims", []) if isinstance(claims_doc, dict) else []:
        for error in validation_errors(claim, "claim.schema.json"):
            errors.append(f"claims/claims.yaml:{claim.get('claim_id', 'unknown')}: {error}")

    run_registry = read_yaml(project_root / "runs" / "run_registry.yaml", default={})
    for run in run_registry.get("runs", []) if isinstance(run_registry, dict) else []:
        for error in validation_errors(run, "run.schema.json"):
            errors.append(f"runs/run_registry.yaml:{run.get('run_id', 'unknown')}: {error}")

    for protocol_path in sorted((project_root / "experiments").glob("*/protocol.yaml")):
        for error in validate_file(protocol_path, "protocol.schema.json"):
            errors.append(f"{protocol_path.relative_to(project_root)}: {error}")

    for hypothesis_path in sorted((project_root / "hypotheses").glob("*.yaml")):
        for error in validate_file(hypothesis_path, "hypothesis.schema.json"):
            errors.append(f"{hypothesis_path.relative_to(project_root)}: {error}")

    return {"valid": not errors, "errors": errors}
