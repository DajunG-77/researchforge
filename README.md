# ResearchForge Codex

<div align="center">

<h3>A Codex-native research automation system</h3>

<p>
  <strong>Search -> Screen -> Read -> Extract -> Verify -> Compare -> Gap -> Hypothesis -> Experiment -> Run -> Analyze -> Claim -> Paper -> Review -> Revise</strong>
</p>

<p>
  <code>scholarly search</code>
  &nbsp;|&nbsp;
  <code>paper graphs</code>
  &nbsp;|&nbsp;
  <code>source verification</code>
  &nbsp;|&nbsp;
  <code>experiment ledgers</code>
  &nbsp;|&nbsp;
  <code>claim gates</code>
  &nbsp;|&nbsp;
  <code>artifact review</code>
</p>

<p>
  <a href="README.md">English</a>
  &nbsp;|&nbsp;
  <a href="README.zh-CN.md">简体中文</a>
</p>

</div>

> ResearchForge Codex is a research automation skill for Codex.
>
> It searches scholarly sources, builds paper graphs, extracts evidence, designs experiments, tracks runs, audits claims, compiles manuscripts, simulates reviewers, and checks reproducibility.
>
> Every source must be verified. Every claim must be traceable. Every experiment must be registered. Every result must be reproducible. Unsupported claims are blocked.

---

## Contents

| | | |
| --- | --- | --- |
| [1. What is ResearchForge Codex?](#1-what-is-researchforge-codex) | [2. Why not just an academic writing skill?](#2-why-not-just-an-academic-writing-skill) | [3. Core pipeline](#3-core-pipeline) |
| [4. Deep research modes](#4-deep-research-modes) | [5. Scholarly search connectors](#5-scholarly-search-connectors) | [6. Paper graph](#6-paper-graph) |
| [7. Source verification](#7-source-verification) | [8. Gap and baseline discovery](#8-gap-and-baseline-discovery) | [9. Experiment automation](#9-experiment-automation) |
| [10. Run ledger](#10-run-ledger) | [11. Claim audit](#11-claim-audit) | [12. Artifact-aware peer review](#12-artifact-aware-peer-review) |
| [13. Reproducibility audit](#13-reproducibility-audit) | [14. Example: MLLM visual grounding](#14-example-mllm-visual-grounding) | [15. Commands](#15-commands) |
| [16. Installation](#16-installation) | [17. Roadmap](#17-roadmap) | |

---

## 1. What is ResearchForge Codex?

ResearchForge Codex is a file-backed research operating system for Codex. It turns a research idea into durable artifacts: search results, paper records, evidence graphs, gap maps, hypotheses, experiment protocols, run registries, metrics summaries, claim audits, manuscripts, reviewer reports, revision matrices, and reproducibility reports.

It is local-first, but not offline-only. V2 adds network-capable scholarly discovery through public APIs while keeping project state on disk:

```text
project.yaml    -> durable project metadata and artifact IDs
state.json      -> stage progress, pending actions, blocked items, integrity status
literature/     -> search, screening, paper graph, evidence, source verification
experiments/    -> protocols, configs, implementation templates
runs/           -> run registry and run-level evidence
claims/         -> claim table and claim audit report
manuscript/     -> gated draft and claim traceability table
audits/         -> reproducibility and security reports
```

ResearchForge does not bypass paywalls, scrape private systems, fabricate citations, invent DOI values, invent metrics, or mark experiments as completed without evidence.

## 2. Why not just an academic writing skill?

Academic writing skills are useful when the main job is prose. ResearchForge is built for the harder job before prose: deciding which statements are allowed to become prose.

| Capability | Ordinary academic writing skill | ResearchForge Codex |
| --- | --- | --- |
| Discovery | Search suggestions or user-provided papers | Public scholarly connectors with stored provenance |
| Literature memory | Chat summary | Paper records, paper graph, citation graph, evidence graph |
| Verification | Model confidence | Source verification reports and citation consistency checks |
| Gap finding | Brainstormed novelty | Gaps derived from limitations, missing baselines, datasets, metrics, and reproducibility issues |
| Experiment design | Narrative plan | Protocols, baselines, expected outputs, configs, run templates |
| Results | User-pasted summary | Run ledger, metrics file requirements, figure references |
| Claims | Drafted directly into text | Audited against paper evidence or completed runs |
| Review | Manuscript-only critique | Artifact-aware review across sources, claims, protocols, runs, metrics, and figures |
| Gatekeeping | Optional | Unsupported claims are blocked from manuscript export |

The core difference is simple: ResearchForge treats research as an auditable state machine, not a one-shot writing prompt.

## 3. Core pipeline

```mermaid
flowchart LR
    A["Idea"] --> B["Search"]
    B --> C["Screen"]
    C --> D["Read"]
    D --> E["Extract"]
    E --> F["Verify"]
    F --> G["Compare"]
    G --> H["Gap"]
    H --> I["Hypothesis"]
    I --> J["Experiment"]
    J --> K["Run"]
    K --> L["Analyze"]
    L --> M["Claim"]
    M --> N{"Manuscript Gate"}
    N -->|supported| O["Paper"]
    N -->|weak| P["Limitations / Future Work"]
    N -->|unsupported| Q["Blocked"]
    O --> R["Review"]
    R --> S["Revise"]
    S --> T["Reproducibility Audit"]
```

Every stage writes explicit artifacts. The pipeline is designed so that a future agent, reviewer, or collaborator can inspect why a claim exists, where its evidence came from, and whether the experiment behind it can be reproduced.

## 4. Deep research modes

ResearchForge supports several research modes for different levels of depth.

| Mode | Purpose | Typical outputs |
| --- | --- | --- |
| `quick-scan` | Fast search across scholarly sources | `results/search_*.json`, `literature/candidates.csv` |
| `socratic` | Ask targeted questions before search | refined scope, query plan, research questions |
| `systematic-review` | Criteria-driven search and screening | screening table, PRISMA-style flow |
| `snowball-review` | Follow references and citations from seed papers | citation graph, snowball trace |
| `gap-hunt` | Mine limitations and unresolved problems | gap map and ranked gaps |
| `baseline-hunt` | Find common baselines, datasets, metrics | baseline table, dataset/metric table |
| `method-map` | Cluster papers by method family | method graph |
| `paper-comparison` | Compare WHY / HOW / WHAT / LIMITATION / RELEVANCE | comparison matrix |
| `novelty-radar` | Stress-test whether an idea is incremental, risky, or novel | novelty notes and risks |
| `source-audit` | Verify source metadata and claim support | source verification report |

Deep research modes are artifact-first: they should write structured files, not only produce a conversational answer.

## 5. Scholarly search connectors

V2 adds network-capable connectors while preserving explicit source policy.

| Connector | What it uses | What it records |
| --- | --- | --- |
| `arxiv` | official arXiv API | arXiv ID, title, authors, year, abstract, categories, PDF URL |
| `semantic_scholar` | Semantic Scholar Academic Graph API | paper ID, abstract, TLDR, citations, references, influence signals, OA PDF |
| `openalex` | OpenAlex Works API | OpenAlex ID, DOI, venue, concepts, referenced works, OA status |
| `crossref` | Crossref REST API | DOI, title, authors, year, publisher, container title, URL |
| `doi` | DOI format checks plus Crossref metadata | DOI validity and metadata resolution |
| `github` | optional public repository search | possible code artifacts, rate-limit notes |
| `pdf_fetcher` | arXiv or explicit open-access PDF URLs | downloaded OA PDFs and source metadata |

Safety rules are part of the design:

- Use official or public scholarly APIs where possible.
- Do not bypass paywalls.
- Do not scrape private or restricted content.
- Do not use hidden credentials.
- Missing API keys degrade gracefully.
- Network failure falls back to manual mode.
- Every retrieved record stores provenance.

## 6. Paper graph

Search results are normalized into paper records and then merged into graph artifacts:

```text
literature/papers/P001.yaml
literature/paper_graph.json
literature/citation_graph.json
literature/screening_table.csv
```

A paper record can carry identifiers, authors, abstract, venue, references, citations, methods, datasets, baselines, metrics, limitations, code links, source provenance, and verification status.

```text
P001
├── source_ids
│   ├── arxiv_id
│   ├── semantic_scholar_id
│   ├── openalex_id
│   └── doi
├── extracted_research_content
│   ├── methods
│   ├── datasets
│   ├── baselines
│   ├── metrics
│   ├── main_claims
│   └── limitations
└── verification_status
    ├── metadata_verified
    ├── doi_verified
    ├── title_author_year_consistent
    └── open_access_checked
```

Deduplication uses DOI, arXiv ID, Semantic Scholar ID, OpenAlex ID, and normalized title/year fallback.

## 7. Source verification

Source verification checks whether a paper record is trustworthy enough to support downstream claims.

Reports are written to:

```text
literature/source_verification_report.json
literature/source_verification_report.md
```

Verification checks include:

| Check | Why it matters |
| --- | --- |
| provenance exists | A source without retrieval history is hard to audit |
| title/year consistency | Prevents merged records from silently drifting |
| DOI validity | Reduces citation mismatch and typo risk |
| open-access status | Keeps PDF fetching inside allowed source policy |
| citation metadata | Marks unknown fields as `TODO` or `unknown`, never guessed |

Missing metadata is a visible issue. ResearchForge should not silently fill it in.

## 8. Gap and baseline discovery

Gap discovery is grounded in literature artifacts, not vibes.

ResearchForge can use:

- paper limitations
- missing baselines
- missing datasets
- missing metrics
- contradictory claims
- weak reproducibility
- missing code availability
- missing ablations
- lack of recent comparison
- lack of hardware-aware evaluation

Supported gap types:

```text
methodological | empirical | benchmarking | theoretical
reproducibility | data | evaluation | deployment
```

Baseline and dataset discovery writes:

```text
literature/baseline_table.csv
literature/dataset_metric_table.csv
```

These artifacts feed hypothesis generation and experiment planning, so a hypothesis can be connected to a real comparison plan instead of a loose research aspiration.

## 9. Experiment automation

ResearchForge can plan and prepare experiments without pretending they have already run.

Experiment automation can create:

- experiment folder
- `protocol.yaml`
- config template
- run script template
- evaluation script template
- plotting script template
- baseline implementation checklist
- expected metrics list
- ablation table

Experiment planning requires baselines and metrics. If the minimum comparison set is missing, ResearchForge should fail with a useful message rather than creating a hollow experiment.

## 10. Run ledger

The run ledger records what actually happened.

```text
runs/run_registry.yaml
runs/<experiment_id>/<run_id>/run.yaml
runs/<experiment_id>/<run_id>/environment.json
```

Run records capture:

| Field | Purpose |
| --- | --- |
| `run_id`, `experiment_id` | trace a run back to an experiment |
| `status` | `pending`, `running`, `completed`, `failed`, or `invalid` |
| `command` | exact execution command |
| `config_file` | configuration used for the run |
| `environment` | machine and dependency snapshot where available |
| `git_commit` | repository state when available |
| `metrics_file` | required for completed runs |
| `logs`, `figures`, `outputs` | evidence produced by the run |
| `notes` | explicit context or failure reason |

Pending runs may omit metrics. Completed runs may not. ResearchForge must never invent missing metrics to make a run look successful.

## 11. Claim audit

Claim audit is the manuscript gate.

Literature claims must trace:

```text
claim_id -> paper_id -> evidence_id
```

Experimental claims must trace:

```text
claim_id -> experiment_id -> run_id -> metrics_file
```

| Support status | Required support | Manuscript access |
| --- | --- | --- |
| `literature_supported` | valid `paper_id` and `evidence_id` | allowed |
| `experiment_supported` | completed run with metrics | allowed |
| `weakly_supported` | partial support or limited evidence | limitations / future work only |
| `unsupported` | missing or invalid support | blocked |

Unsupported claims cannot enter manuscript export. Weak claims are not hidden, but they are constrained to honest sections where uncertainty belongs.

## 12. Artifact-aware peer review

Artifact-aware review checks the paper against the project, not just against itself.

It can inspect:

```text
manuscript draft
claim table
evidence graph
paper graph
source verification report
experiment protocols
run registry
metrics files
figures
reproducibility audit
```

Reviewer modes include:

| Mode | What it looks for |
| --- | --- |
| manuscript-only review | clarity, structure, missing explanations |
| artifact-aware review | mismatch between draft and project artifacts |
| claim-support review | unsupported or weakly supported claims |
| experiment-validity review | missing baselines, metrics, ablations, or plan/run mismatch |
| figure-integrity review | result/figure mismatch and missing figure provenance |
| rebuttal-audit | whether revision responses actually address evidence gaps |

Major issues should link to a `claim_id`, `experiment_id`, `figure_id`, or manuscript section whenever possible.

## 13. Reproducibility audit

The reproducibility audit checks whether another researcher or agent could understand and rerun the project.

It checks:

- `project.yaml` exists
- `state.json` exists
- experiment protocols exist
- run commands exist
- configs exist when referenced
- metrics exist for completed runs
- logs exist for completed runs
- referenced figures exist
- environment snapshots exist where available
- random seeds are recorded where declared

Pending runs do not fail the whole project. Completed runs with missing metrics, logs, configs, or protocols do fail audit.

## 14. Example: MLLM visual grounding

The example project lives at:

```text
examples/mllm_visual_grounding/
```

It demonstrates a full V2 workflow for:

> Evidence-Grounded MLLM Visual Grounding Evaluation

Included artifacts:

| Area | Example files |
| --- | --- |
| search | `literature/search_queries.yaml`, `literature/search_results_example.json` |
| screening | `literature/screening_table.csv` |
| graph | `literature/paper_graph.json`, `literature/citation_graph.json` |
| verification | `literature/source_verification_report.md` |
| baselines | `literature/baseline_table.csv`, `literature/dataset_metric_table.csv` |
| gaps | `gaps/gap_map.md`, `gaps/gaps.yaml` |
| hypothesis | `hypotheses/H001.yaml` |
| experiment | `experiments/E001/protocol.yaml`, implementation templates |
| runs | pending and invalid run records |
| claims | supported, weak, pending, and blocked claims |
| review | `reviews/artifact_aware_review.md` |

The example intentionally avoids fake completed results. Pending and invalid runs are shown as such, so the claim gate has something real to block.

## 15. Commands

ResearchForge can be called as a Python module or through the installed console script.

```bash
python -m researchforge <command>
researchforge <command>
```

Discovery commands:

```bash
python -m researchforge search "MLLM visual grounding hallucination evaluation" --sources arxiv,semantic_scholar,openalex --limit 20
python -m researchforge search-arxiv "multimodal large language model visual grounding" --limit 20
python -m researchforge search-semantic "MLLM hallucination benchmark visual question answering" --limit 20
python -m researchforge search-openalex "multimodal LLM grounding evaluation" --limit 20
python -m researchforge search-crossref "vision language model hallucination evaluation" --limit 20
python -m researchforge add-search-results results/search_*.json
python -m researchforge snowball --paper-id P001 --depth 1
python -m researchforge find-baselines --topic "MLLM visual grounding"
python -m researchforge find-datasets --topic "MLLM visual grounding"
python -m researchforge find-code --paper-id P001
python -m researchforge verify-sources
python -m researchforge verify-citations
python -m researchforge verify-claim-support
```

Research state commands:

```bash
python -m researchforge init --title "My Study" --domain "AI"
python -m researchforge status
python -m researchforge validate
python -m researchforge add-paper --title "Known Paper"
python -m researchforge question --text "What should this study test?"
python -m researchforge litgraph
python -m researchforge gap
python -m researchforge hypothesis --text "A testable hypothesis"
python -m researchforge claims
python -m researchforge audit-claims
python -m researchforge paper
python -m researchforge review
python -m researchforge artifact-review
python -m researchforge revise
python -m researchforge reproduce
python -m researchforge security
```

Experiment commands:

```bash
python -m researchforge protocol --hypothesis-id H001 --title "Experiment" --objective "Compare MLLM grounding methods" --baselines "direct prompting,chain-of-thought prompting" --metrics "grounding_accuracy,hallucination_rate" --expected-outputs "runs/E001/RUN001/metrics.csv"
python -m researchforge plan-experiment --hypothesis-id H001 --baselines "direct prompting,chain-of-thought prompting" --metrics "grounding_accuracy,hallucination_rate"
python -m researchforge implement-experiment --experiment-id E001
python -m researchforge run-experiment --experiment-id E001 --command "python experiments/E001/run_template.py"
python -m researchforge register-experiment --protocol-path experiments/E001/protocol.yaml
python -m researchforge register-run --experiment-id E001 --command "python run.py" --status pending
python -m researchforge monitor-run --run-id RUN001
python -m researchforge debug-run --run-id RUN001
python -m researchforge compare-runs --experiment-id E001
python -m researchforge ablation --experiment-id E001
python -m researchforge analyze
```

Codex skill invocation:

```text
Use $researchforge to search papers about MLLM visual grounding, build a paper graph, find baselines, and plan the experiment.
```

## 16. Installation

Clone or open the repository, then install it in editable mode:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e .[test]
```

Optional API keys:

```bash
export SEMANTIC_SCHOLAR_API_KEY="..."
export GITHUB_TOKEN="..."
```

Keys are optional. Without them, ResearchForge uses public unauthenticated modes where available, records rate-limit notes, or falls back to manual mode.

## 17. Roadmap

| Version | Focus | Planned work |
| --- | --- | --- |
| MVP | Local artifact spine | skill shell, initializer, schemas, run registry, claim audit, example project |
| v0.2 | Discovery structure | literature graph builder, gap map, hypothesis cards |
| v0.3 | Experiment depth | protocol generator, result analysis, figure audit |
| v0.4 | Manuscript intelligence | manuscript compiler, reviewer council, revision matrix |
| v0.5 | Domain packs | AI/ML, multimodal AI, time-series forecasting, healthcare AI, robotics |
| V2+ | Research automation loop | stronger source verification, systematic review exports, novelty radar, artifact-aware rebuttal audit |

Long-term, ResearchForge should become a Codex-native research operating system where discovery, experimentation, writing, review, and reproducibility are connected by auditable artifacts rather than fragile conversation memory.
