"""Run lightweight examples for local/CI smoke (no torch required)."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path


def run(cmd: list[str]) -> None:
    print("+", " ".join(cmd))
    subprocess.check_call(cmd)


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    py = sys.executable
    run([py, str(root / "examples" / "svm-small-scientific" / "train.py")])
    run([py, str(root / "examples" / "svm-small-scientific" / "evaluate.py")])
    run([py, str(root / "examples" / "llm-cost-routing-sim" / "simulate.py")])
    run([py, str(root / "examples" / "tabular-transformer-vs-xgboost" / "train.py")])
    run([py, str(root / "benchmarks" / "latency-pipeline" / "benchmark.py")])


if __name__ == "__main__":
    main()
