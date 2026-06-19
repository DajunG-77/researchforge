from pathlib import Path

import pytest
import yaml

from researchforge.operations.init_project import init_project


@pytest.fixture
def project_root(tmp_path: Path) -> Path:
    root = tmp_path / "project"
    init_project("Test Project", "AI", root)
    return root


def write_claims(root: Path, claims: list[dict]) -> None:
    path = root / "claims" / "claims.yaml"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(yaml.safe_dump({"claims": claims}, sort_keys=False), encoding="utf-8")
