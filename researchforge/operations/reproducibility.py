"""Reproducibility audit operations."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from researchforge.core.io import read_yaml, write_json
from researchforge.core.paths import ensure_project_root
from researchforge.core.state import transition_stage
from researchforge.operations.init_project import utc_now
from researchforge.operations.run_registry import read_run_registry


def reproducibility_audit(root: str | Path | None = None) -> dict[str, Any]:
    """Check reproducibility requirements without executing experiments."""
    project_root = ensure_project_root(root)
    missing: list[str] = []
    checks: list[dict[str, Any]] = []
    for required in ["project.yaml", "state.json"]:
        ok = (project_root / required).exists()
        checks.append({"item": required, "ok": ok})
        if not ok:
            missing.append(required)
    protocols = list((project_root / "experiments").glob("*/protocol.yaml"))
    checks.append({"item": "protocols", "ok": bool(protocols), "count": len(protocols)})
    registry = read_run_registry(project_root)
    for run in registry.get("runs", []):
        rid = run.get("run_id", "unknown")
        if run.get("status") == "pending":
            checks.append({"item": f"{rid}:pending", "ok": True})
            continue
        if run.get("status") == "completed":
            requirements = {
                "protocol": bool(run.get("experiment_id")) and (project_root / "experiments" / run.get("experiment_id", "") / "protocol.yaml").exists(),
                "command": bool(run.get("command")),
                "config_file": bool(run.get("config_file")) and (project_root / run.get("config_file", "")).exists(),
                "metrics_file": bool(run.get("metrics_file")) and (project_root / run.get("metrics_file", "")).exists(),
                "logs": bool(run.get("logs")) and all((project_root / log).exists() for log in run.get("logs", [])),
                "environment": bool(run.get("environment")),
            }
            for name, ok in requirements.items():
                checks.append({"item": f"{rid}:{name}", "ok": ok})
                if not ok:
                    missing.append(f"{rid}:{name}")
            for figure in run.get("figures", []):
                ok = (project_root / figure).exists()
                checks.append({"item": f"{rid}:figure:{figure}", "ok": ok})
                if not ok:
                    missing.append(f"{rid}:figure:{figure}")
    status = "pass" if not missing else "fail"
    report = {
        "audit_id": "A-REPRO-001",
        "project_id": read_yaml(project_root / "project.yaml", default={}).get("project_id", "unknown"),
        "run_id": "all",
        "checks": checks,
        "missing_items": missing,
        "reproducibility_status": status,
        "recommendations": [] if status == "pass" else ["Register missing commands, configs, metrics, logs, figures, or environment snapshots."],
        "audited_at": utc_now(),
    }
    write_json(project_root / "audits" / "reproducibility_report.json", report)
    lines = ["# Reproducibility Audit", "", f"Status: {status}", "", "## Missing Items"]
    lines.extend([f"- {item}" for item in missing] or ["- none"])
    (project_root / "audits" / "reproducibility_report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    transition_stage(
        project_root,
        "14_reproducibility_audit",
        completed=["14_reproducibility_audit"],
        pending_actions=[] if status == "pass" else ["Resolve reproducibility audit missing items."],
        blocked_items=missing,
        integrity_status="reproducibility_passed" if status == "pass" else "reproducibility_failed",
    )
    return report
