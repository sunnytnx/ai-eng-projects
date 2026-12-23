"""Quickstart summarizing the 22-project AI Engineering portfolio."""

from ai_eng_hub import filter_projects, render_portfolio_markdown, run_suite_simulation


def main() -> None:
    snap = run_suite_simulation()
    print("2026 projects:", [p.name for p in filter_projects(year=2026)])
    print(render_portfolio_markdown(snap).splitlines()[0])
    print("Total projects:", snap.projects_count)


if __name__ == "__main__":
    main()
