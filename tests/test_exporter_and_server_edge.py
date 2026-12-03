import json
import threading
import urllib.error
import urllib.request
from pathlib import Path

import pytest

from ai_eng_hub.exporter import export_hub_json
from ai_eng_hub.server import serve


def test_export_hub_json(tmp_path: Path) -> None:
    out = tmp_path / "hub.json"
    export_hub_json(out)
    data = json.loads(out.read_text(encoding="utf-8"))
    assert len(data["projects"]) == 22


