# Run Registry

## Purpose

Advance the ResearchForge state machine through the run registry stage while preserving traceability.

## Inputs

protocol.yaml, command, config

## Outputs

runs/run_registry.yaml and run snapshots

## Procedure

Read `project.yaml` and `state.json` if they exist. Validate the inputs, update structured artifacts, keep missing evidence as TODO or unknown, and update pending actions when appropriate.

## Required Artifacts

The stage output file, `project.yaml`, and `state.json`.

## Failure Conditions

Missing required inputs, invalid schema fields, unsupported claims presented as supported, fabricated citations, fabricated results, or completed runs without metrics.

## Quality Gates

- Completed runs must have metrics.
- Completed runs must have logs.
- Completed runs should have environment info.
- Failed runs should include failure reason.

## Example Invocation

```bash
rf-register-run --experiment-id E001 --command "..."
```
