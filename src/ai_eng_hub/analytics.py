"""Portfolio distribution statistics across years and AI engineering categories."""

from __future__ import annotations

from collections import Counter

from .catalog import PROJECTS_CATALOG


def counts_by_category() -> dict[str, int]:
    return dict(Counter(p.category for p in PROJECTS_CATALOG))


def counts_by_year() -> dict[int, int]:
    return dict(sorted(Counter(p.year for p in PROJECTS_CATALOG).items()))
