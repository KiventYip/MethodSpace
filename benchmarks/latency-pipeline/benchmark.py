"""Synthetic matmul micro-benchmark for batch-size vs latency discussion."""

from __future__ import annotations

import argparse
import json
import statistics
import time
from pathlib import Path

import numpy as np
import yaml


def bench_once(n: int, batch: int, rng: np.random.Generator) -> float:
    a = rng.standard_normal((batch, n, n)).astype(np.float32)
    b = rng.standard_normal((batch, n, n)).astype(np.float32)
    t0 = time.perf_counter()
    _ = np.matmul(a, b)
    return time.perf_counter() - t0


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", type=Path, default=Path(__file__).with_name("config.yaml"))
    args = parser.parse_args()
    cfg = yaml.safe_load(args.config.read_text(encoding="utf-8"))
    rng = np.random.default_rng(int(cfg.get("seed", 0)))
    results: list[dict] = []
    for n in cfg["matrix_sizes"]:
        for batch in cfg["batch_sizes"]:
            for _ in range(int(cfg.get("warmup_steps", 3))):
                bench_once(n, batch, rng)
            times: list[float] = []
            for _ in range(int(cfg.get("measure_steps", 20))):
                times.append(bench_once(n, batch, rng))
            times_sorted = sorted(times)
            p95 = times_sorted[int(0.95 * (len(times_sorted) - 1))]
            results.append(
                {
                    "n": n,
                    "batch_size": batch,
                    "p50_ms": statistics.median(times) * 1000.0,
                    "p95_ms": p95 * 1000.0,
                    "mean_ms": float(sum(times) / len(times) * 1000.0),
                }
            )
    out_dir = Path(__file__).resolve().parent / "artifacts"
    out_dir.mkdir(exist_ok=True)
    out_path = out_dir / "latency.json"
    out_path.write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(out_path.read_text(encoding="utf-8"))


if __name__ == "__main__":
    main()
