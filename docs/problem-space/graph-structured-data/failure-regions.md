---
title: Failure regions
problem_space: graph-structured-data
roles:
  - ml-engineer
type: method-analysis
summary: "Consolidated failure regions for the graph-structured-data problem family."
evidence_links: []
---

# Failure regions

## Gnn Over Smoothing

# GNN over-smoothing and representation collapse

## Root causes

Repeated message passing makes node representations increasingly similar, **reducing discriminability**; depth is misaligned with graph diameter or sparsity.

## When it surfaces

Blindly deep stacks, absence of residual or skip connections, and tasks that require fine-grained local structure.

## How to detect

Training or validation metrics rise then collapse; falling **effective rank** of node embeddings; variance across hops trending toward zero.

## Mitigation

Limit depth, add residuals, use more expressive message functions, subgraph pooling, rewiring, or spectral approaches where appropriate.

## Alternatives

Shallow GNNs paired with hand-crafted descriptors and tree models, or specialised architectures that encode geometry or symmetry priors.

**Runnable check**: [examples/gnn-molecular-property](https://github.com/KiventYip/MethodSpace/tree/main/examples/gnn-molecular-property)

## Related method pages

- [GNN](candidate-methods.md#gnn)

## See also

- [Graph-structured data](../index.md)  
- [Invariances & symmetry](invariances.md)

