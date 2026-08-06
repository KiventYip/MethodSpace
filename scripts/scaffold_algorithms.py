#!/usr/bin/env python3
"""Scaffold algorithm pages under docs/algorithms/.

Generates a family/index + one page per algorithm using a shared skeleton:
Mathematical formulation -> dataset distribution signatures -> fit/struggle ->
attribution (data vs algorithm) -> empirical-evidence placeholder -> see also.

Design goals
------------
- Reusable: to add an algorithm, edit ``FAMILIES`` below and re-run.
- Existence-protected: existing files are skipped so hand-written content is
  never clobbered. Pass ``--force`` to overwrite.
- ``--print-nav`` emits a ready-to-paste mkdocs.yml nav fragment.

Usage
-----
    python scripts/scaffold_algorithms.py            # create missing pages
    python scripts/scaffold_algorithms.py --force    # rewrite all pages
    python scripts/scaffold_algorithms.py --print-nav
"""

from __future__ import annotations

import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ALGO_ROOT = ROOT / "docs" / "algorithms"

# --------------------------------------------------------------------------- #
# Algorithm catalogue. Each family: (family_slug, family_title, distribution
# axis label, [(algo_slug, algo_title, one-line summary), ...]).
# The `signature_label` customises section 3 wording per family (e.g. RL uses
# environment/reward structure instead of dataset distribution).
# --------------------------------------------------------------------------- #

FAMILIES: list[dict] = [
    {
        "slug": "classical",
        "title": "Classical machine learning",
        "signature_label": "dataset distribution signatures",
        "blurb": "Low-variance baselines whose assumptions are explicit and cheap to test first.",
        "algorithms": [
            ("linear-regression", "Linear regression", "Linear Gaussian baseline; the reference every regressor must beat."),
            ("logistic-regression", "Logistic regression", "Log-linear classifier with calibrated probabilities and a convex objective."),
            ("decision-tree", "Decision tree", "Axis-aligned recursive partitioning; interpretable but high variance."),
            ("random-forest", "Random forest", "Bagged decorrelated trees trading variance for a small bias increase."),
            ("gradient-boosting", "Gradient boosting (GBDT / XGBoost)", "Sequential residual fitting; the strong default on tabular data."),
            ("svm", "Support vector machine", "Max-margin classifier with kernels for small, clean, high-dimensional data."),
            ("knn", "k-nearest neighbours", "Non-parametric local averaging governed by the metric and density."),
            ("naive-bayes", "Naive Bayes", "Conditional-independence generative classifier; strong under scarce data."),
        ],
    },
    {
        "slug": "deep-learning",
        "title": "Deep learning",
        "signature_label": "dataset distribution signatures",
        "blurb": "Representation learners that pay off when data is abundant and structure is exploitable.",
        "algorithms": [
            ("mlp", "Multilayer perceptron", "Universal approximator over vectorised inputs with no structural prior."),
            ("cnn", "Convolutional neural network", "Locality and translation-equivariance priors for grid-structured signals."),
            ("rnn", "Recurrent neural network", "Sequential state propagation for ordered, variable-length inputs."),
            ("transformer", "Transformer", "Attention-based global mixing that scales with data and compute."),
            ("autoencoder", "Autoencoder", "Reconstruction-driven representation and anomaly detection."),
        ],
    },
    {
        "slug": "graph-neural-networks",
        "title": "Graph neural networks",
        "signature_label": "graph distribution signatures",
        "blurb": "Message-passing families whose fit hinges on homophily, degree, and diameter.",
        "related_problems": ["graph-structured-data"],
        "algorithms": [
            ("gcn", "Graph convolutional network (GCN)", "Symmetric-normalised neighbour averaging; a spectral-motivated smoother."),
            ("gat", "Graph attention network (GAT)", "Learned attention weights over neighbours for heterogeneous edges."),
            ("graphsage", "GraphSAGE", "Sampling-based inductive aggregation that scales to large graphs."),
            ("gin", "Graph isomorphism network (GIN)", "Maximally expressive sum-aggregation aligned with the WL test."),
        ],
    },
    {
        "slug": "unsupervised",
        "title": "Unsupervised & representation learning",
        "signature_label": "dataset distribution signatures",
        "blurb": "Structure discovery whose validity depends on geometry and density assumptions.",
        "algorithms": [
            ("kmeans", "k-means", "Spherical, balanced-cluster partitioning by within-cluster variance."),
            ("hierarchical-clustering", "Hierarchical clustering", "Linkage-based dendrograms without a fixed cluster count."),
            ("dbscan", "DBSCAN", "Density-based clustering that finds arbitrary shapes and flags noise."),
            ("pca", "Principal component analysis", "Linear variance-maximising projection and denoising."),
        ],
    },
    {
        "slug": "reinforcement-learning",
        "title": "Reinforcement learning",
        "signature_label": "environment & reward-structure signatures",
        "blurb": "Policy/value learners whose fit is governed by action space, reward density, and horizon.",
        "algorithms": [
            ("dqn", "Deep Q-network (DQN)", "Value-based control for discrete actions with experience replay."),
            ("ppo", "Proximal policy optimisation (PPO)", "Clipped policy-gradient method stable across continuous control."),
        ],
    },
]

# --------------------------------------------------------------------------- #
# Templates
# --------------------------------------------------------------------------- #

ROOT_INDEX = """---
title: Algorithms
type: overview
roles:
  - ml-engineer
summary: Algorithm-first companion to the problem-space atlas.
---

# Algorithms

This is the **algorithm-first** entry point. Where the [problem space](../problem-space/index.md)
starts from *what kind of task and data you have*, this section starts from *the method itself*
and asks the same disciplined questions for each one:

> Given an algorithm, **which data distributions make it fit**, when does it fail, and is a
> given result attributable to the **data distribution** or to an **inductive-bias mismatch**?

Every algorithm page follows one skeleton so pages stay comparable:

1. Mathematical formulation
2. Inductive bias & assumptions
3. When it fits — distribution signatures
4. When it struggles
5. Attribution: data or algorithm?
6. Empirical evidence (placeholder tables to fill in)
7. See also

Pages ship as **drafts** (`status: draft` in front matter); fill the `<!-- TODO -->`
markers and promote `status` to `in-progress` / `reviewed` as evidence lands.

## Families

| Family | Entry |
|--------|-------|
{family_rows}

## See also

- [Problem space (task-first view)](../problem-space/index.md)
- [Decision protocols](../decision-protocols/index.md)
- [Evidence hub](../evidence/index.md)
"""

FAMILY_INDEX = """---
title: {title}
algorithm_family: {slug}
type: overview
roles:
  - ml-engineer
summary: "{blurb}"
---

# {title}

{blurb}

## Algorithms in this family

| Algorithm | Page |
|-----------|------|
{algo_rows}

## Cross-family comparison (placeholder)

<!-- TODO: fill the comparison. One row per algorithm; keep axes consistent so
     readers can scan trade-offs at a glance. -->

| Algorithm | Best-fit {signature_label} | Main failure mode | Cost / scalability |
|-----------|---------------------------|-------------------|--------------------|
{compare_rows}

## See also

- [Algorithms index](../index.md)
- [Problem space](../../problem-space/index.md)
"""

ALGO_PAGE = """---
title: {title}
algorithm_family: {family_slug}
status: draft
roles:
  - ml-engineer
type: method-analysis
summary: "{summary}"
related_problems: [{related}]
datasets: []
---

# {title}

> **Status:** draft — fill the `<!-- TODO -->` sections, then promote `status`.

{summary}

## 1. Mathematical formulation

<!-- TODO: objective / update rule / key equations and complexity.
     State inputs, outputs, and the optimisation being solved. -->

## 2. Inductive bias & assumptions

<!-- TODO: what structural priors does this method encode, and what must hold
     for those priors to be correct? -->

## 3. When it fits — {signature_label}

<!-- TODO: fill the table. List the distribution / structure properties that
     make this algorithm appropriate, and the mechanism behind each. -->

| Signature | Range / condition | Favourable? | Mechanism (why) |
|-----------|-------------------|-------------|-----------------|
| <!-- e.g. feature scale --> | | | |
| | | | |

## 4. When it struggles

<!-- TODO: regimes where the inductive bias is wrong or the cost is unjustified. -->

## 5. Attribution: data or algorithm?

Separate two explanations for any observed result and give a **discriminating signal**
for each:

<!-- TODO -->

- **Distribution-driven** — the data geometry itself dictates the outcome.
  *Signal to check:* <!-- TODO -->
- **Bias-mismatch-driven** — the algorithm's inductive bias is misaligned with the task.
  *Signal to check:* <!-- TODO -->

## 6. Empirical evidence (placeholder)

<!-- TODO: replace with real runs. Keep dataset + metric + seed so results are
     reproducible. No fabricated numbers. -->

| Dataset | Distribution note | Metric | Result | Source / script |
|---------|-------------------|--------|--------|-----------------|
| <!-- e.g. Cora --> | | | _TODO_ | |
| | | | _TODO_ | |

## 7. See also

{see_also}
"""


def slug_to_family(slug: str) -> dict:
    for fam in FAMILIES:
        if fam["slug"] == slug:
            return fam
    raise KeyError(slug)


def build_root_index() -> str:
    rows = "\n".join(
        f"| {fam['title']} | [{fam['title']}]({fam['slug']}/index.md) |" for fam in FAMILIES
    )
    return ROOT_INDEX.format(family_rows=rows)


def build_family_index(fam: dict) -> str:
    algo_rows = "\n".join(
        f"| {title} | [{title}]({aslug}.md) |" for aslug, title, _ in fam["algorithms"]
    )
    compare_rows = "\n".join(
        f"| {title} | _TODO_ | _TODO_ | _TODO_ |" for _, title, _ in fam["algorithms"]
    )
    return FAMILY_INDEX.format(
        title=fam["title"],
        slug=fam["slug"],
        blurb=fam["blurb"],
        signature_label=fam["signature_label"],
        algo_rows=algo_rows,
        compare_rows=compare_rows,
    )


def build_algo_page(fam: dict, aslug: str, title: str, summary: str) -> str:
    related = ", ".join(fam.get("related_problems", []))
    see_also = [f"- [{fam['title']} overview](index.md)"]
    for other_slug, other_title, _ in fam["algorithms"]:
        if other_slug != aslug:
            see_also.append(f"- [{other_title}]({other_slug}.md)")
    for prob in fam.get("related_problems", []):
        see_also.append(
            f"- [Problem: {prob}](../../problem-space/{prob}/index.md)"
        )
    return ALGO_PAGE.format(
        title=title,
        family_slug=fam["slug"],
        summary=summary,
        related=related,
        signature_label=fam["signature_label"],
        see_also="\n".join(see_also),
    )


def write(path: Path, content: str, force: bool) -> str:
    if path.exists() and not force:
        return "skip"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return "write"


def print_nav() -> None:
    lines = ["  - Algorithms:", "      - algorithms/index.md"]
    for fam in FAMILIES:
        lines.append(f"      - {fam['title']}:")
        lines.append(f"          - Overview: algorithms/{fam['slug']}/index.md")
        for aslug, title, _ in fam["algorithms"]:
            lines.append(f"          - {title}: algorithms/{fam['slug']}/{aslug}.md")
    print("\n".join(lines))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--force", action="store_true", help="overwrite existing files")
    ap.add_argument("--print-nav", action="store_true", help="print mkdocs nav fragment and exit")
    args = ap.parse_args()

    if args.print_nav:
        print_nav()
        return 0

    counts = {"write": 0, "skip": 0}
    status = write(ALGO_ROOT / "index.md", build_root_index(), args.force)
    counts[status] += 1
    print(f"[{status}] algorithms/index.md")

    for fam in FAMILIES:
        fam_dir = ALGO_ROOT / fam["slug"]
        status = write(fam_dir / "index.md", build_family_index(fam), args.force)
        counts[status] += 1
        print(f"[{status}] algorithms/{fam['slug']}/index.md")
        for aslug, title, summary in fam["algorithms"]:
            page = build_algo_page(fam, aslug, title, summary)
            status = write(fam_dir / f"{aslug}.md", page, args.force)
            counts[status] += 1
            print(f"[{status}] algorithms/{fam['slug']}/{aslug}.md")

    print(f"\nDone: {counts['write']} written, {counts['skip']} skipped.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
