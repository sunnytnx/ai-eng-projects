import pytest

from ai_eng_hub.benchmark_suite import run_suite_simulation
from ai_eng_hub.catalog import PROJECTS_CATALOG, filter_projects, get_project
from ai_eng_hub.reporter import render_portfolio_markdown


def test_catalog_contains_all_22_projects() -> None:
    assert len(PROJECTS_CATALOG) == 22
    assert len(filter_projects(year=2024)) == 7
    assert len(filter_projects(year=2025)) == 8
    assert len(filter_projects(year=2026)) == 7
    assert get_project("hybrid-rag-engine").category == "RAG"
    with pytest.raises(KeyError):
        get_project("nonexistent")


def test_benchmark_snapshot_and_markdown_report() -> None:
    snap = run_suite_simulation()
    assert snap.projects_count == 22
    md = render_portfolio_markdown(snap)
    assert "| 22 | `ai-eng-projects` |" in md
