"""Public API for ai_eng_hub."""

from .analytics import counts_by_category, counts_by_year
from .benchmark_suite import BenchmarkSnapshot, run_suite_simulation
from .catalog import PROJECTS_CATALOG, ProjectEntry, filter_projects, get_project
from .exporter import export_hub_json
from .reporter import render_portfolio_markdown
from .server import create_app_handler

__all__ = [
    "BenchmarkSnapshot",
    "PROJECTS_CATALOG",
    "ProjectEntry",
    "counts_by_category",
    "counts_by_year",
    "create_app_handler",
    "export_hub_json",
    "filter_projects",
    "get_project",
    "render_portfolio_markdown",
    "run_suite_simulation",
]
