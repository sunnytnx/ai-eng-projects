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


def test_server_metrics_and_404() -> None:
    httpd = serve("127.0.0.1", 0)
    port = httpd.server_address[1]
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/metrics") as r:
            assert json.loads(r.read())["projects_count"] == 22
        with pytest.raises(urllib.error.HTTPError) as exc:
            urllib.request.urlopen(f"http://127.0.0.1:{port}/unknown")
        assert exc.value.code == 404
    finally:
        httpd.shutdown()
        httpd.server_close()
