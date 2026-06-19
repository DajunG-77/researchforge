# ResearchForge Codex Agent Guide

ResearchForge Codex is local-first. Agents must preserve artifact traceability, avoid fabricating citations or results, and prefer updating structured files over relying on conversation memory.

## Rules

- Read `project.yaml` and `state.json` before changing a ResearchForge project.
- Register experiments and runs before interpreting results.
- Do not mark a run completed unless metrics exist.
- Do not export unsupported claims into manuscripts.
- Do not invent DOI values, URLs, citations, metrics, figures, or experiment results.
- Do not add hidden network calls, scraping, payment logic, credential access, or destructive file operations.

## Primary Skill

Use `$researchforge` for research project automation, evidence graphs, experiment protocols, run ledgers, claim audits, manuscripts, reviewer reports, revision matrices, and reproducibility audits.
