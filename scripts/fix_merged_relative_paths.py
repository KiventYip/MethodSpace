#!/usr/bin/env python3
"""Fix relative links inside consolidated problem-space hub pages (one directory shallower)."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs" / "problem-space"


def patch_file(path: Path) -> bool:
    text = path.read_text(encoding="utf-8")
    orig = text

    # Bare sibling method/failure filenames -> same-page anchors
    text = re.sub(r"\]\(([a-z0-9-]+)\.md\)", r"](#\1)", text)

    # One fewer ../ to reach docs/ top-level folders
    for prefix in (
        "engineering-constraints",
        "decision-protocols",
        "llm-systems",
        "ontology",
        "methods",
        "scientific-ml",
        "domain-applications",
        "evidence",
        "contribute",
        "philosophy",
    ):
        text = text.replace(f"../../../{prefix}/", f"../../{prefix}/")

    # problem-space sibling: ../../other-slug -> ../other-slug
    text = re.sub(
        r"\]\(\.\./\.\./([a-z0-9-]+)/",
        r"](../\1/",
        text,
    )

    # Same-folder index used to be ../../this-slug/index.md
    slug = path.parent.name
    text = text.replace(f"](../../{slug}/index.md)", "](index.md)")
    text = text.replace(f"](../{slug}/index.md)", "](index.md)")
    for hub in (
        "index.md",
        "constraints.md",
        "data-geometry.md",
        "evidence.md",
        "invariances.md",
        "failure-regions.md",
        "candidate-methods.md",
    ):
        text = text.replace(f"](../../{hub})", f"](../{hub}")

    if text != orig:
        path.write_text(text, encoding="utf-8")
        return True
    return False


def main() -> int:
    changed = 0
    for name in ("candidate-methods.md", "failure-regions.md"):
        for path in sorted(DOCS.glob(f"*/{name}")):
            if patch_file(path):
                changed += 1
                print("patched", path.relative_to(ROOT))
    print(f"patched {changed} files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
