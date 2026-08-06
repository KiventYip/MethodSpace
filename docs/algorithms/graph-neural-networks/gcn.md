---
title: Graph convolutional network (GCN)
algorithm_family: graph-neural-networks
status: draft
roles:
  - ml-engineer
type: method-analysis
summary: "Symmetric-normalised neighbour averaging; a spectral-motivated smoother."
related_problems: [graph-structured-data]
datasets: []
---

# Graph convolutional network (GCN)

> **Status:** draft — fill the `<!-- TODO -->` sections, then promote `status`.

Symmetric-normalised neighbour averaging; a spectral-motivated smoother.

## 1. Mathematical formulation

<!-- TODO: objective / update rule / key equations and complexity.
     State inputs, outputs, and the optimisation being solved. -->

## 2. Inductive bias & assumptions

<!-- TODO: what structural priors does this method encode, and what must hold
     for those priors to be correct? -->

## 3. When it fits — graph distribution signatures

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

- [Graph neural networks overview](index.md)
- [Graph attention network (GAT)](gat.md)
- [GraphSAGE](graphsage.md)
- [Graph isomorphism network (GIN)](gin.md)
- [Problem: graph-structured-data](../../problem-space/graph-structured-data/index.md)
