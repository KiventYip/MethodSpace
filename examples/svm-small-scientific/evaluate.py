"""Load saved metrics from train.py (smoke / CI friendly)."""

from __future__ import annotations

import json
from pathlib import Path


def main() -> None:
    path = Path(__file__).resolve().parent / "artifacts" / "metrics.json"
    if not path.exists():
        raise SystemExit("Run train.py first to generate artifacts/metrics.json")
    data = json.loads(path.read_text(encoding="utf-8"))
    print("Evaluation summary:")
    print(json.dumps(data, indent=2))


if __name__ == "__main__":
    main()
