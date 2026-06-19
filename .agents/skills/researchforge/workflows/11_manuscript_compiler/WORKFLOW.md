# Manuscript Compiler

## Purpose

Advance the ResearchForge state machine through the manuscript compiler stage while preserving traceability.

## Inputs

audited claims

## Outputs

paper_imrad.md and claim_traceability_table.csv

## Procedure

Read `project.yaml` and `state.json` if they exist. Validate the inputs, update structured artifacts, keep missing evidence as TODO or unknown, and update pending actions when appropriate.

## Required Artifacts

The stage output file, `project.yaml`, and `state.json`.

## Failure Conditions

Missing required inputs, invalid schema fields, unsupported claims presented as supported, fabricated citations, fabricated results, or completed runs without metrics.

## Quality Gates

- No unsupported claims.
- Include claim_traceability_table.csv.
- Do not fabricate citations.
- Do not fabricate results.

## Example Invocation

```bash
rf-paper
```
