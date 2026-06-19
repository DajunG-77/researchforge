"""Project initialization."""

from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
import re

from researchforge.core.io import write_csv, write_json, write_yaml
from researchforge.core.paths import REQUIRED_DIRS


def utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def slugify(text: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return slug or "research-project"


def init_project(title: str, domain: str, root: str | Path = ".", short_name: str | None = None, overwrite: bool = False) -> dict:
    """Create a local ResearchForge project."""
    project_root = Path(root).resolve()
    project_root.mkdir(parents=True, exist_ok=True)
    project_file = project_root / "project.yaml"
    state_file = project_root / "state.json"
    if not overwrite and (project_file.exists() or state_file.exists()):
        raise FileExistsError("ResearchForge project already exists. Use a new directory or pass overwrite=True.")

    now = utc_now()
    short = short_name or slugify(title)
    project = {
        "project_id": f"RF-{slugify(short).upper()}-001",
        "title": title,
        "short_name": short,
        "domain": domain,
        "created_at": now,
        "updated_at": now,
        "current_stage": "00_intake",
        "research_questions": [],
        "papers": [],
        "evidence_items": [],
        "gaps": [],
        "hypotheses": [],
        "experiments": [],
        "runs": [],
        "claims": [],
        "manuscript_versions": [],
    }
    state = {
        "current_stage": "00_intake",
        "completed_stages": [],
        "pending_actions": ["Add research questions and literature evidence."],
        "blocked_items": [],
        "last_updated": now,
        "integrity_status": "initialized",
    }

    for directory in REQUIRED_DIRS:
        (project_root / directory).mkdir(parents=True, exist_ok=True)
    write_yaml(project_file, project)
    write_json(state_file, state)
    write_csv(
        project_root / "literature" / "literature_matrix.csv",
        [],
        ["paper_id", "title", "authors", "year", "venue", "url", "doi", "citation_key", "summary", "methods", "limitations", "relevance_to_project"],
    )
    readme = project_root / "README.md"
    if not readme.exists():
        readme.write_text(
            f"# {title}\n\n"
            f"ResearchForge project for `{domain}`. All claims, experiments, and manuscript sections must remain traceable to structured artifacts.\n",
            encoding="utf-8",
        )
    return {"root": str(project_root), "project": project, "state": state}
