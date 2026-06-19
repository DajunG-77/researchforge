# Experiment Run Ledger

Protocols describe planned experiments. The run ledger records actual execution commands, config paths, environment snapshots, git commits when available, outputs, metrics, logs, figures, notes, and status.

Pending runs may omit metrics. Completed runs require metrics and commands.

Completed runs are reproducible only when they also link to a registered experiment protocol. Experimental claims must trace from `claim_id` to `experiment_id`, then to a completed `run_id`, and finally to the run's metrics file.
