"""Local security checks for the ResearchForge skill bundle."""

from __future__ import annotations

from pathlib import Path

DANGEROUS_PATTERNS = [
    "rm -rf",
    "shutil.rmtree",
    "subprocess.run(['curl'",
    'subprocess.run(["curl"',
    "requests.get",
    "urllib.request",
    "eval(",
    "exec(",
    "AWS_SECRET",
    "OPENAI_API_KEY",
    "stripe",
]


def security_audit(root: str | Path | None = None) -> dict:
    repo_root = Path(root or Path.cwd()).resolve()
    targets = []
    for base in [repo_root / ".agents" / "skills" / "researchforge", repo_root / "docs"]:
        if base.exists():
            targets.extend([p for p in base.rglob("*") if p.is_file() and p.suffix in {".md", ".py", ".json"}])
    findings = []
    for path in targets:
        text = path.read_text(encoding="utf-8", errors="ignore")
        for pattern in DANGEROUS_PATTERNS:
            if pattern.lower() in text.lower():
                findings.append({"file": str(path.relative_to(repo_root)), "pattern": pattern})
    audits = repo_root / "audits"
    audits.mkdir(parents=True, exist_ok=True)
    lines = ["# Security Audit", "", "ResearchForge is local-first and should not contain hidden network, credential, payment, or destructive behavior.", "", "## Findings"]
    lines.extend([f"- {item['file']}: {item['pattern']}" for item in findings] or ["- none"])
    (audits / "security_report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return {"findings": findings, "passed": not findings}
