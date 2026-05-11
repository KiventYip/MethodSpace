"""Synthetic LLM routing / cost–quality simulation (no API keys)."""

from __future__ import annotations

from dataclasses import dataclass
import random
from typing import Iterable


@dataclass(frozen=True)
class ModelTier:
    name: str
    relative_cost_per_1k_tokens: float
    mean_quality: float  # 0–1 synthetic score
    latency_ms_mean: float


DEFAULT_TIERS: tuple[ModelTier, ...] = (
    ModelTier("small", 1.0, 0.55, 40.0),
    ModelTier("medium", 4.0, 0.72, 120.0),
    ModelTier("large", 18.0, 0.86, 350.0),
)


def simulate_request(
    difficulty: float,
    tier: ModelTier,
    rng: random.Random,
) -> dict:
    """Return one synthetic (quality, cost, latency) sample for a request."""
    noise = rng.gauss(0, 0.06)
    quality = max(0.0, min(1.0, tier.mean_quality * difficulty + noise))
    tokens = int(rng.gauss(900, 200))
    tokens = max(50, tokens)
    cost = (tokens / 1000.0) * tier.relative_cost_per_1k_tokens
    latency = max(5.0, rng.gauss(tier.latency_ms_mean, tier.latency_ms_mean * 0.25))
    return {"quality": quality, "cost": cost, "latency_ms": latency, "tokens": tokens}


def run_routing_simulation(
    n_requests: int = 2000,
    *,
    seed: int = 0,
    tiers: Iterable[ModelTier] = DEFAULT_TIERS,
) -> list[dict]:
    """Simple static routing: map difficulty quantiles to tiers (demo policy)."""
    rng = random.Random(seed)
    tier_list = list(tiers)
    rows: list[dict] = []
    for _ in range(n_requests):
        difficulty = rng.random()
        if difficulty < 0.45:
            tier = tier_list[0]
        elif difficulty < 0.8:
            tier = tier_list[1]
        else:
            tier = tier_list[2]
        sample = simulate_request(difficulty, tier, rng)
        sample.update({"tier": tier.name, "difficulty": difficulty})
        rows.append(sample)
    return rows
