"""Structured reviewer report generation."""

from __future__ import annotations

from pathlib import Path

from researchforge.core.io import read_yaml
from researchforge.core.paths import ensure_project_root


def review_manuscript(root: str | Path | None = None) -> dict:
    project_root = ensure_project_root(root)
    claims = (read_yaml(project_root / "claims" / "claims.yaml", default={}) or {}).get("claims", [])
    reviewers = ["methodology", "domain", "statistics", "devil_advocate"]
    reports = []
    for reviewer in reviewers:
        issues = [f"Check whether claim {claim.get('claim_id')} has sufficient support for its section." for claim in claims if claim.get("support_status") != "unsupported"]
        reports.append({
            "reviewer_type": reviewer,
            "decision": "revise",
            "summary": f"{reviewer} review generated from audited claim table.",
            "major_issues": issues[:2],
            "minor_issues": [],
            "affected_claims": [claim.get("claim_id") for claim in claims],
            "affected_experiments": [],
            "affected_figures": [],
            "required_actions": ["Tighten claim wording and verify traceability table."],
        })
    lines = ["# Reviewer Council Report", ""]
    for report in reports:
        lines.append(f"## {report['reviewer_type']}")
        lines.append(f"Decision: {report['decision']}")
        lines.append(report["summary"])
        for issue in report["major_issues"]:
            lines.append(f"- Major: {issue}")
        lines.append("")
    (project_root / "reviews" / "reviewer_report.md").write_text("\n".join(lines), encoding="utf-8")
    return {"reviews": reports}
