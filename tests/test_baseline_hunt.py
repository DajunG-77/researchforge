from researchforge.connectors.base import PaperRecord
from researchforge.operations.benchmark_hunt import find_baselines, find_datasets


def test_baseline_hunt_extracts_baselines_from_paper_records(project_root):
    papers = [PaperRecord(paper_id="P001", title="Paper", baselines=["direct prompting", "chain-of-thought"], datasets=["visual grounding benchmark"], metrics=["grounding accuracy"])]

    baselines = find_baselines(project_root, topic="MLLM", papers=papers)
    datasets = find_datasets(project_root, topic="MLLM", papers=papers)

    assert baselines[0]["baseline"] == "direct prompting"
    assert datasets[0]["dataset"] == "visual grounding benchmark"
    assert (project_root / "literature" / "baseline_table.csv").exists()
    assert (project_root / "literature" / "dataset_metric_table.csv").exists()
