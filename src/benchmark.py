"""Benchmark URL Shortener encoding and cached resolution throughput."""
import json
import time
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from src.shortener import URLShortenerService


def run_benchmark(root: Path):
    svc = URLShortenerService(cache_capacity=256)
    codes = [svc.shorten(f"https://example.com/resource/{i}") for i in range(500)]
    t0 = time.perf_counter()
    for _ in range(10):
        for c in codes[:200]:
            svc.resolve(c)
    elapsed = time.perf_counter() - t0
    metrics = {
        "urls_shortened": 500,
        "cached_lookups": 2000,
        "lookups_per_sec": round(2000.0 / max(1e-6, elapsed), 1),
    }
    (root / "reports" / "figures").mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(6, 4.5))
    ax.bar(["Shortened", "Cached Lookups"], [500, 2000], color=["#0ea5e9", "#2563eb"])
    ax.set_title("URL Shortener Benchmark Operations")
    fig.tight_layout()
    fig.savefig(root / "reports" / "figures" / "shortener_ops.png", dpi=150)
    plt.close(fig)
    (root / "reports" / "metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")


if __name__ == "__main__":
    run_benchmark(Path(__file__).resolve().parent.parent)
