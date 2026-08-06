---
title: Graph-structured data (problem space)
tags: [problem-space, graphs]
problem_space: graph-structured-data
data_geometry: []
constraints: []
failure_modes: []
candidate_methods: []
roles:
  - ml-engineer
type: data-definition
summary: Relational predictions on molecular graphs, knowledge-graph neighbourhoods, and social networks.
evidence_links: []
---

# Graph-structured data

## Data-structure characteristics

- Entities are nodes and interactions are edges; targets typically depend on local motifs or neighbourhood statistics.  
- Molecular graphs, knowledge-graph subgraphs, and social networks exemplify **unordered sets with explicit relations**.

For symmetry and locality priors, see [Invariances & representation](invariances.md).

## Engineering constraints

- Variable-size graph batching, neighbour sampling, GPU memory, and robustness of the graph-construction pipeline.

## Suitable method families

- **GNNs** and their geometric / equivariant extensions; **tree models paired with hand-crafted graph features** can remain formidable baselines.

## Unsuitable method families

- Arbitrary linearisations that discard relational priors (unless the task is genuinely sequential and ordering is meaningful).  
- Deep GNN stacks when graph construction is noisy and cannot be governed.

## Recurring failure patterns

- Over-smoothing and representation collapse—see [GNN over-smoothing](failure-regions.md#gnn-over-smoothing).

## Practical heuristics

- Validate **graph construction first**; shallow GNNs with regularisation often outperform indiscriminately deep stacks.

**Executable validation:** [examples/gnn-molecular-property](https://github.com/KiventYip/MethodSpace/tree/main/examples/gnn-molecular-property)

## See also

- [GNN](candidate-methods.md#gnn)  
- [Invariances & symmetry](invariances.md)  
- [Failure case: GNN over-smoothing](failure-regions.md#gnn-over-smoothing)
