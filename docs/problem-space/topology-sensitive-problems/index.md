---
title: Topology-sensitive problems (problem space)
tags: [problem-space, topology, geometry]
problem_space: topology-sensitive-problems
data_geometry: []
constraints: []
failure_modes: []
candidate_methods: []
roles:
  - ml-engineer
type: data-definition
summary: Predictions hinge on cycles, connectivity, symmetry, or geometry—not scalar summaries alone.
evidence_links: []
---

# Topology-sensitive problems

## Data-structure characteristics

- Predictions depend on **cycles, connectivity, symmetry, and geometry** rather than on marginal statistics alone.

## Engineering constraints

- Equivariant / symmetry priors and numerically stable implementations; evaluation suites must stress **structural perturbations**.

## Suitable method families

- GNNs and geometric networks; classical descriptors paired with tree models often remain **strong baselines** when data are scarce.

## Unsuitable method families

- Arbitrary serialisations that break symmetry, coupled with a generic Transformer **without** structural priors.

## Recurring failure patterns

- GNN over-smoothing erodes structural signal—see [GNN over-smoothing](../graph-structured-data/failure-regions.md#gnn-over-smoothing).

## Practical heuristics

- Apply **structural stress tests** (edge drops, symmetric copies) to verify the model genuinely exploits topology.

## See also

- [GNN](../graph-structured-data/candidate-methods.md#gnn)  
- [Graph-structured data](../graph-structured-data/index.md)  
- [Scientific simulation](../scientific-simulation/index.md)
