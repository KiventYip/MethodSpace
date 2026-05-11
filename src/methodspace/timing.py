"""Lightweight timing helpers for benchmarks."""

from __future__ import annotations

import time
from contextlib import contextmanager
from typing import Iterator


@contextmanager
def timer() -> Iterator[list[float]]:
    """Yield a one-element list that receives elapsed seconds on exit."""
    bucket: list[float] = []
    t0 = time.perf_counter()
    try:
        yield bucket
    finally:
        bucket.append(time.perf_counter() - t0)
