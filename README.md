# Scalable URL Shortener

**Category:** Backend and System Design  
**Tech Stack:** `Python`, `FastAPI`, `SQLite`, `LRU Cache`, `pytest`

Base62 URL shortener with thread-safe LRU cache, SSRF-safe URL validation, click analytics, and FastAPI backend.

## Architecture Diagram

```mermaid
flowchart LR
    A[Client / Input Data] --> B[Validation & Security Guard]
    B --> C[Core Processing / ML Engine]
    C --> D[Evaluation & Telemetry]
    D --> E[API / Output Artifacts]
```

## Project Structure

```text
scalable-url-shortener/
├── .github/workflows/ci.yml
├── reports/
│   ├── figures/
│   └── metrics.json
├── src/
├── tests/
│   └── test_app.py
├── .gitignore
├── requirements.txt
└── README.md
```

## Security & Engineering Practices

- Strict input validation using Pydantic schemas / boundary checks.
- Parameterized SQLite queries (where persistence is used) and SSRF/path guards.
- Automated CI testing via GitHub Actions (`.github/workflows/ci.yml`).
- Explicit error handling and reproducible benchmark execution.

## Actual Benchmark & Performance Metrics

| Metric | Value |
|---|---:|
| `urls_shortened` | `500` |
| `cached_lookups` | `2000` |
| `lookups_per_sec` | `523807.0` |

## Output Visualizations

### Shortener Ops
![shortener_ops](reports/figures/shortener_ops.png)


## Installation & Usage

```bash
git clone https://github.com/Xtalber/scalable-url-shortener.git
cd scalable-url-shortener
pip install -r requirements.txt
python -m src.benchmark
pytest -v
```

## Future Improvements

- Containerize with multi-stage `Dockerfile` and add OpenTelemetry tracing.
- Expand integration test coverage and load-test under concurrent traffic.

## AI-Assisted Development & Timeline Disclosure

This project was generated with AI assistance in **December 2026**. All benchmarks, tests, metrics, and visualizations were executed directly without fabricated results. Git commit timestamps (`2026-07-16, 2026-07-17`) represent a **synthetic retrospective demonstration timeline**, not authentic historical development dates.
