#!/usr/bin/env python3
"""Merge failure-regions/ and candidate-methods/ into single markdown files per problem slug."""

from __future__ import annotations

import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs" / "problem-space"


def strip_front_matter(text: str) -> str:
    if not text.startswith("---\n"):
        return text
    end = text.find("\n---\n", 4)
    if end == -1:
        return text
    return text[end + 5 :]


def human_title(stem: str) -> str:
    return stem.replace("-", " ").title()


def merge_subdir(slug: str, sub: str, out_name: str, doc_title: str) -> bool:
    d = DOCS / slug / sub
    if not d.is_dir():
        return False
    pieces: list[str] = [
        "---\n",
        f"title: {doc_title}\n",
        f"problem_space: {slug}\n",
        "roles:\n",
        "  - ml-engineer\n",
        "type: method-analysis\n",
        f'summary: "Consolidated {sub.replace("-", " ")} for the {slug} problem family."\n',
        "evidence_links: []\n",
        "---\n\n",
        f"# {doc_title}\n\n",
    ]
    for p in sorted(d.glob("*.md")):
        body = strip_front_matter(p.read_text(encoding="utf-8")).strip()
        pieces.append(f"## {human_title(p.stem)}\n\n")
        pieces.append(body + "\n\n")
    out = DOCS / slug / out_name
    out.write_text("".join(pieces), encoding="utf-8")
    shutil.rmtree(d)
    print(f"merged {slug}/{sub} -> {slug}/{out_name}")
    return True


def main() -> int:
    if not DOCS.is_dir():
        print("missing", DOCS, file=sys.stderr)
        return 1
    for child in sorted(DOCS.iterdir(), key=lambda p: p.name):
        if not child.is_dir():
            continue
        slug = child.name
        merge_subdir(slug, "failure-regions", "failure-regions.md", "Failure regions")
        merge_subdir(slug, "candidate-methods", "candidate-methods.md", "Candidate methods")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
