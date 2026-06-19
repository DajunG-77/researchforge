# Research Brief

## Problem Background

Multimodal large language models can answer questions about images, charts, diagrams, and documents, but a correct-looking answer is not always visually grounded. Evaluation often needs to separate answer accuracy from hallucinated objects, attributes, spatial relations, or unsupported visual references.

## Research Objective

Evaluate whether a verifier-guided MLLM grounding pipeline can reduce hallucination rate while preserving answer accuracy compared with direct prompting, chain-of-thought prompting, and retrieval-augmented visual context baselines.

## Possible Novelty

The project focuses on separating visual grounding from answer correctness, registering prompt/model/dataset versions, and gating claims on completed runs with real metrics.

## Expected Experiments

Compare direct prompting, chain-of-thought prompting, retrieval-augmented visual context prompting, and verifier-guided grounding on a registered visual grounding benchmark.
