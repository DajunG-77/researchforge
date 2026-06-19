# Literature Evidence Graph

## Purpose

Advance the ResearchForge state machine through the literature evidence graph stage while preserving traceability.

## Inputs

literature_matrix.csv, evidence/*.yaml

## Outputs

literature/evidence_graph.json

## Procedure

Read `project.yaml` and `state.json` if they exist. Validate the inputs, update structured artifacts, keep missing evidence as TODO or unknown, and update pending actions when appropriate.

## Required Artifacts

The stage output file, `project.yaml`, and `state.json`.

## Failure Conditions

Missing required inputs, invalid schema fields, unsupported claims presented as supported, fabricated citations, fabricated results, or completed runs without metrics.

## Quality Gates

- Every evidence item links to a paper_id.
- Every paper_id exists in literature_matrix.csv.
- Evidence strength is explicit.
- Missing citation information is marked unknown, not invented.

## Example Invocation

```bash
rf-litgraph
```
