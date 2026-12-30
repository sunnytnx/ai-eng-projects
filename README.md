# ai-eng-projects

Unified hub, portfolio catalog, benchmark aggregator, and interactive HTTP/HTML observability explorer tying together the 22-project AI Engineering suite (`token-budget-kit` through `ai-eval-gate-ci`).

## What's Inside

- **22-Project Portfolio Catalog (`catalog.py`)**: Structured metadata, categories (`RAG`, `Agents`, `Routing & Caching`, `Safety & Context`, `Evals & Observability`), and dependency-free search/filtering across all 22 repositories.
- **Unified Benchmark Runner (`benchmark_suite.py`)**: Simulates end-to-end RAG + semantic cache + guardrail + evaluation pipeline metrics and generates Markdown/JSON summary reports.
- **Interactive Web Explorer (`server.py` + `static/index.html`)**: Stdlib WSGI/HTTP API server (`/api/projects`, `/api/metrics`, `/health`) serving a rich zero-dependency dark-mode dashboard UI.
## Quickstart

```bash
python3 examples/quickstart.py
ai-eng-projects summary --format markdown
ai-eng-projects serve --port 8765
pytest -v
```
