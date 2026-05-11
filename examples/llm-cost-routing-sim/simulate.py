"""Simulate cost/quality/latency under a simple static routing policy."""

from __future__ import annotations

import json
import statistics
from pathlib import Path

from methodspace.routing import run_routing_simulation


def summarize(rows: list[dict]) -> dict:
    by_tier: dict[str, list[dict]] = {}
    for r in rows:
        by_tier.setdefault(r["tier"], []).append(r)
    out: dict[str, dict[str, float]] = {}
    for tier, items in by_tier.items():
        costs = [x["cost"] for x in items]
        quals = [x["quality"] for x in items]
        lats = [x["latency_ms"] for x in items]
        out[tier] = {
            "n": float(len(items)),
            "mean_cost": float(statistics.mean(costs)),
            "mean_quality": float(statistics.mean(quals)),
            "p95_latency_ms": float(sorted(lats)[int(0.95 * (len(lats) - 1))]),
        }
    overall_cost = sum(r["cost"] for r in rows)
    overall_q = statistics.mean(r["quality"] for r in rows)
    return {"by_tier": out, "total_cost": overall_cost, "mean_quality": overall_q, "n": len(rows)}


def main() -> None:
    rows = run_routing_simulation(n_requests=4000, seed=7)
    summary = summarize(rows)
    out = Path(__file__).resolve().parent / "artifacts"
    out.mkdir(exist_ok=True)
    (out / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
