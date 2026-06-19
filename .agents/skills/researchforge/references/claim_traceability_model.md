# Claim Traceability Model

A claim is exportable only when it has support. Literature claims require `paper_id` and `evidence_id` that exist in local artifacts. Experimental claims require `experiment_id`, `run_id`, and `metrics_file`; the run must be completed, belong to the experiment, and point to an existing metrics file. Weak claims are limited to limitations or future work. Unsupported claims are blocked.
