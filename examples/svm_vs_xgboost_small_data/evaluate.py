"""Re-score saved models pattern: here simply reprints metrics.json if present."""

from __future__ import annotations

import json
from pathlib import Path


def main() -> None:
    p = Path(__file__).resolve().parent / "artifacts" / "metrics.json"
    if not p.exists():
        raise SystemExit("Run train.py first.")
    print(p.read_text(encoding="utf-8"))


if __name__ == "__main__":
    main()
