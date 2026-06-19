# ResearchForge Router

Read `project.yaml` and `state.json` when present. Preserve provenance and traceability.

## Discovery

- "search papers about ...", "find papers", "scholarly search" => `rf-search` + quick-scan
- "find the latest work" => `rf-search` with recent year filters
- "search arxiv" => `rf-search-arxiv`
- "search semantic scholar" => `rf-search-semantic`
- "search openalex" => `rf-search-openalex`
- "search crossref" => `rf-search-crossref`
- "do a systematic literature review" => `16_systematic_review` + `rf-systematic-review`
- "follow citations from this paper" => `17_snowball_review` + `rf-snowball`
- "what baselines should I compare against" => `19_baseline_dataset_hunt` + `rf-baseline-hunt`
- "find datasets and metrics" => `19_baseline_dataset_hunt` + `rf-dataset-hunt`
- "find code for this paper" => `rf-find-code`
- "is this idea novel" => `18_novelty_radar` + `rf-novelty-radar`
- "verify sources", "source audit" => `rf-source-audit`

## Core Research State

- "start a project", "initialize", "new research project" => `00_intake` + `rf-init`
- "refine my idea", "turn this into research questions" => `01_question_compiler` + `rf-question`
- "organize papers", "literature review", "evidence graph" => `02_literature_evidence_graph` + `rf-litgraph`
- "what is the gap", "novelty", "research opportunity" => `03_gap_map` + `rf-gap-hunt`
- "make hypotheses", "testable claims" => `04_hypothesis_forge` + `rf-hypothesis`

## Experiment Automation

- "design experiment", "protocol", "baseline", "ablation" => `05_experiment_protocol` + `rf-protocol`
- "design and implement the experiment" => `rf-plan-experiment` + `rf-implement-experiment`
- "run and monitor the experiment" => `rf-run-experiment` + `rf-monitor-run`
- "debug this run" => `rf-debug-run`
- "compare runs" => `rf-compare-runs`
- "ablation study" => `rf-ablation`
- "register run", "record experiment output" => `07_run_registry` + `rf-register-run`

## Claims, Paper, Review

- "analyze results", "metrics", "figures", "statistical test" => `08_result_interpreter` + `rf-analyze`
- "compile claims", "what can I claim" => `09_claim_compiler` + `rf-claims`
- "audit claims", "are claims supported" => `10_claim_auditor` + `rf-audit`
- "write paper", "generate manuscript", "paper draft" => `11_manuscript_compiler` + `rf-paper`
- "review paper", "simulate reviewers" => `12_reviewer_council` + `rf-review`
- "review the manuscript against artifacts" => `rf-artifact-review`
- "revision", "rebuttal", "response matrix" => `13_revision_matrix` + `rf-revise`
- "reproduce", "reproducibility" => `14_reproducibility_audit` + `rf-reproduce`
- "security", "unsafe commands", "skill audit" => `rf-security`

If no workflow cleanly matches, ask for the missing project intent. Do not invent sources, citations, metrics, or completed experiments.
