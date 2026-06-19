---
name: researchforge
description: Use this skill for Codex-native research automation: scholarly search, paper graphs, citation graphs, source verification, systematic and snowball reviews, gap hunts, baseline and dataset hunts, novelty radar, experiment planning and implementation, run tracking, result analysis, claim auditing, manuscript compilation, artifact-aware review, revision matrices, and reproducibility audits.
---

# ResearchForge Codex

Use this skill when a user wants the full research loop: Search -> Screen -> Read -> Extract -> Verify -> Compare -> Gap -> Hypothesis -> Experiment -> Run -> Analyze -> Claim -> Paper -> Review -> Revise.

ResearchForge is network-capable through public scholarly APIs, but it remains integrity-gated. Never bypass paywalls, scrape private content, fabricate citations, fabricate source metadata, fabricate metrics, or mark experiments completed without real run artifacts.

## Main Rule

Every source must be verified. Every claim must be traceable. Every experiment must be registered. Every result must be reproducible. Unsupported claims are blocked.

## Discovery Commands

- `rf-search`
- `rf-search-arxiv`
- `rf-search-semantic`
- `rf-search-openalex`
- `rf-search-crossref`
- `rf-deep-research`
- `rf-systematic-review`
- `rf-snowball`
- `rf-gap-hunt`
- `rf-baseline-hunt`
- `rf-dataset-hunt`
- `rf-method-map`
- `rf-novelty-radar`
- `rf-source-audit`
- `rf-find-code`
- `rf-verify-sources`
- `rf-verify-citations`
- `rf-verify-claim-support`

## Experiment Commands

- `rf-plan-experiment`
- `rf-implement-experiment`
- `rf-run-experiment`
- `rf-monitor-run`
- `rf-debug-run`
- `rf-compare-runs`
- `rf-ablation`
- `rf-register-run`

## Manuscript and Audit Commands

- `rf-claims`
- `rf-audit`
- `rf-paper`
- `rf-review`
- `rf-artifact-review`
- `rf-revise`
- `rf-reproduce`
- `rf-security`

## Router Behavior

Inspect the request and read `router.md`. If project files exist, read `project.yaml` and `state.json` first. Use network search only for public scholarly sources and record provenance. If API keys or network access are unavailable, explain the missing configuration and continue in manual mode.

Prefer structured artifacts over prose: search results, paper records, paper graph, citation graph, screening table, source verification report, experiment protocol, run registry, metrics summary, claim audit, manuscript traceability table, reviewer report, revision matrix, and reproducibility report.

## Reference Loading

Read only the needed workflow file. For source search and verification, read `workflows/15_deep_research/WORKFLOW.md`. For claim support, read `references/claim_traceability_model.md`. For runs, read `references/experiment_run_model.md`. For manuscript export, read `references/manuscript_gate_model.md`.
