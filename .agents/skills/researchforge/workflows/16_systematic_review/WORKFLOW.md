# Systematic Review

## Purpose

Generate inclusion/exclusion criteria, search multiple sources, deduplicate records, screen titles/abstracts, and produce a PRISMA-style flow table.

## Inputs

Research question, inclusion criteria, exclusion criteria, sources, and year range.

## Outputs

`literature/screening_table.csv`, `literature/prisma_flow.json`, candidate paper records, and source verification report.

## Quality Gates

- Deduplicate by DOI, arXiv ID, and normalized title.
- Do not treat citation count as the only ranking signal.
- Preserve search provenance.

## Example Invocation

```bash
rf-deep-research "systematic review topic" --sources arxiv,openalex,crossref
```
