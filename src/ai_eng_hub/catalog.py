"""Structured catalog of all 22 AI Engineering repositories (2024-2026)."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ProjectEntry:
    index: int
    name: str
    category: str
    year: int
    summary: str

    def to_dict(self) -> dict[str, object]:
        return {
            "index": self.index,
            "name": self.name,
            "category": self.category,
            "year": self.year,
            "summary": self.summary,
        }


PROJECTS_CATALOG: tuple[ProjectEntry, ...] = (
    ProjectEntry(
        1, "token-budget-kit", "Foundations", 2024,
        "Token estimator, context allocator, and LLM cost projector",
    ),
    ProjectEntry(
        2, "prompt-forge-py", "Foundations", 2024,
        "Versioned prompt registry, strict templates, and few-shot selector",
    ),
    ProjectEntry(
        3, "hybrid-rag-engine", "RAG", 2024,
        "BM25 + dense vector hybrid search with RRF and MMR",
    ),
    ProjectEntry(
        4, "semantic-chunker", "RAG", 2024,
        "Recursive, Markdown-AST, and semantic boundary chunking",
    ),
    ProjectEntry(
        5, "llm-retry-guard", "Reliability", 2024,
        "Jittered backoff, token bucket limits, and circuit breaker",
    ),
    ProjectEntry(
        6, "rag-eval-bench", "Evals", 2024,
        "Recall@k, MRR, NDCG, grounding, and regression reporting",
    ),
    ProjectEntry(
        7, "structured-json-repair", "Reliability", 2024,
        "Malformed LLM JSON repair and schema validation retry loop",
    ),
    ProjectEntry(
        8, "react-agent-core", "Agents", 2025,
        "ReAct loop with type-hint JSON Schema tools and loop guard",
    ),
    ProjectEntry(
        9, "dag-workflow-agents", "Agents", 2025,
        "DAG multi-agent planner and parallel wave executor",
    ),
    ProjectEntry(
        10, "semantic-llm-router", "Routing & Caching", 2025,
        "Exemplar semantic router across fast/balanced/reasoning tiers",
    ),
    ProjectEntry(
        11, "semantic-prompt-cache", "Routing & Caching", 2025,
        "Two-tier exact hash + semantic cache with LRU/TTL",
    ),
    ProjectEntry(
        12, "pii-shield-redact", "Safety & Context", 2025,
        "Luhn-validated PII/secret scanner and reversible vault",
    ),
    ProjectEntry(
        13, "doc-table-extractor", "RAG", 2025,
        "Markdown and HTML table extractor with type coercion",
    ),
    ProjectEntry(
        14, "agent-memory-store", "Agents", 2025,
        "Session compaction, SQLite backend, and temporal entity graph",
    ),
    ProjectEntry(
        15, "sse-stream-inspector", "Observability", 2025,
        "Chunk-safe SSE parser, tool-call assembler, and TTFT profiler",
    ),
)


def filter_projects(category: str | None = None, year: int | None = None) -> list[ProjectEntry]:
    items = list(PROJECTS_CATALOG)
    if category is not None:
        items = [p for p in items if p.category.lower() == category.lower()]
    if year is not None:
        items = [p for p in items if p.year == year]
    return items


def get_project(name: str) -> ProjectEntry:
    for p in PROJECTS_CATALOG:
        if p.name == name:
            return p
    raise KeyError(f"Unknown project '{name}'")
