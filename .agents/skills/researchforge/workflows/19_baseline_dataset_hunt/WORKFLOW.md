# Baseline Dataset Hunt

## Purpose

Find common baselines, datasets, metrics, and benchmark protocols from paper records.

## Inputs

Topic, paper graph, screened papers, and extracted method fields.

## Outputs

`literature/baseline_table.csv` and `literature/dataset_metric_table.csv`.

## Quality Gates

- Extract from paper records, not invented defaults.
- Mark missing baselines, datasets, and metrics as gaps.

## Example Invocation

```bash
rf-baseline-hunt --topic "MLLM visual grounding"
```
