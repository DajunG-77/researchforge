# Design

ResearchForge Codex uses a state-machine architecture. `project.yaml` stores stable project metadata, artifact IDs, and the current stage. `state.json` stores completed stages, pending actions, blocked items, last update time, and integrity status.

Each workflow creates or updates a concrete artifact. The package never depends on conversation memory as the only source of truth. Schemas under `.agents/skills/researchforge/schemas/` define major artifact shapes.

## State Transitions

Workflow operations update `project.yaml` and `state.json` together. Claim audit moves the project to `10_claim_auditor`, manuscript compilation moves it to `11_manuscript_compiler`, and reproducibility audit moves it to `14_reproducibility_audit`. Integrity status is explicit: blocked claims produce `claims_blocked`, successful manuscript gating produces `manuscript_gated`, and reproducibility checks produce either `reproducibility_passed` or `reproducibility_failed`.
