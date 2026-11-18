"""Markdown portfolio and benchmark summary generator."""

from __future__ import annotations

from .benchmark_suite import BenchmarkSnapshot
from .catalog import PROJECTS_CATALOG


def render_portfolio_markdown(snapshot: BenchmarkSnapshot) -> str:
    lines = [
        "# AI Engineering Suite Summary",
        "",
        f"- Total repositories: **{snapshot.projects_count}**",
        f"- Hybrid RAG MRR: **{snapshot.hybrid_rag_mrr:.3f}**",
        f"- Semantic Cache Hit Rate: **{snapshot.cache_hit_rate:.1%}**",
        f"- Injection Block Rate: **{snapshot.injection_block_rate:.1%}**",
        f"- CI Eval Gate Pass Rate: **{snapshot.eval_gate_pass_rate:.1%}**",
        "",
        "| # | Repository | Category | Year | Summary |",
        "| --- | --- | --- | ---: | --- |",
    ]
    for p in PROJECTS_CATALOG:
        lines.append(f"| {p.index} | `{p.name}` | {p.category} | {p.year} | {p.summary} |")
    return "\n".join(lines) + "\n"
