"""Revision matrix generation."""

from __future__ import annotations

import csv
from pathlib import Path

from researchforge.core.paths import ensure_project_root


def create_revision_matrix(root: str | Path | None = None) -> dict:
    project_root = ensure_project_root(root)
    review_path = project_root / "reviews" / "reviewer_report.md"
    rows = []
    if review_path.exists():
        text = review_path.read_text(encoding="utf-8")
        for idx, line in enumerate([line for line in text.splitlines() if line.startswith("- Major:")], start=1):
            rows.append({
                "revision_id": f"REV{idx:03d}",
                "issue_id": f"ISS{idx:03d}",
                "source_review": "reviewer_report.md",
                "severity": "major",
                "affected_claims": "unknown",
                "action": line.removeprefix("- Major: "),
                "status": "open",
                "evidence_after_revision": "pending",
            })
    if not rows:
        rows.append({"revision_id": "REV001", "issue_id": "ISS001", "source_review": "manual", "severity": "minor", "affected_claims": "", "action": "No reviewer issues registered.", "status": "open", "evidence_after_revision": "pending"})
    path = project_root / "revisions" / "revision_matrix.csv"
    with path.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    return {"revision_items": rows}
