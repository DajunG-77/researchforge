# Gap Map

## G001 - visual grounding vs answer correctness

Many MLLM evaluations score final answers without separately verifying whether the answer is grounded in the referenced image regions.

## G002 - limited hallucination-specific evaluation

Benchmarks may report aggregate accuracy while under-reporting hallucinated objects, attributes, or spatial relations.

## G003 - missing baseline and ablation coverage

Verifier-guided grounding should be compared against direct prompting, reasoning prompts, retrieval-augmented context, and ablations.

## G004 - weak reproducibility in MLLM evaluation

The project needs registered prompts, model identifiers, dataset versions, configs, commands, metrics, logs, and figures before making claims.
