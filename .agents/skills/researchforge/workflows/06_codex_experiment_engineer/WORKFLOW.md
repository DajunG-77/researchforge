# Codex Experiment Engineer

## Purpose

Advance the ResearchForge state machine through the codex experiment engineer stage while preserving traceability.

## Inputs

protocol.yaml

## Outputs

implementation_plan.md and executable code plan

## Procedure

Read `project.yaml` and `state.json` if they exist. Validate the inputs, update structured artifacts, keep missing evidence as TODO or unknown, and update pending actions when appropriate.

## Required Artifacts

The stage output file, `project.yaml`, and `state.json`.

## Failure Conditions

Missing required inputs, invalid schema fields, unsupported claims presented as supported, fabricated citations, fabricated results, or completed runs without metrics.

## Quality Gates

- Inputs must exist or be marked pending.
- Outputs must be structured artifacts.
- Missing evidence or results must remain pending or unsupported.

## Example Invocation

```bash
Use $researchforge to implement experiment E001
```
