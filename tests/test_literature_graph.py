import yaml

from researchforge.operations.add_paper import add_paper
from researchforge.operations.literature_graph import build_literature_graph


def test_literature_graph_reports_orphan_evidence(project_root):
    add_paper(project_root, title="Paper", authors="A", year=2024, venue="V")
    (project_root / "evidence" / "EV001.yaml").write_text(yaml.safe_dump({"evidence_id":"EV001","paper_id":"P001","evidence_type":"literature","text":"ok","strength":"strong","supports":[],"conflicts_with":[],"limitations":[],"notes":""}), encoding="utf-8")
    (project_root / "evidence" / "EV999.yaml").write_text(yaml.safe_dump({"evidence_id":"EV999","paper_id":"P999","evidence_type":"literature","text":"orphan","strength":"weak","supports":[],"conflicts_with":[],"limitations":[],"notes":""}), encoding="utf-8")
    graph = build_literature_graph(project_root)
    assert "EV999" in graph["orphan_evidence_items"]
    assert len(graph["links"]) == 1
