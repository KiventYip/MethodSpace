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
title: 数据几何（{slug}）
problem_space: {slug}
data_geometry: []
constraints: []
failure_modes: []
candidate_methods: []
roles:
  - domain-scientist
type: data-definition
summary: 问题空间下的数据几何与表示假设切片（与概述页互链）。
evidence_links: []
---

# 数据几何（{slug}）

本页为 **数据结构 / 表示假设** 的机器可读枢纽；叙事性说明见同目录 [概述](index.md) 中的「数据结构特征」。

## 与全局本体

- [标签与切面](../../ontology/tags-and-facets.md)  
- [概念地图](../../ontology/conceptual-map.md)
"""

CONSTRAINTS = """---
title: 工程约束（{slug}）
problem_space: {slug}
data_geometry: []
constraints:
  - cross-linked-from-engineering-constraints
failure_modes: []
candidate_methods: []
roles:
  - systems-engineer
type: system-design
summary: 本问题族常见硬约束入口，详细约束语言见 engineering-constraints/。
evidence_links: []
---

# 工程约束（{slug}）

概述中的约束摘要见 [概述](index.md)。横切 **部署与资源** 约束见 [工程约束索引](../../engineering-constraints/index.md) 与 [验证与闭环](../../validation/index.md)。
"""

EVIDENCE = """---
title: 可执行证据（{slug}）
problem_space: {slug}
data_geometry: []
constraints: []
failure_modes: []
candidate_methods: []
roles:
  - data-scientist
type: benchmark
summary: 链接到仓库内 examples / benchmarks / experiments / notebooks 的最小证据集。
evidence_links:
  - examples/README
---

# 可执行证据（{slug}）

- 仓库 [`examples/`](https://github.com/your-org/MethodSpace/tree/main/examples)  
- [`benchmarks/`](https://github.com/your-org/MethodSpace/tree/main/benchmarks)  
- [`experiments/`](https://github.com/your-org/MethodSpace/tree/main/experiments)  
- [`notebooks/`](https://github.com/your-org/MethodSpace/tree/main/notebooks)

具体路径以各问题 [概述](index.md) 内「配套可执行验证」为准。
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
