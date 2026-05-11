#!/usr/bin/env python3
"""Fail if docs under problem-space/ lack required YAML front matter."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
PROBLEM_PREFIX = DOCS / "problem-space"

REQUIRED = ("problem_space:", "type:", "summary:")
ROLE_KEYS = ("roles:", "role:")


def main() -> int:
    errors: list[str] = []
    for path in sorted(PROBLEM_PREFIX.rglob("*.md")):
        text = path.read_text(encoding="utf-8")
        if not text.startswith("---\n"):
            errors.append(f"missing front matter: {path.relative_to(ROOT)}")
            continue
        end = text.find("\n---\n", 4)
        if end == -1:
            errors.append(f"unclosed front matter: {path.relative_to(ROOT)}")
            continue
        fm = text[4:end]
        for key in REQUIRED:
            if key not in fm:
                errors.append(f"missing `{key.strip(':')}`: {path.relative_to(ROOT)}")
        if not any(k in fm for k in ROLE_KEYS):
            errors.append(f"missing `roles` or `role`: {path.relative_to(ROOT)}")
    if errors:
        print("validate_doc_metadata: FAILED", file=sys.stderr)
        for e in errors:
            print(e, file=sys.stderr)
        return 1
    print("validate_doc_metadata: OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
