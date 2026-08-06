"""Create data-geometry.md, constraints.md, evidence.md under each problem-space/<slug>/ if missing."""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs" / "problem-space"

SLUGS = [
    "small-data-learning",
    "graph-structured-data",
    "multimodal-learning",
    "long-context-reasoning",
    "uncertainty-aware-learning",
    "topology-sensitive-problems",
    "scientific-simulation",
    "scientific-machine-learning",
    "low-latency-inference",
    "retrieval-intensive-systems",
    "sequential-modeling",
]

DATA_GEOMETRY = """---
title: Data geometry ({slug})
problem_space: {slug}
data_geometry: []
constraints: []
failure_modes: []
candidate_methods: []
roles:
  - domain-scientist
type: data-definition
summary: Data geometry and representation assumptions for this problem space (cross-links to overview).
evidence_links: []
---

# Data geometry ({slug})

This page is the **machine-readable hub for data structure / representation assumptions**; narrative detail lives under “Data structure” in the [overview](index.md) for this slug.

## Global ontology

- [Tags and facets](../../ontology/tags-and-facets.md)  
- [Conceptual map](../../ontology/conceptual-map.md)
"""

CONSTRAINTS = """---
title: Engineering constraints ({slug})
problem_space: {slug}
data_geometry: []
constraints:
  - cross-linked-from-engineering-constraints
failure_modes: []
candidate_methods: []
roles:
  - systems-engineer
type: system-design
summary: Entry point for hard constraints common to this family; full constraint language lives under engineering-constraints/.
evidence_links: []
---

# Engineering constraints ({slug})

Constraint summaries appear in the [overview](index.md). Cross-cutting **deployment and resource** constraints: [Engineering constraints index](../../engineering-constraints/index.md) and [Validation](../../validation/index.md).
"""

EVIDENCE = """---
title: Executable evidence ({slug})
problem_space: {slug}
data_geometry: []
constraints: []
failure_modes: []
candidate_methods: []
roles:
  - data-scientist
type: benchmark
summary: Minimal links to examples, benchmarks, experiments, and notebooks in this repository.
evidence_links:
  - examples/README
---

# Executable evidence ({slug})

- Repository [`examples/`](https://github.com/KiventYip/MethodSpace/tree/main/examples)  
- [`benchmarks/`](https://github.com/KiventYip/MethodSpace/tree/main/benchmarks)  
- [`experiments/`](https://github.com/KiventYip/MethodSpace/tree/main/experiments)  
- [`notebooks/`](https://github.com/KiventYip/MethodSpace/tree/main/notebooks)

Concrete paths follow each problem [overview](index.md) under “Executable validation.”
"""


def main() -> None:
    for slug in SLUGS:
        d = DOCS / slug
        if not d.is_dir():
            continue
        for name, template in (
            ("data-geometry.md", DATA_GEOMETRY),
            ("constraints.md", CONSTRAINTS),
            ("evidence.md", EVIDENCE),
        ):
            p = d / name
            if p.exists():
                continue
            p.write_text(template.format(slug=slug), encoding="utf-8")


if __name__ == "__main__":
    main()
