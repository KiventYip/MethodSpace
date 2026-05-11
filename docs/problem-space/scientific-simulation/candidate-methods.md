---
title: Candidate methods (scientific simulation)
problem_space: scientific-simulation
roles:
  - ml-engineer
type: method-analysis
summary: Classical solvers with learned residual corrections, PINNs, and neural operators for physically consistent learning.
evidence_links: []
---

# Candidate methods

This page collects **physics-aware learned components** that sit beside classical simulators. Use it together with [Scientific ML selection](../../decision-protocols/scientific-ml-selection.md) and the [scientific simulation overview](index.md).

## Neural operator {#neural-operator}

### Core idea

Learn a mapping between **function spaces** (for example, from a parameter field to a solution operator) so that a family of PDEs or boundary conditions shares one model, instead of fitting a single instance in isolation.

### Inductive bias

- Exploits **discretisation invariance** or structured kernels (depending on the architecture) to approximate operators rather than single meshes.

### When it helps

Multi-instance PDEs, design-space exploration, and amortised surrogate models that must be checked against a verification loop.

### When it does not help

One-off solves where classical methods are already fast, or regimes where training data **do not cover** the operational domain of the operator.

### Cost and scalability

Generating paired simulation data is expensive; inference can still be cheaper than many classical iterations once amortised.

### Interpretability

Weak; rely on error analysis against trusted solvers.

### Failure modes

Out-of-distribution parameters can yield physically unacceptable solutions.

### Compared with PINNs

Operator learning stresses **families** of problems; PINNs stress **hard constraints on a single instance**.

!!! warning "When NOT"

    Do not treat neural operators as universal PDE black boxes when the training family does not span the deployment regime.

## PINN {#pinn}

### Core idea

Physics-informed neural networks fold **PDE residuals and boundary conditions** into a differentiable loss alongside any sparse observations, and optimise a network that approximates the field.

### Inductive bias

- Encodes **soft physics consistency** when the governing equations are known but data are sparse.

### When it helps

Parameter identification, partially observed field reconstruction, and inverse-style problems—provided the problem is reasonably well posed and normalised.

### When it does not help

When the governing equations are uncertain, or when long-horizon chaotic dynamics must be trusted without additional anchors.

### Cost and scalability

Residual sampling and automatic differentiation over large space–time volumes are costly; hybrids with classical solvers are common.

### Interpretability

Physics terms can be inspected; the neural component remains a black box.

### Failure modes

Ill-conditioned optimisation, imbalanced loss weights, and solutions that look smooth yet violate physics.

### Compared with neural operators

PINNs emphasise **single-problem constraints**; neural operators emphasise **family-level amortisation**.

!!! warning "When NOT"

    If the PDE form is unreliable or boundary and initial data are missing, do not expect a PINN to repair the specification.

## See also

- [Overview](index.md)  
- [Failure regions](failure-regions.md)  
- [Constraints](constraints.md)  
- [Scientific ML selection](../../decision-protocols/scientific-ml-selection.md)
