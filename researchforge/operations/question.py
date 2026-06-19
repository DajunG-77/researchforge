"""Research question compilation."""

from __future__ import annotations

from pathlib import Path

from researchforge.core.ids import next_id
from researchforge.core.io import read_yaml, write_yaml
from researchforge.core.paths import ensure_project_root
from researchforge.operations.init_project import utc_now


def compile_question(
    root: str | Path | None = None,
    *,
    text: str,
    scope: str = "draft",
    success_criteria: list[str] | None = None,
) -> dict:
    """Register a research question without inventing evidence."""
    project_root = ensure_project_root(root)
    project = read_yaml(project_root / "project.yaml", default={})
    existing = project.setdefault("research_questions", [])
    question_id = next_id(existing, "RQ")
    question = {
        "question_id": question_id,
        "text": text,
        "scope": scope,
        "success_criteria": success_criteria or ["Evidence, protocol, and claim gates are registered before manuscript use."],
        "status": "draft",
    }
    existing.append(question_id)
    project["updated_at"] = utc_now()
    write_yaml(project_root / "project.yaml", project)
    questions_path = project_root / "research_questions.yaml"
    questions_doc = read_yaml(questions_path, default={"research_questions": []}) or {"research_questions": []}
    questions_doc.setdefault("research_questions", []).append(question)
    write_yaml(questions_path, questions_doc)
    return question
