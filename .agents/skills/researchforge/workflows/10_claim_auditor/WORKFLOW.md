# Claim Auditor

## Purpose

Advance the ResearchForge state machine through the claim auditor stage while preserving traceability.

## Inputs

claims/claims.yaml

## Outputs

claim_audit_report.md/json

## Procedure

Read `project.yaml` and `state.json` if they exist. Validate the inputs, update structured artifacts, keep missing evidence as TODO or unknown, and update pending actions when appropriate.

## Required Artifacts

The stage output file, `project.yaml`, and `state.json`.

## Failure Conditions

Missing required inputs, invalid schema fields, unsupported claims presented as supported, fabricated citations, fabricated results, or completed runs without metrics.

## Quality Gates

- Experimental claims require completed run_id and metrics_file.
- Literature claims require paper_id and evidence_id.
- Unsupported claims are blocked.
- Weak claims are restricted to limitations or future work.

## Example Invocation

```bash
rf-audit
```
