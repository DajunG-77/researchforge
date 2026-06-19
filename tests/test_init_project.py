from researchforge.core.paths import REQUIRED_DIRS
from researchforge.core.validation import validate_project
from researchforge.operations.init_project import init_project


def test_rf_init_creates_required_files_and_directories(tmp_path):
    root = tmp_path / "rf"
    init_project("Demo", "AI", root)
    assert (root / "project.yaml").exists()
    assert (root / "state.json").exists()
    for directory in REQUIRED_DIRS:
        assert (root / directory).is_dir()
    assert validate_project(root)["valid"]
