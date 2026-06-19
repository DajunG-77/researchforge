# ResearchForge Codex

<div align="center">

<h3>给 Codex 使用的研究自动化系统</h3>

<p>
  <strong>Search -> Screen -> Read -> Extract -> Verify -> Compare -> Gap -> Hypothesis -> Experiment -> Run -> Analyze -> Claim -> Paper -> Review -> Revise</strong>
</p>

<p>
  <code>scholarly search</code>
  &nbsp;|&nbsp;
  <code>paper graph</code>
  &nbsp;|&nbsp;
  <code>source verification</code>
  &nbsp;|&nbsp;
  <code>experiment ledger</code>
  &nbsp;|&nbsp;
  <code>claim gate</code>
  &nbsp;|&nbsp;
  <code>artifact review</code>
</p>

<p>
  <a href="README.md">English</a>
  &nbsp;|&nbsp;
  <a href="README.zh-CN.md">简体中文</a>
</p>

</div>

> ResearchForge Codex 不是论文润色助手。
>
> 它会搜索学术来源、构建 paper graph、抽取证据、设计实验、追踪运行、审计声明、编译稿件、模拟审稿，并检查复现。
>
> 每个 source 都必须被验证。每个 claim 都必须可追踪。每个 experiment 都必须被登记。每个 result 都必须可复现。Unsupported claims 会被阻断。

---

## 目录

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

ResearchForge Codex 是一个 Codex 原生、文件系统优先的研究自动化系统。它把一个研究想法逐步变成可审计工件：搜索结果、paper records、evidence graph、gap map、hypotheses、experiment protocols、run registry、metrics summary、claim audit、manuscript、reviewer reports、revision matrix 和 reproducibility reports。

它是 local-first，但不是 offline-only。V2 增加了基于公开学术 API 的网络检索能力，同时把项目状态保存在本地：

```text
project.yaml    -> 项目元数据、阶段、artifact IDs
state.json      -> 阶段进度、待办、阻塞项、完整性状态
literature/     -> search、screening、paper graph、evidence、source verification
experiments/    -> protocols、configs、implementation templates
runs/           -> run registry 和运行证据
claims/         -> claim table 和 claim audit report
manuscript/     -> gated draft 和 claim traceability table
audits/         -> reproducibility / security reports
```

ResearchForge 不绕过付费墙，不抓取私有系统，不编造 citation、DOI、metrics，也不会在没有证据时把实验标记为完成。

## 2. Why not just an academic writing skill?

普通 academic writing skill 主要帮你把话写顺。ResearchForge 更关心前一个问题：哪些话有资格进入论文。

| 能力 | 普通写作 skill | ResearchForge Codex |
| --- | --- | --- |
| Discovery | 给搜索建议或依赖用户贴链接 | 公开 scholarly connectors，并保存 provenance |
| Literature memory | 对话里的总结 | paper records、paper graph、citation graph、evidence graph |
| Verification | 依赖模型判断 | source verification reports 和 citation consistency checks |
| Gap finding | 灵感式 novelty brainstorming | 从 limitations、missing baselines、datasets、metrics、reproducibility issues 推导 |
| Experiment design | 文字计划 | protocol、baseline、expected outputs、config、run templates |
| Results | 用户口述或粘贴 | run ledger、metrics file、figure references |
| Claims | 直接写进正文 | 对 paper evidence 或 completed runs 做 audit |
| Review | 只审 manuscript | 同时审 sources、claims、protocols、runs、metrics、figures |
| Gatekeeping | 可有可无 | unsupported claims 不能导出到 manuscript |

核心差别很简单：ResearchForge 把研究当成可审计的状态机，而不是一次性提示词写作。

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

每个阶段都写入明确工件。后来的 agent、合作者或 reviewer 应该能看清楚：一个 claim 为什么存在，它来自哪个 source，实验有没有真实运行，结果是否能复现。

## 4. Deep research modes

ResearchForge 支持从快速扫描到系统综述的多种研究模式。

| Mode | 用途 | 典型输出 |
| --- | --- | --- |
| `quick-scan` | 多来源快速检索 | `results/search_*.json`、`literature/candidates.csv` |
| `socratic` | 先问问题，收窄主题和范围 | refined scope、query plan、research questions |
| `systematic-review` | 标准化 inclusion / exclusion / screening | screening table、PRISMA-style flow |
| `snowball-review` | 从 seed papers 追踪 references / citations | citation graph、snowball trace |
| `gap-hunt` | 挖掘 limitations 和 unresolved problems | gap map、ranked gaps |
| `baseline-hunt` | 找 baseline、dataset、metric | baseline table、dataset/metric table |
| `method-map` | 按方法族聚类论文 | method graph |
| `paper-comparison` | 比较 WHY / HOW / WHAT / LIMITATION / RELEVANCE | comparison matrix |
| `novelty-radar` | 判断想法是 incremental、risky 还是 potentially novel | novelty notes、risk notes |
| `source-audit` | 核查 source metadata 和 claim support | source verification report |

Deep research mode 的输出应该优先是结构化工件，而不是只给一段聊天式总结。

## 5. Scholarly search connectors

V2 加入网络检索 connector，但保留明确的 source policy。

| Connector | 使用来源 | 记录内容 |
| --- | --- | --- |
| `arxiv` | official arXiv API | arXiv ID、title、authors、year、abstract、categories、PDF URL |
| `semantic_scholar` | Semantic Scholar Academic Graph API | paper ID、abstract、TLDR、citations、references、influence signals、OA PDF |
| `openalex` | OpenAlex Works API | OpenAlex ID、DOI、venue、concepts、referenced works、OA status |
| `crossref` | Crossref REST API | DOI、title、authors、year、publisher、container title、URL |
| `doi` | DOI 格式检查和 Crossref metadata | DOI validity、metadata resolution |
| `github` | 可选 public repository search | possible code artifacts、rate-limit notes |
| `pdf_fetcher` | arXiv 或明确 open-access PDF URL | OA PDF 和 source metadata |

安全边界：

- 尽量使用官方或公开学术 API。
- 不绕过 paywall。
- 不抓取 private 或 restricted content。
- 不隐藏使用 credentials。
- 缺少 API key 时优雅降级。
- 网络不可用时回到 manual mode。
- 每条 retrieved record 都保存 provenance。

## 6. Paper graph

搜索结果会被标准化成 paper records，再合并成图结构工件：

```text
literature/papers/P001.yaml
literature/paper_graph.json
literature/citation_graph.json
literature/screening_table.csv
```

一个 paper record 可以包含 identifiers、authors、abstract、venue、references、citations、methods、datasets、baselines、metrics、limitations、code links、source provenance 和 verification status。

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

Deduplication 优先使用 DOI、arXiv ID、Semantic Scholar ID、OpenAlex ID，然后才用 normalized title/year fallback。

## 7. Source verification

Source verification 判断一个 paper record 是否足够可信，能否支撑后续 claim。

报告写入：

```text
literature/source_verification_report.json
literature/source_verification_report.md
```

| Check | 为什么重要 |
| --- | --- |
| provenance exists | 没有 retrieval history 的 source 很难审计 |
| title/year consistency | 防止合并记录时 silently drift |
| DOI validity | 降低 citation mismatch 和 typo 风险 |
| open-access status | 保证 PDF fetching 不越过 source policy |
| citation metadata | 未知字段标记为 `TODO` 或 `unknown`，不能猜 |

缺失 metadata 是明确问题，不会被悄悄补完。

## 8. Gap and baseline discovery

Gap discovery 不靠感觉，而是从 literature artifacts 出发。

ResearchForge 可以使用：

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

支持的 gap types：

```text
methodological | empirical | benchmarking | theoretical
reproducibility | data | evaluation | deployment
```

Baseline 和 dataset discovery 会写入：

```text
literature/baseline_table.csv
literature/dataset_metric_table.csv
```

这些工件会继续喂给 hypothesis generation 和 experiment planning，让实验计划有真实比较对象，而不是只有一个漂亮想法。

## 9. Experiment automation

ResearchForge 能规划和准备实验，但不会假装实验已经完成。

Experiment automation 可以创建：

- experiment folder
- `protocol.yaml`
- config template
- run script template
- evaluation script template
- plotting script template
- baseline implementation checklist
- expected metrics list
- ablation table

Experiment planning 必须有 baselines 和 metrics。如果最小比较集缺失，应该失败并给出有用提示，而不是生成空洞实验。

## 10. Run ledger

Run ledger 记录实际发生了什么。

```text
runs/run_registry.yaml
runs/<experiment_id>/<run_id>/run.yaml
runs/<experiment_id>/<run_id>/environment.json
```

| 字段 | 作用 |
| --- | --- |
| `run_id`, `experiment_id` | 把 run 追踪回 experiment |
| `status` | `pending`、`running`、`completed`、`failed` 或 `invalid` |
| `command` | 实际执行命令 |
| `config_file` | 运行配置 |
| `environment` | 环境快照 |
| `git_commit` | 可用时记录仓库状态 |
| `metrics_file` | completed run 必须有 |
| `logs`, `figures`, `outputs` | 运行产物 |
| `notes` | 上下文或失败原因 |

Pending run 可以没有 metrics。Completed run 不可以。ResearchForge 绝不能编造 metrics 来让实验看起来成功。

## 11. Claim audit

Claim audit 是 manuscript gate。

文献 claim 必须能追踪：

```text
claim_id -> paper_id -> evidence_id
```

实验 claim 必须能追踪：

```text
claim_id -> experiment_id -> run_id -> metrics_file
```

| Support status | 需要什么支持 | 稿件权限 |
| --- | --- | --- |
| `literature_supported` | 有效 `paper_id` 和 `evidence_id` | allowed |
| `experiment_supported` | completed run with metrics | allowed |
| `weakly_supported` | 部分支持或证据较弱 | 只能进入 limitations / future work |
| `unsupported` | 支持缺失或链路无效 | blocked |

Unsupported claims 不能导出到 manuscript。Weak claims 不会被隐藏，但只能放在诚实表达不确定性的部分。

## 12. Artifact-aware peer review

Artifact-aware review 不只审稿件，还审稿件背后的研究工件。

它可以检查：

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

| Reviewer mode | 重点检查 |
| --- | --- |
| manuscript-only review | 清晰度、结构、缺失解释 |
| artifact-aware review | draft 和 project artifacts 是否不一致 |
| claim-support review | unsupported 或 weakly supported claims |
| experiment-validity review | missing baselines、metrics、ablations、plan/run mismatch |
| figure-integrity review | result/figure mismatch 和 figure provenance |
| rebuttal-audit | revision responses 是否真的补上证据缺口 |

重大问题应该尽量链接到 `claim_id`、`experiment_id`、`figure_id` 或 manuscript section。

## 13. Reproducibility audit

Reproducibility audit 检查另一个研究者或 agent 是否能理解并复现项目。

它检查：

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

Pending runs 不会让整个项目失败。Completed runs 如果缺 metrics、logs、configs 或 protocols，会失败。

## 14. Example: MLLM visual grounding

示例项目在：

```text
examples/mllm_visual_grounding/
```

主题是：

> Evidence-Grounded MLLM Visual Grounding Evaluation

它展示了一个 MLLM 视觉定位 / 幻觉评测场景：从公开学术来源搜索，到 paper graph、source verification、baseline selection、experiment protocol、pending runs、claim audit 和 artifact-aware review。

| Area | Example files |
| --- | --- |
| search | `literature/search_queries.yaml`、`literature/search_results_example.json` |
| screening | `literature/screening_table.csv` |
| graph | `literature/paper_graph.json`、`literature/citation_graph.json` |
| verification | `literature/source_verification_report.md` |
| baselines | `literature/baseline_table.csv`、`literature/dataset_metric_table.csv` |
| gaps | `gaps/gap_map.md`、`gaps/gaps.yaml` |
| hypothesis | `hypotheses/H001.yaml` |
| experiment | `experiments/E001/protocol.yaml` 和 implementation templates |
| runs | pending / invalid run records |
| claims | supported、weak、pending、blocked claims |
| review | `reviews/artifact_aware_review.md` |

示例不会伪造 completed results。Pending 和 invalid runs 会原样保留，用来展示 claim gate 如何阻断没有 metrics 的实验结论。

## 15. Commands

ResearchForge 可以作为 Python module 调用，也可以安装后作为 console script 调用：

```bash
python -m researchforge <command>
researchforge <command>
```

Discovery commands：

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

Research state commands：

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

Experiment commands：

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

Codex skill invocation：

```text
Use $researchforge to search papers about MLLM visual grounding, build a paper graph, find baselines, and plan the experiment.
```

## 16. Installation

在仓库根目录安装：

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e .[test]
```

可选 API keys：

```bash
export SEMANTIC_SCHOLAR_API_KEY="..."
export GITHUB_TOKEN="..."
```

API key 是可选的。没有 key 时，ResearchForge 会使用可用的公开匿名模式，记录 rate-limit notes，或者降级到 manual mode。

## 17. Roadmap

| Version | Focus | Planned work |
| --- | --- | --- |
| MVP | Local artifact spine | skill shell、initializer、schemas、run registry、claim audit、example project |
| v0.2 | Discovery structure | literature graph builder、gap map、hypothesis cards |
| v0.3 | Experiment depth | protocol generator、result analysis、figure audit |
| v0.4 | Manuscript intelligence | manuscript compiler、reviewer council、revision matrix |
| v0.5 | Domain packs | AI/ML、multimodal AI、time-series forecasting、healthcare AI、robotics |
| V2+ | Research automation loop | stronger source verification、systematic review exports、novelty radar、artifact-aware rebuttal audit |

长期方向：ResearchForge 应该成为 Codex 原生的研究操作系统，让 discovery、experimentation、writing、review 和 reproducibility 通过可审计工件连接起来，而不是靠脆弱的对话记忆维持。
