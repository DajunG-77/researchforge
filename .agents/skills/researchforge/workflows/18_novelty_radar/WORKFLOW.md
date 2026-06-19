# Novelty Radar

## Purpose

Estimate whether a proposed idea appears incremental, risky, or potentially novel by comparing it against screened papers, gaps, baselines, datasets, metrics, and reproducibility weaknesses.

## Inputs

Research idea, paper graph, gap map, screening table, and source verification report.

## Outputs

`gaps/novelty_radar.md` and ranked novelty concerns.

## Quality Gates

- Novelty is a risk assessment, not a claim of originality.
- Missing searches or weak evidence must lower confidence.

## Example Invocation

```bash
rf-novelty-radar --topic "verifier-guided MLLM visual grounding"
```
