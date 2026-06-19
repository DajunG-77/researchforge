# Question Compiler

## Purpose

Advance the ResearchForge state machine through the question compiler stage while preserving traceability.

## Inputs

research_brief.md, project.yaml

## Outputs

research questions in project.yaml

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
Use $researchforge to turn this idea into research questions
```
