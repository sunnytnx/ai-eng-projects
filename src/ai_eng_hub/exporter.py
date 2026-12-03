"""Export the 22-project catalog and benchmark metrics to JSON."""

from __future__ import annotations

import json
from pathlib import Path

from .benchmark_suite import run_suite_simulation
from .catalog import PROJECTS_CATALOG


def export_hub_json(path: str | Path) -> None:
    payload = {
        "metrics": run_suite_simulation().to_dict(),
        "projects": [p.to_dict() for p in PROJECTS_CATALOG],
    }
    Path(path).write_text(json.dumps(payload, indent=2), encoding="utf-8")
