#!/usr/bin/env python3
"""Rewrite links after merging failure-regions/*.md and candidate-methods/*.md."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"


def rewrite_failure_link(prefix: str, stem: str) -> str:
    """prefix is the path inside (...) before 'failure-regions/STEM.md'."""
    if prefix == "../":
        return f"failure-regions.md#{stem}"
    if prefix == "" or prefix is None:
        return f"failure-regions.md#{stem}"
    if not prefix.endswith("/"):
        prefix = prefix + "/"
    return f"{prefix}failure-regions.md#{stem}"


def rewrite_candidate_link(prefix: str, stem: str) -> str:
    if prefix == "../":
        return f"candidate-methods.md#{stem}"
    if prefix == "" or prefix is None:
        return f"candidate-methods.md#{stem}"
    if not prefix.endswith("/"):
        prefix = prefix + "/"
    return f"{prefix}candidate-methods.md#{stem}"


def patch_text(text: str) -> str:
    text = text.replace("uncertainty-aware-systems", "uncertainty-aware-learning")
    text = text.replace("graph-structured-data/data-geometry.md", "graph-structured-data/invariances.md")

    def _fr(m: re.Match[str]) -> str:
        return f"]({rewrite_failure_link(m.group(1), m.group(2))})"

    text = re.sub(r"\]\(([^)]*?)failure-regions/([a-z0-9-]+)\.md\)", _fr, text)

    def _cm(m: re.Match[str]) -> str:
        return f"]({rewrite_candidate_link(m.group(1), m.group(2))})"

    text = re.sub(r"\]\(([^)]*?)candidate-methods/([a-z0-9-]+)\.md\)", _cm, text)
    return text


def main() -> int:
    changed = 0
    for path in sorted(DOCS.rglob("*.md")):
        raw = path.read_text(encoding="utf-8")
        new = patch_text(raw)
        if new != raw:
            path.write_text(new, encoding="utf-8")
            changed += 1
    for path in [ROOT / "scripts" / "fix_internal_links.py", ROOT / "scripts" / "bootstrap_problem_space_layers.py"]:
        if not path.exists():
            continue
        raw = path.read_text(encoding="utf-8")
        new = patch_text(raw)
        if new != raw:
            path.write_text(new, encoding="utf-8")
            changed += 1
    print(f"touched {changed} files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
