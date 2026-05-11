#!/usr/bin/env python3
"""Export lightweight ontology.json + edges.json from docs front matter and links."""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
OUT = ROOT / "ontology"


def parse_front_matter(text: str) -> tuple[dict[str, str], str]:
    if not text.startswith("---\n"):
        return {}, text
    end = text.find("\n---\n", 4)
    if end == -1:
        return {}, text
    raw = text[4:end]
    body = text[end + 5 :]
    data: dict[str, str] = {}
    for line in raw.splitlines():
        m = re.match(r"^([a-zA-Z0-9_]+):\s*(.*)$", line)
        if m:
            k, v = m.group(1), m.group(2).strip()
            if v.startswith('"') and v.endswith('"'):
                v = v[1:-1]
            data[k] = v
    return data, body


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    nodes: list[dict] = []
    edges: list[dict] = []
    link_re = re.compile(r"\]\(([^)]+\.md)\)")

    for path in sorted(DOCS.rglob("*.md")):
        rel = path.relative_to(DOCS).as_posix()
        text = path.read_text(encoding="utf-8")
        fm, body = parse_front_matter(text)
        node_id = rel.removesuffix(".md")
        nodes.append({"id": node_id, "path": f"docs/{rel}", **fm})
        for m in link_re.finditer(body):
            target = m.group(1)
            if target.startswith("http"):
                continue
            tgt_norm = (path.parent / target).resolve()
            try:
                tgt_rel = tgt_norm.relative_to(DOCS.resolve()).as_posix()
            except ValueError:
                continue
            edges.append(
                {
                    "from": node_id,
                    "to": tgt_rel.removesuffix(".md"),
                    "rel": "links_to",
                }
            )

    (OUT / "ontology.json").write_text(
        json.dumps({"nodes": nodes}, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    (OUT / "edges.json").write_text(
        json.dumps({"edges": edges}, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    print(f"wrote {OUT / 'ontology.json'} and edges.json ({len(nodes)} nodes, {len(edges)} edges)")


if __name__ == "__main__":
    main()
