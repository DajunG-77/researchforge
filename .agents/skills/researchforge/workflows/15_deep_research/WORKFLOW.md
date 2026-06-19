# Deep Research

## Purpose

Run network-capable scholarly discovery while preserving provenance and claim gates.

## Modes

- quick-scan
- socratic
- gap-hunt
- baseline-hunt
- method-map
- paper-comparison
- novelty-radar
- source-audit

## Inputs

Research topic, scope, optional year filters, and preferred public sources.

## Outputs

`results/search_*.json`, `literature/candidates.csv`, `literature/paper_graph.json`, and source verification artifacts.

## Quality Gates

- Use public scholarly APIs where possible.
- Record source provenance for every source.
- Do not bypass paywalls.
- Do not fabricate citations.
- Fall back to manual mode when network or keys are unavailable.

## Example Invocation

```bash
rf-search "MLLM visual grounding hallucination evaluation" --sources arxiv,semantic_scholar,openalex
```
