"""Ensure machine-readable front matter on docs under problem-space/."""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs" / "problem-space"

REQUIRED_EXTRA = """problem_space: {ps}
data_geometry: []
constraints: []
failure_modes: []
candidate_methods: []
roles:
  - ml-engineer
type: data-definition
summary: "{summary}"
evidence_links: []
"""


def parse_fm(body: str) -> tuple[dict[str, str] | None, str]:
    if not body.startswith("---\n"):
        return None, body
    end = body.find("\n---\n", 4)
    if end == -1:
        return None, body
    fm_raw = body[4:end]
    rest = body[end + 5 :]
    return {"_raw": fm_raw}, rest


def has_key(fm_raw: str, key: str) -> bool:
    return re.search(rf"^{key}:\s*(\S|$)", fm_raw, re.MULTILINE) is not None


def problem_slug(path: Path) -> str:
    rel = path.relative_to(DOCS).parts
    if len(rel) == 1:
        return "problem-space-index"
    return rel[0]


def main() -> None:
    for path in sorted(DOCS.rglob("*.md")):
        text = path.read_text(encoding="utf-8")
        if not text.startswith("---\n"):
            continue
        end = text.find("\n---\n", 4)
        if end == -1:
            continue
        fm_raw = text[4:end]
        rest = text[end + 5 :]
        if has_key(fm_raw, "problem_space"):
            continue
        ps = problem_slug(path)
        title_m = re.search(r"^title:\s*(.+)$", fm_raw, re.MULTILINE)
        summary = (title_m.group(1).strip() if title_m else path.stem).replace('"', "'")[:200]
        block = REQUIRED_EXTRA.format(ps=ps, summary=summary)
        if not has_key(fm_raw, "title"):
            fm_raw = f"title: {path.stem}\n" + fm_raw
        new_fm = fm_raw.rstrip() + "\n" + block
        path.write_text(f"---\n{new_fm}---\n{rest}", encoding="utf-8")


if __name__ == "__main__":
    main()
