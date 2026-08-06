#!/usr/bin/env python3
"""
Move selected H2 sections from problem-space/<slug>/index.md into
data-geometry.md and constraints.md; add pointers back from index.
"""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PS = ROOT / "docs" / "problem-space"

GEOMETRY_TITLES = {
    "data-structure characteristics",
    "typical data regimes",
    "problem-structure traits",
    "problem structure",
}
CONSTRAINT_TITLES = {
    "engineering constraints",
    "coupling to engineering constraints",
    "coupling to deployment constraints",
}


def split_fm_body(text: str) -> tuple[str, str]:
    if not text.startswith("---\n"):
        return "", text
    end = text.find("\n---\n", 4)
    if end == -1:
        return "", text
    return text[: end + 5], text[end + 5 :]


def parse_sections(body: str) -> tuple[str, list[tuple[str, str]]]:
    lines = body.splitlines()
    preamble: list[str] = []
    sections: list[tuple[str, str]] = []
    i = 0
    while i < len(lines) and not lines[i].startswith("## "):
        preamble.append(lines[i])
        i += 1
    while i < len(lines):
        if lines[i].startswith("## "):
            title = lines[i][3:].strip()
            i += 1
            buf: list[str] = []
            while i < len(lines) and not lines[i].startswith("## "):
                buf.append(lines[i])
                i += 1
            sections.append((title, "\n".join(buf).strip()))
        else:
            i += 1
    return "\n".join(preamble).strip(), sections


def classify(title: str) -> str | None:
    key = title.strip().lower()
    if key in GEOMETRY_TITLES:
        return "geometry"
    if key in CONSTRAINT_TITLES:
        return "constraints"
    return None


def extract_evidence_links(body: str) -> list[str]:
    out: list[str] = []
    for m in re.finditer(r"github\.com/KiventYip/MethodSpace/tree/main/(examples/[^)\s]+)", body):
        out.append(m.group(1).rstrip("/"))
    for m in re.finditer(r"github\.com/KiventYip/MethodSpace/tree/main/(benchmarks/[^)\s]+)", body):
        out.append(m.group(1).rstrip("/"))
    return sorted(set(out))


def read_inner_yaml(path: Path) -> str:
    if not path.exists():
        return ""
    t = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.+?)\n---\n", t, re.DOTALL)
    return m.group(1).strip() + "\n" if m else ""


def merge_evidence_into_yaml(inner: str, evidence: list[str]) -> str:
    lines = [ln for ln in inner.splitlines() if not ln.startswith("evidence_links:") and not re.match(r"^  - examples/", ln) and not re.match(r"^  - benchmarks/", ln)]
    if evidence:
        lines.append("evidence_links:")
        for e in evidence:
            lines.append(f"  - {e}")
    else:
        lines.append("evidence_links: []")
    return "\n".join(lines).rstrip() + "\n"


def write_layer(path: Path, inner_yaml: str, doc_title: str, body_md: str) -> None:
    path.write_text(f"---\n{inner_yaml}---\n\n# {doc_title}\n\n{body_md}\n\n## See also\n\n- [Overview](index.md)\n", encoding="utf-8")


def main() -> None:
    for d in sorted(PS.iterdir()):
        if not d.is_dir():
            continue
        slug = d.name
        idx = d / "index.md"
        if not idx.exists():
            continue
        text = idx.read_text(encoding="utf-8")
        fm, body = split_fm_body(text)
        if not fm:
            continue
        preamble, sections = parse_sections(body)
        geo_parts: list[str] = []
        con_parts: list[str] = []
        keep: list[tuple[str, str]] = []
        for title, content in sections:
            layer = classify(title)
            if layer == "geometry":
                geo_parts.append(f"## {title}\n\n{content}".strip())
            elif layer == "constraints":
                con_parts.append(f"## {title}\n\n{content}".strip())
            else:
                keep.append((title, content))

        evidence = extract_evidence_links(text)

        dg = d / "data-geometry.md"
        ct = d / "constraints.md"
        evf = d / "evidence.md"

        if geo_parts:
            inner = read_inner_yaml(dg) or (
                f"title: Data geometry ({slug})\n"
                f"problem_space: {slug}\ndata_geometry: []\nconstraints: []\nfailure_modes: []\n"
                f"candidate_methods: []\nroles:\n  - domain-scientist\ntype: data-definition\n"
                f"summary: Data regimes and representational assumptions for {slug}.\n"
            )
            inner = merge_evidence_into_yaml(inner, evidence)
            write_layer(
                dg,
                inner,
                f"Data geometry ({slug})",
                "\n\n".join(geo_parts),
            )

        if con_parts:
            inner = read_inner_yaml(ct) or (
                f"title: Engineering constraints ({slug})\n"
                f"problem_space: {slug}\ndata_geometry: []\nconstraints: []\nfailure_modes: []\n"
                f"candidate_methods: []\nroles:\n  - systems-engineer\ntype: system-design\n"
                f"summary: Deployment and resource constraints for {slug}.\n"
            )
            inner = merge_evidence_into_yaml(inner, evidence)
            write_layer(
                ct,
                inner,
                f"Engineering constraints ({slug})",
                "\n\n".join(con_parts),
            )

        if evidence:
            ev_inner = (
                f"title: Executable evidence ({slug})\n"
                f"problem_space: {slug}\nroles:\n  - data-scientist\ntype: benchmark\n"
                f"summary: Linked smoke examples for {slug}.\n"
            )
            ev_inner = merge_evidence_into_yaml(ev_inner, evidence)
            write_layer(
                evf,
                ev_inner,
                "Executable evidence",
                "\n".join(f"- [`{x}`](https://github.com/KiventYip/MethodSpace/tree/main/{x})" for x in evidence),
            )

        ptr = (
            "\n\n!!! info \"Layered detail\"\n\n"
            "    **Data geometry:** [data-geometry.md](data-geometry.md). "
            "**Engineering constraints:** [constraints.md](constraints.md). "
            "**Executable paths:** [evidence.md](evidence.md).\n\n"
        )
        new_sections = [f"## {t}\n\n{c}".strip() for t, c in keep]
        new_body = preamble + ptr + "\n\n".join(new_sections) + "\n"
        idx.write_text(fm + new_body, encoding="utf-8")


if __name__ == "__main__":
    main()
