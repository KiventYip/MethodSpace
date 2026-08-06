---
title: Candidate methods
problem_space: graph-structured-data
roles:
  - ml-engineer
type: method-analysis
summary: "Consolidated candidate methods for the graph-structured-data problem family."
evidence_links: []
---

# Candidate methods

## Gnn

# Graph neural networks (GNNs)

### Core idea

Iterative **message passing** over neighbourhoods aggregates information while respecting (approximate) graph isomorphism: node order should not matter.

### Inductive bias

- **Locality and permutation equivariance** with explicit use of **edge relations**.  
- Injects topological priors for molecular graphs, materials graphs, and knowledge subgraphs, often combined with equivariant extensions.

### When they help

Native graph prediction, substructure-sensitive targets, and scientific data where symmetry-aware variants are justified.

### When they struggle

Very dense graphs with small diameter (message passing saturates) and regimes where **graph construction noise** dominates the signal.

### Cost and scalability

Large graphs need sampling, minibatching, and sometimes distributed training; engineering complexity is higher than for tabular baselines.

### Interpretability

Subgraph attribution and sensitivity analyses are possible, yet intuition is weaker than for linear models.

### Operational constraints

You need a stable graph-building pipeline; upstream rule changes shift the input distribution.

### Failure modes

**Over-smoothing / representation collapse**—deep stacks make node states overly similar. See [GNN over-smoothing](failure-regions.md#gnn-over-smoothing).

### Compared with Transformers on serialized graphs

GNNs keep explicit relational structure and are often more parameter-efficient on true graph inputs. Transformers on arbitrary node orderings can distort distance and ordering unless the encoding is carefully designed.

!!! warning "When NOT"

    When the task is essentially IID tabular learning, or when graphs are unreliable post-hoc artefacts, do not reach for a heavy GNN first.

**Runnable check:** [examples/gnn-molecular-property](https://github.com/KiventYip/MethodSpace/tree/main/examples/gnn-molecular-property)

## See also

- [Graph-structured data overview](index.md)  
- [GNN over-smoothing](failure-regions.md#gnn-over-smoothing)  
- [Invariances & symmetry](invariances.md)

