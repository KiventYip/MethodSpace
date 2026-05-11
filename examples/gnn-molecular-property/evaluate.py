"""Print GNN example metrics."""

from __future__ import annotations

import json
from pathlib import Path


def main() -> None:
    p = Path(__file__).resolve().parent / "artifacts" / "metrics.json"
    if not p.exists():
        raise SystemExit("Run train.py first.")
    print(json.dumps(json.loads(p.read_text(encoding="utf-8")), indent=2))


if __name__ == "__main__":
    main()
