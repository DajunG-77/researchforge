# Claim Traceability

Claim support statuses:

- `literature_supported`: requires `paper_id` and `evidence_id`, and both must exist in the local literature matrix/evidence graph.
- `experiment_supported`: requires `experiment_id`, a completed `run_id`, a matching metrics file, and a run that belongs to the claimed experiment.
- `weakly_supported`: may appear only in limitations or future work.
- `unsupported`: blocked from manuscript export.

ResearchForge prefers weaker status over unsupported confidence. Missing evidence stays missing.

If a supported claim points to missing paper metadata, missing evidence, a mismatched experiment, a missing protocol, or a metrics file that does not exist, the claim audit downgrades it to `unsupported` and blocks manuscript export.
