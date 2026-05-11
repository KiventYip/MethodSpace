---
title: Scientific simulation (problem space)
tags: [problem-space, simulation, scientific-ml]
problem_space: scientific-simulation
data_geometry: []
constraints: []
failure_modes: []
candidate_methods: []
roles:
  - ml-engineer
type: data-definition
summary: Fields, meshes, and PDE-style problems where physical consistency and conservation matter.
evidence_links: []
---

# Scientific simulation

## Data-structure characteristics

- Domains include fields, meshes, particles, or PDE initial–boundary value problems that require **physical consistency and conservation laws**.

## Engineering constraints

- Accuracy must be benchmarked against classical solvers; stability, verifiable baselines, and HPC budgets dominate planning.

## Suitable method families

- Classical numerical schemes; **PINNs and neural operators** when data and governing equations are jointly informative; hybrid solvers that learn corrective residuals.

## Unsuitable method families

- Purely data-driven black boxes extrapolating to novel boundary conditions **without** physical constraints.

## Recurring failure patterns

- Violating conservation or boundary conditions, producing **smooth yet physically wrong** solutions.

## Practical heuristics

- Place learned components where **identifiability** is plausible—for example, residual corrections around closed-form approximations.

## See also

- [PINN](candidate-methods.md#pinn)  
- [Neural operator](candidate-methods.md#neural-operator)  
- [Scientific ML selection](../../decision-protocols/scientific-ml-selection.md)
