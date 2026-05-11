---
title: Scientific ML selection
tags: [decision, scientific-ml]
---

# Scientific ML selection

## When PINNs help

Governing equations are trustworthy, boundary and initial data are available, and you need soft physics constraints inside a per-instance solver.

## When neural operators help

You must approximate families of PDE parameters quickly, simulations generate abundant training pairs, and coverage spans the operational domain.

## When classical inversion / numerics win

Certificate-grade accuracy is mandatory, the problem is severely ill-conditioned, or data cannot yet constrain a learned component.

## See also

- [PINN](../problem-space/scientific-simulation/candidate-methods.md#pinn)  
- [Neural operator](../problem-space/scientific-simulation/candidate-methods.md#neural-operator)  
- [Scientific simulation](../problem-space/scientific-simulation/index.md)
