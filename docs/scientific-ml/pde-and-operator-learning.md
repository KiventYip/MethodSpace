---
title: PDE and operator-learning problems — representation interface
tags: [scientific-ml, pde]
---

# PDE and operator-learning problems — representation interface

This page sits in **problem space**: it states what you must fix before picking PINNs, neural operators, or hybrids. **Algorithm detail** lives on [PINN](../problem-space/scientific-machine-learning/candidate-methods.md#pinn) and [neural operator](../problem-space/scientific-machine-learning/candidate-methods.md#neural-operator) method pages.

## Representation commitments

Fix the governing equations, boundary conditions, units, and **validation references** (analytical cases, fine-grid baselines) before training. Without that closure, loss weighting and generalization claims are not testable.

## Route choice (problem-level, not training recipe)

- **Single-instance PINN** when one geometry and parameter set dominate and data are sparse.  
- **Neural operator families** when you must amortize over a distribution of geometries or coefficients.  
- **Hybrid with classical solvers** when learning a residual or correction term improves stability versus pure learned dynamics.

## Failure modes

- Ill-conditioned optimization from loss imbalance.  
- Weight collapse when physics and data terms fight.  
- Out-of-distribution parameters relative to the operator family used at train time.

## See also

- [Validation and closed-loop evidence](../validation/index.md)  
- [PINN](../problem-space/scientific-machine-learning/candidate-methods.md#pinn)  
- [Neural operator](../problem-space/scientific-machine-learning/candidate-methods.md#neural-operator)  
- [Scientific ML selection](../decision-protocols/scientific-ml-selection.md)
