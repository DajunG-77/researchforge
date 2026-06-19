# Implementation Plan for E001

This is a template plan. It does not mark any experiment run completed.

- Implement direct MLLM prompting baseline.
- Implement chain-of-thought prompting baseline.
- Implement retrieval-augmented visual context baseline.
- Implement verifier-guided grounding pipeline.
- Record prompt templates, model identifiers, dataset split, and random seed.
- Write metrics to `runs/E001/RUN001/metrics.csv`.
- Register every run before interpreting results.
- Generate figures only from registered metrics files.
