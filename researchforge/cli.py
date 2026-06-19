"""Command-line interface for ResearchForge Codex."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from researchforge.connectors.arxiv_client import ArxivClient
from researchforge.connectors.crossref_client import CrossrefClient
from researchforge.connectors.openalex_client import OpenAlexClient
from researchforge.connectors.semantic_scholar_client import SemanticScholarClient
from researchforge.operations.ablation import ablation_table
from researchforge.core.status import format_status, get_status
from researchforge.core.validation import validate_project
from researchforge.operations.add_paper import add_paper
from researchforge.operations.artifact_review import artifact_aware_review
from researchforge.operations.benchmark_hunt import find_baselines, find_code, find_datasets
from researchforge.operations.claim_audit import audit_claims
from researchforge.operations.claim_compile import compile_claims
from researchforge.operations.experiment_implementation import implement_experiment
from researchforge.operations.experiment_planner import plan_experiment
from researchforge.operations.gap_map import generate_gap_map
from researchforge.operations.implementation_plan import create_implementation_plan
from researchforge.operations.init_project import init_project
from researchforge.operations.literature_graph import build_literature_graph
from researchforge.operations.manuscript import compile_manuscript
from researchforge.operations.paper_graph import add_search_results
from researchforge.operations.protocol import create_hypothesis, create_protocol, register_experiment
from researchforge.operations.question import compile_question
from researchforge.operations.reproducibility import reproducibility_audit
from researchforge.operations.result_analysis import collect_metrics
from researchforge.operations.review import review_manuscript
from researchforge.operations.revision import create_revision_matrix
from researchforge.operations.run_comparison import compare_runs
from researchforge.operations.run_debugger import debug_run
from researchforge.operations.run_execution import run_experiment
from researchforge.operations.run_monitor import monitor_run
from researchforge.operations.run_registry import register_run
from researchforge.operations.search import search_sources
from researchforge.operations.security import security_audit
from researchforge.operations.snowball import snowball
from researchforge.operations.source_verification import verify_citations, verify_claim_support, verify_sources


def _split_csv(value: str | None) -> list[str]:
    if not value:
        return []
    return [item.strip() for item in value.split(",") if item.strip()]


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="researchforge", description="ResearchForge Codex research automation pipeline")
    sub = parser.add_subparsers(dest="command", required=True)
    init = sub.add_parser("init")
    init.add_argument("--title", required=True)
    init.add_argument("--domain", required=True)
    init.add_argument("--short-name")
    init.add_argument("--path", default=".")
    init.add_argument("--overwrite", action="store_true")
    for name in ["status", "validate", "litgraph", "gap", "analyze", "claims", "audit-claims", "paper", "review", "revise", "reproduce", "security", "verify-sources", "verify-citations", "verify-claim-support", "artifact-review"]:
        p = sub.add_parser(name)
        p.add_argument("--path", default=".")
    search = sub.add_parser("search")
    search.add_argument("query")
    search.add_argument("--path", default=".")
    search.add_argument("--sources", default="arxiv,semantic_scholar,openalex")
    search.add_argument("--limit", type=int, default=20)
    search.add_argument("--year-from", type=int)
    search.add_argument("--year-to", type=int)
    for name in ["search-arxiv", "search-semantic", "search-openalex", "search-crossref"]:
        p = sub.add_parser(name)
        p.add_argument("query")
        p.add_argument("--path", default=".")
        p.add_argument("--limit", type=int, default=20)
        p.add_argument("--year-from", type=int)
        p.add_argument("--year-to", type=int)
    add_results = sub.add_parser("add-search-results")
    add_results.add_argument("results_path")
    add_results.add_argument("--path", default=".")
    snow = sub.add_parser("snowball")
    snow.add_argument("--path", default=".")
    snow.add_argument("--paper-id", required=True)
    snow.add_argument("--depth", type=int, default=1)
    for name in ["find-baselines", "find-datasets"]:
        p = sub.add_parser(name)
        p.add_argument("--path", default=".")
        p.add_argument("--topic", required=True)
    find_code_parser = sub.add_parser("find-code")
    find_code_parser.add_argument("--path", default=".")
    find_code_parser.add_argument("--paper-id", required=True)
    add = sub.add_parser("add-paper")
    add.add_argument("--path", default=".")
    add.add_argument("--title", required=True)
    add.add_argument("--authors", default="unknown")
    add.add_argument("--year", default="unknown")
    add.add_argument("--venue", default="unknown")
    add.add_argument("--url", default="")
    add.add_argument("--doi", default="")
    add.add_argument("--citation-key", default="")
    add.add_argument("--summary", default="")
    add.add_argument("--methods", default="")
    add.add_argument("--limitations", default="")
    add.add_argument("--relevance-to-project", default="")
    hyp = sub.add_parser("hypothesis")
    hyp.add_argument("--path", default=".")
    hyp.add_argument("--text", required=True)
    hyp.add_argument("--linked-gaps", default="")
    question = sub.add_parser("question")
    question.add_argument("--path", default=".")
    question.add_argument("--text", required=True)
    question.add_argument("--scope", default="draft")
    question.add_argument("--success-criteria", default="")
    implement = sub.add_parser("implement")
    implement.add_argument("--path", default=".")
    implement.add_argument("--experiment-id", required=True)
    plan_exp = sub.add_parser("plan-experiment")
    plan_exp.add_argument("--path", default=".")
    plan_exp.add_argument("--hypothesis-id", required=True)
    plan_exp.add_argument("--baselines", required=True)
    plan_exp.add_argument("--metrics", required=True)
    plan_exp.add_argument("--datasets", default="")
    impl_exp = sub.add_parser("implement-experiment")
    impl_exp.add_argument("--path", default=".")
    impl_exp.add_argument("--experiment-id", required=True)
    run_exp = sub.add_parser("run-experiment")
    run_exp.add_argument("--path", default=".")
    run_exp.add_argument("--experiment-id", required=True)
    run_exp.add_argument("--command", required=True, dest="run_command")
    run_exp.add_argument("--config-file", default="")
    monitor = sub.add_parser("monitor-run")
    monitor.add_argument("--path", default=".")
    monitor.add_argument("--run-id", required=True)
    dbg = sub.add_parser("debug-run")
    dbg.add_argument("--path", default=".")
    dbg.add_argument("--run-id", required=True)
    compare = sub.add_parser("compare-runs")
    compare.add_argument("--path", default=".")
    compare.add_argument("--experiment-id", required=True)
    ablation = sub.add_parser("ablation")
    ablation.add_argument("--path", default=".")
    ablation.add_argument("--experiment-id", required=True)
    prot = sub.add_parser("protocol")
    prot.add_argument("--path", default=".")
    prot.add_argument("--hypothesis-id", required=True)
    prot.add_argument("--title", required=True)
    prot.add_argument("--objective", required=True)
    prot.add_argument("--baselines", required=True)
    prot.add_argument("--datasets", default="")
    prot.add_argument("--metrics", required=True)
    prot.add_argument("--expected-outputs", required=True)
    reg_exp = sub.add_parser("register-experiment")
    reg_exp.add_argument("--path", default=".")
    reg_exp.add_argument("--protocol-path", required=True)
    run = sub.add_parser("register-run")
    run.add_argument("--path", default=".")
    run.add_argument("--experiment-id", required=True)
    run.add_argument("--command", required=True, dest="run_command")
    run.add_argument("--config-file", default="")
    run.add_argument("--status", default="pending", choices=["pending", "running", "completed", "failed", "invalid"])
    run.add_argument("--metrics-file", default="")
    run.add_argument("--outputs", default="")
    run.add_argument("--logs", default="")
    run.add_argument("--figures", default="")
    run.add_argument("--notes", default="")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        if args.command == "init":
            result = init_project(args.title, args.domain, args.path, args.short_name, args.overwrite)
            print(f"Initialized ResearchForge project at {result['root']}")
            return 0
        if args.command == "status":
            print(format_status(get_status(args.path)))
            return 0
        if args.command == "validate":
            result = validate_project(args.path)
            if result["valid"]:
                print("Validation passed")
                return 0
            print("Validation failed")
            for error in result["errors"]:
                print(f"- {error}")
            return 1
        if args.command == "add-paper":
            paper = add_paper(args.path, title=args.title, authors=args.authors, year=args.year, venue=args.venue, url=args.url, doi=args.doi, citation_key=args.citation_key, summary=args.summary, methods=args.methods, limitations=args.limitations, relevance_to_project=args.relevance_to_project)
            print(f"Added paper {paper['paper_id']}")
            return 0
        if args.command == "search":
            result = search_sources(args.path, args.query, _split_csv(args.sources), args.limit, args.year_from, args.year_to)
            print(f"Wrote search results: {result['path']} ({len(result['results'])} results, {len(result['errors'])} errors)")
            return 0
        if args.command in {"search-arxiv", "search-semantic", "search-openalex", "search-crossref"}:
            source = {
                "search-arxiv": "arxiv",
                "search-semantic": "semantic_scholar",
                "search-openalex": "openalex",
                "search-crossref": "crossref",
            }[args.command]
            result = search_sources(args.path, args.query, [source], args.limit, args.year_from, args.year_to)
            print(f"Wrote search results: {result['path']} ({len(result['results'])} results)")
            return 0
        if args.command == "add-search-results":
            graph = add_search_results(args.path, args.results_path)
            print(f"Imported {len(graph['papers'])} papers into paper graph")
            return 0
        if args.command == "snowball":
            trace = snowball(args.path, args.paper_id, args.depth)
            print(f"Built snowball trace with {len(trace['edges'])} edges")
            return 0
        if args.command == "find-baselines":
            rows = find_baselines(args.path, args.topic)
            print(f"Found {len(rows)} baselines")
            return 0
        if args.command == "find-datasets":
            rows = find_datasets(args.path, args.topic)
            print(f"Found {len(rows)} dataset records")
            return 0
        if args.command == "find-code":
            result = find_code(args.path, args.paper_id)
            print(f"Found {len(result['results'])} code artifacts; {result['note']}")
            return 0
        if args.command == "litgraph":
            graph = build_literature_graph(args.path)
            print(f"Built evidence graph with {len(graph['evidence_items'])} evidence items and {len(graph['orphan_evidence_items'])} orphans")
            return 1 if graph["orphan_evidence_items"] else 0
        if args.command == "gap":
            result = generate_gap_map(args.path)
            print(f"Generated {len(result['gaps'])} gaps")
            return 0
        if args.command == "hypothesis":
            hyp = create_hypothesis(args.path, args.text, _split_csv(args.linked_gaps))
            print(f"Created hypothesis {hyp['hypothesis_id']}")
            return 0
        if args.command == "question":
            question = compile_question(args.path, text=args.text, scope=args.scope, success_criteria=_split_csv(args.success_criteria))
            print(f"Created research question {question['question_id']}")
            return 0
        if args.command == "implement":
            result = create_implementation_plan(args.path, experiment_id=args.experiment_id)
            print(f"Wrote implementation plan: {result['implementation_plan']}")
            return 0
        if args.command == "plan-experiment":
            protocol = plan_experiment(args.path, hypothesis_id=args.hypothesis_id, baselines=_split_csv(args.baselines), metrics=_split_csv(args.metrics), datasets=_split_csv(args.datasets))
            print(f"Planned experiment {protocol['experiment_id']}")
            return 0
        if args.command == "implement-experiment":
            result = implement_experiment(args.path, args.experiment_id)
            print(f"Prepared experiment folder: {result['folder']}")
            return 0
        if args.command == "run-experiment":
            run = run_experiment(args.path, args.experiment_id, args.run_command, args.config_file)
            print(f"Registered experiment run {run['run_id']} as {run['status']}")
            return 0
        if args.command == "monitor-run":
            result = monitor_run(args.path, args.run_id)
            print(f"Run {args.run_id} status: {result['run'].get('status')}; missing: {len(result['missing'])}")
            return 0
        if args.command == "debug-run":
            result = debug_run(args.path, args.run_id)
            print(f"Run {args.run_id} suspected causes: {', '.join(result['suspected_causes']) or 'none'}")
            return 0
        if args.command == "compare-runs":
            result = compare_runs(args.path, args.experiment_id)
            print(f"Compared {len(result['runs'])} runs; completed {len(result['completed_runs'])}")
            return 0
        if args.command == "ablation":
            result = ablation_table(args.path, args.experiment_id)
            print(f"Wrote ablation table: {result['path']}")
            return 0
        if args.command == "protocol":
            protocol = create_protocol(args.path, args.hypothesis_id, args.title, args.objective, _split_csv(args.baselines), _split_csv(args.datasets), _split_csv(args.metrics), _split_csv(args.expected_outputs))
            print(f"Created protocol {protocol['experiment_id']}")
            return 0
        if args.command == "register-experiment":
            protocol = register_experiment(args.path, args.protocol_path)
            print(f"Registered experiment {protocol['experiment_id']}")
            return 0
        if args.command == "register-run":
            run = register_run(args.path, experiment_id=args.experiment_id, command=args.run_command, config_file=args.config_file, status=args.status, metrics_file=args.metrics_file, outputs=_split_csv(args.outputs), logs=_split_csv(args.logs), figures=_split_csv(args.figures), notes=args.notes)
            print(f"Registered run {run['run_id']} with status {run['status']}")
            return 1 if args.status == "completed" and run["status"] != "completed" else 0
        if args.command == "analyze":
            result = collect_metrics(args.path)
            print(f"Collected {len(result['metrics'])} metric summaries; missing {len(result['missing_metrics'])}")
            return 0
        if args.command == "claims":
            result = compile_claims(args.path)
            print(f"Compiled and audited {result['total_claims']} claims")
            return 0
        if args.command == "audit-claims":
            result = audit_claims(args.path)
            print(f"Audited {result['total_claims']} claims; blocked {result['unsupported_claims']}")
            return 0
        if args.command == "paper":
            result = compile_manuscript(args.path)
            print(f"Wrote manuscript draft: {result['draft']}")
            return 0
        if args.command == "review":
            result = review_manuscript(args.path)
            print(f"Generated {len(result['reviews'])} reviewer reports")
            return 0
        if args.command == "artifact-review":
            result = artifact_aware_review(args.path)
            print(f"Artifact-aware review issues: {len(result['issues'])}")
            return 0
        if args.command == "revise":
            result = create_revision_matrix(args.path)
            print(f"Generated {len(result['revision_items'])} revision items")
            return 0
        if args.command == "reproduce":
            result = reproducibility_audit(args.path)
            print(f"Reproducibility status: {result['reproducibility_status']}")
            return 0 if result["reproducibility_status"] == "pass" else 1
        if args.command == "security":
            result = security_audit(Path(args.path).resolve())
            print(f"Security findings: {len(result['findings'])}")
            return 0 if result["passed"] else 1
        if args.command == "verify-sources":
            result = verify_sources(args.path)
            print(f"Source verification status: {result['status']}")
            return 0 if result["status"] == "verified" else 1
        if args.command == "verify-citations":
            result = verify_citations(args.path)
            print(f"Citation verification status: {result['status']}")
            return 0 if result["status"] == "verified" else 1
        if args.command == "verify-claim-support":
            result = verify_claim_support(args.path)
            print(f"Claim support audit blocked {result['unsupported_claims']} claims")
            return 0 if result["unsupported_claims"] == 0 else 1
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    parser.error(f"unknown command {args.command}")
    return 2
