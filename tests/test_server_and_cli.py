import json
import subprocess
import sys
import threading
import urllib.request

from ai_eng_hub.cli import main
from ai_eng_hub.server import serve


def test_http_server_endpoints() -> None:
    httpd = serve("127.0.0.1", 0)
    port = httpd.server_address[1]
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{port}/health") as r:
            assert json.loads(r.read())["status"] == "ok"
        with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/projects?year=2026") as r:
            data = json.loads(r.read())
            assert len(data) == 7
        with urllib.request.urlopen(f"http://127.0.0.1:{port}/") as r:
            html = r.read().decode("utf-8")
            assert "AI Engineering Projects Hub" in html
    finally:
        httpd.shutdown()
        httpd.server_close()


def test_cli_and_quickstart(capsys) -> None:
    assert main(["list", "--category", "Evals"]) == 0
    evals = json.loads(capsys.readouterr().out)
    assert len(evals) == 3

    assert main(["summary", "--format", "markdown"]) == 0
    assert "AI Engineering Suite Summary" in capsys.readouterr().out

    proc = subprocess.run([sys.executable, "examples/quickstart.py"], text=True, capture_output=True)
    assert proc.returncode == 0
