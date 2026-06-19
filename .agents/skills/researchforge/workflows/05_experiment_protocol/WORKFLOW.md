# Experiment Protocol

## Purpose

Advance the ResearchForge state machine through the experiment protocol stage while preserving traceability.

## Inputs

hypotheses/H###.yaml

## Outputs

experiments/E###/protocol.yaml

## Procedure

Read `project.yaml` and `state.json` if they exist. Validate the inputs, update structured artifacts, keep missing evidence as TODO or unknown, and update pending actions when appropriate.

## Required Artifacts

The stage output file, `project.yaml`, and `state.json`.

## Failure Conditions

Missing required inputs, invalid schema fields, unsupported claims presented as supported, fabricated citations, fabricated results, or completed runs without metrics.

## Quality Gates

- Every protocol links to a hypothesis_id.
- Every metric has a clear definition.
- Every baseline has an implementation or planned implementation.
- Expected outputs are explicit file paths.

## Example Invocation

```bash
rf-protocol --hypothesis-id H001 ...
```
