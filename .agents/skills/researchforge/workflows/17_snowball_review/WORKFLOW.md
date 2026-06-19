# Snowball Review

## Purpose

Start from seed papers, follow references and citations, and build a citation graph.

## Inputs

Seed `paper_id`, depth, and optional connector sources for unresolved references.

## Outputs

`literature/snowball_trace.json` and `literature/citation_graph.json`.

## Quality Gates

- Record the seed and traversal depth.
- Mark unresolved references instead of inventing metadata.

## Example Invocation

```bash
rf-snowball --paper-id P001 --depth 1
```
