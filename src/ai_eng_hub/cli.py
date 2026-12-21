"""Unified CLI for inspecting the 22 AI Engineering projects and launching the hub UI."""

from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Sequence

from .benchmark_suite import run_suite_simulation
from .catalog import filter_projects
from .reporter import render_portfolio_markdown
from .server import serve


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="ai-eng-projects")
    sub = parser.add_subparsers(dest="command", required=True)

    ls_p = sub.add_parser("list", help="List portfolio repositories")
    ls_p.add_argument("--category", default=None)
    ls_p.add_argument("--year", type=int, default=None)

    sum_p = sub.add_parser("summary", help="Print portfolio benchmark summary")
    sum_p.add_argument("--format", choices=["json", "markdown"], default="json")

    srv_p = sub.add_parser("serve", help="Start local observability dashboard server")
    srv_p.add_argument("--host", default="127.0.0.1")
    srv_p.add_argument("--port", type=int, default=8765)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(list(argv) if argv is not None else None)
    if args.command == "list":
        items = [p.to_dict() for p in filter_projects(category=args.category, year=args.year)]
        print(json.dumps(items, indent=2))
        return 0
    if args.command == "summary":
        snap = run_suite_simulation()
        if args.format == "markdown":
            print(render_portfolio_markdown(snap))
        else:
            print(json.dumps(snap.to_dict(), indent=2))
        return 0
    if args.command == "serve":
        httpd = serve(args.host, args.port)
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            httpd.server_close()
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())
