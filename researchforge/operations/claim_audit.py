"""Claim support auditing and manuscript gates."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from researchforge.core.io import read_csv, read_json, read_yaml, write_json, write_yaml
from researchforge.core.paths import ensure_project_root
from researchforge.core.state import transition_stage
from researchforge.core.validation import validate_data
from researchforge.operations.init_project import utc_now
from researchforge.operations.literature_graph import collect_evidence
from researchforge.operations.run_registry import read_run_registry

SUPPORTED = {"literature_supported", "experiment_supported"}


def _support_has(support: Any, key: str) -> bool:
    if isinstance(support, dict):
        return bool(support.get(key))
    if isinstance(support, list):
        return any(isinstance(item, dict) and item.get(key) for item in support)
    return False


def _support_values(support: Any, key: str) -> list[str]:
    if isinstance(support, dict):
        value = support.get(key)
        return [value] if value else []
    if isinstance(support, list):
        return [item[key] for item in support if isinstance(item, dict) and item.get(key)]
    return []


def _registered_papers(root: Path) -> set[str]:
    rows = read_csv(root / "literature" / "literature_matrix.csv")
    project = read_yaml(root / "project.yaml", default={}) or {}
    return {row.get("paper_id", "") for row in rows if row.get("paper_id")} | set(project.get("papers", []))


def _registered_evidence(root: Path) -> dict[str, dict[str, Any]]:
    graph = read_json(root / "literature" / "evidence_graph.json", default={}) or {}
    items = graph.get("evidence_items", []) if isinstance(graph, dict) else []
    if not items:
        items = collect_evidence(root)
    return {item.get("evidence_id"): item for item in items if isinstance(item, dict) and item.get("evidence_id")}


def _protocol_exists(root: Path, experiment_id: str) -> bool:
    return bool(experiment_id) and (root / "experiments" / experiment_id / "protocol.yaml").exists()


def check_claim_support(root: Path, claim: dict[str, Any]) -> tuple[str, list[str]]:
    """Return support status and issues after checking local artifacts."""
    issues: list[str] = []
    status = claim.get("support_status", "unsupported")
    support = claim.get("support", {})
    claim_type = claim.get("claim_type")
    if status == "literature_supported" or claim_type == "literature":
        if not _support_has(support, "paper_id"):
            issues.append("literature claims require paper_id")
        if not _support_has(support, "evidence_id"):
            issues.append("literature claims require evidence_id")
        paper_ids = _registered_papers(root)
        evidence = _registered_evidence(root)
        for paper_id in _support_values(support, "paper_id"):
            if paper_id not in paper_ids:
                issues.append(f"paper {paper_id} is not registered")
        for evidence_id in _support_values(support, "evidence_id"):
            item = evidence.get(evidence_id)
            if item is None:
                issues.append(f"evidence {evidence_id} is not registered")
                continue
            for paper_id in _support_values(support, "paper_id"):
                if item.get("paper_id") and item.get("paper_id") != paper_id:
                    issues.append(f"evidence {evidence_id} belongs to paper {item.get('paper_id')}, not {paper_id}")
    if status == "experiment_supported" or claim_type == "experimental":
        if not _support_has(support, "experiment_id"):
            issues.append("experimental claims require experiment_id")
        if not _support_has(support, "run_id"):
            issues.append("experimental claims require completed run_id")
        if not _support_has(support, "metrics_file"):
            issues.append("experimental claims require metrics_file")
        registry = read_run_registry(root)
        runs = {run.get("run_id"): run for run in registry.get("runs", [])}
        run_ids = []
        if isinstance(support, dict) and support.get("run_id"):
            run_ids.append(support["run_id"])
        if isinstance(support, list):
            run_ids.extend([item.get("run_id") for item in support if isinstance(item, dict) and item.get("run_id")])
        for run_id in run_ids:
            run = runs.get(run_id)
            if not run or run.get("status") != "completed":
                issues.append(f"run {run_id} is not completed")
                continue
            run_experiment = run.get("experiment_id", "")
            for experiment_id in _support_values(support, "experiment_id"):
                if run_experiment != experiment_id:
                    issues.append(f"run {run_id} belongs to experiment {run_experiment}, not {experiment_id}")
            if run_experiment and not _protocol_exists(root, run_experiment):
                issues.append(f"experiment {run_experiment} has no registered protocol")
            run_metrics = run.get("metrics_file", "")
            if not run_metrics or not (root / run_metrics).exists():
                issues.append(f"run {run_id} has no existing metrics_file")
            for metrics_file in _support_values(support, "metrics_file"):
                if run_metrics and metrics_file != run_metrics:
                    issues.append(f"claim metrics_file {metrics_file} does not match run {run_id} metrics_file {run_metrics}")
                if not (root / metrics_file).exists():
                    issues.append(f"claim metrics_file {metrics_file} does not exist")
    if issues and status in SUPPORTED:
        return "unsupported", issues
    return status, issues


def audit_claims(root: str | Path | None = None) -> dict[str, Any]:
    """Audit claims, update manuscript eligibility, and write reports."""
    project_root = ensure_project_root(root)
    claims_path = project_root / "claims" / "claims.yaml"
    doc = read_yaml(claims_path, default={"claims": []}) or {"claims": []}
    claims = doc.setdefault("claims", [])
    blocked: list[str] = []
    weak: list[str] = []
    supported: list[str] = []
    issues: dict[str, list[str]] = {}
    for claim in claims:
        status, claim_issues = check_claim_support(project_root, claim)
        claim["support_status"] = status
        if claim_issues:
            issues[claim.get("claim_id", "unknown")] = claim_issues
        if status == "unsupported":
            claim["allowed_in_manuscript"] = False
            blocked.append(claim.get("claim_id", "unknown"))
        elif status == "weakly_supported":
            allowed = [section for section in claim.get("allowed_sections", []) if section in {"limitations", "future_work"}]
            claim["allowed_sections"] = allowed or ["limitations", "future_work"]
            claim["allowed_in_manuscript"] = True
            weak.append(claim.get("claim_id", "unknown"))
        else:
            claim["allowed_in_manuscript"] = True
            supported.append(claim.get("claim_id", "unknown"))
        validate_data(claim, "claim.schema.json")
    write_yaml(claims_path, doc)
    project = read_yaml(project_root / "project.yaml", default={}) or {}
    project["claims"] = [claim.get("claim_id", "unknown") for claim in claims]
    write_yaml(project_root / "project.yaml", project)
    report = {
        "audit_id": "A-CLAIMS-001",
        "audited_at": utc_now(),
        "total_claims": len(claims),
        "supported_claims": len(supported),
        "weakly_supported_claims": len(weak),
        "unsupported_claims": len(blocked),
        "blocked_claims": blocked,
        "report": "Unsupported claims are blocked. Weak claims are limited to limitations or future work.",
        "issues": issues,
    }
    write_json(project_root / "claims" / "claim_audit_report.json", report)
    lines = [
        "# Claim Audit Report",
        "",
        f"Total claims: {report['total_claims']}",
        f"Supported claims: {report['supported_claims']}",
        f"Weakly supported claims: {report['weakly_supported_claims']}",
        f"Unsupported claims: {report['unsupported_claims']}",
        "",
        "Unsupported claims are blocked from manuscript export.",
    ]
    if blocked:
        lines.append("\nBlocked claims: " + ", ".join(blocked))
    (project_root / "claims" / "claim_audit_report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    blocked_state_items = [f"claim:{claim_id} unsupported" for claim_id in blocked]
    pending = ["Resolve unsupported claims before manuscript export."] if blocked else []
    transition_stage(
        project_root,
        "10_claim_auditor",
        completed=["10_claim_auditor"],
        pending_actions=pending,
        blocked_items=blocked_state_items,
        integrity_status="claims_blocked" if blocked else "claims_audited",
    )
    return report
