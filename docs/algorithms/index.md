---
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
| Classical machine learning | [Classical machine learning](classical/index.md) |
| Deep learning | [Deep learning](deep-learning/index.md) |
| Graph neural networks | [Graph neural networks](graph-neural-networks/index.md) |
| Unsupervised & representation learning | [Unsupervised & representation learning](unsupervised/index.md) |
| Reinforcement learning | [Reinforcement learning](reinforcement-learning/index.md) |

## See also

- [Problem space (task-first view)](../problem-space/index.md)
- [Decision protocols](../decision-protocols/index.md)
- [Evidence hub](../evidence/index.md)
