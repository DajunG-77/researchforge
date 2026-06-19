"""Path helpers for local ResearchForge projects."""

from __future__ import annotations

from pathlib import Path

PROJECT_FILE = "project.yaml"
STATE_FILE = "state.json"

REQUIRED_DIRS = [
    "literature",
    "literature/papers",
    "evidence",
    "gaps",
    "hypotheses",
    "experiments",
    "runs",
    "metrics",
    "figures",
    "claims",
    "manuscript",
    "reviews",
    "revisions",
    "audits",
    "logs",
]


def find_project_root(start: str | Path | None = None) -> Path | None:
    """Return the nearest ancestor containing project.yaml and state.json."""
    current = Path(start or Path.cwd()).resolve()
    if current.is_file():
        current = current.parent
    for candidate in [current, *current.parents]:
        if (candidate / PROJECT_FILE).exists() and (candidate / STATE_FILE).exists():
            return candidate
    return None


def ensure_project_root(start: str | Path | None = None) -> Path:
    """Return a project root or raise a helpful error."""
    project_root = find_project_root(start)
    if project_root is None:
        raise FileNotFoundError("No ResearchForge project found. Run `python -m researchforge init` first.")
    return project_root


def schema_root() -> Path:
    """Return the bundled schema directory for this checkout."""
    package_file = Path(__file__).resolve()
    repo_root = package_file.parents[2]
    candidates = [
        Path.cwd() / ".agents" / "skills" / "researchforge" / "schemas",
        repo_root / ".agents" / "skills" / "researchforge" / "schemas",
    ]
    for candidate in candidates:
        if candidate.exists():
            return candidate
    return candidates[-1]
