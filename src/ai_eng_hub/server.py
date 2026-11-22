"""Zero-dependency HTTP server exposing portfolio, metrics, and dashboard UI."""

from __future__ import annotations

import json
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from .benchmark_suite import run_suite_simulation
from .catalog import filter_projects

_STATIC_INDEX = Path(__file__).resolve().parent / "static" / "index.html"


def create_app_handler() -> type[BaseHTTPRequestHandler]:
    class HubHandler(BaseHTTPRequestHandler):
        def _send_json(self, payload: object, status: int = HTTPStatus.OK) -> None:
            body = json.dumps(payload).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self) -> None:  # noqa: N802
            parsed = urlparse(self.path)
            if parsed.path == "/health":
                self._send_json({"status": "ok"})
                return
            if parsed.path == "/api/metrics":
                self._send_json(run_suite_simulation().to_dict())
                return
            if parsed.path == "/api/projects":
                qs = parse_qs(parsed.query)
                cat = qs.get("category", [None])[0]
                yr_raw = qs.get("year", [None])[0]
                yr = int(yr_raw) if yr_raw else None
                self._send_json([p.to_dict() for p in filter_projects(category=cat, year=yr)])
                return
            if parsed.path in ("/", "/index.html"):
                html = _STATIC_INDEX.read_bytes()
                self.send_response(HTTPStatus.OK)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(html)))
                self.end_headers()
                self.wfile.write(html)
                return
            self._send_json({"error": "not found"}, status=HTTPStatus.NOT_FOUND)

        def log_message(self, format: str, *args: object) -> None:
            return

    return HubHandler


def serve(host: str = "127.0.0.1", port: int = 8765) -> ThreadingHTTPServer:
    return ThreadingHTTPServer((host, port), create_app_handler())
