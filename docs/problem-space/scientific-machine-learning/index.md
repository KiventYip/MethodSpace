---
title: Scientific ML — problem specification
tags: [problem-space, scientific-ml, constraints]
problem_space: scientific-machine-learning
data_geometry: []
constraints: []
failure_modes: []
candidate_methods: []
roles:
  - ml-engineer
type: data-definition
summary: "Scientific ML — problem specification"
evidence_links: []
---

# Scientific ML — problem specification

**Scientific ML** here means learning problems **jointly constrained by domain structure** (equations, conservation laws, measurement geometry) **and data**. It is not “running sklearn in a lab notebook” as a generic label.

## Problem structure

- Labels and signals are expensive. Noise is structured. **Extrapolation** dominates risk over interpolation.  
- Problems often bundle **PDEs, operators, or inverse maps** with an experiment loop.  
- Metrics must align with physical quantities. A single AUC is rarely sufficient.

## Typical data regimes

- Tabular descriptors plus process parameters.  
- Fields on meshes or unstructured domains.  
- Sparse observations in coupled multiphysics settings.

## Coupling to deployment constraints

- **Auditability**: uncertainty and sensitivity often matter as much as point accuracy.  
- **Small data**: trees, kernels, and SVM-class baselines stay strong defaults. Deep models need explicit inductive bias.

## Method family interface (not selection detail)

| Often appropriate | Treat with care or exclude |
|-------------------|---------------------------|
| SVM, GP, tree ensembles as baselines | Black-box large models for out-of-distribution extrapolation without structure |
| PINNs, neural operators, constrained layers | Rigid symbolic coding that ignores measurement noise and boundary error |

Selection rules and trade-offs: [scientific ML selection](../../decision-protocols/scientific-ml-selection.md).

## Failure signatures

- Small-sample overfit and leakage: [overfitting with small data](../small-data-learning/failure-regions.md#overfitting-small-data).  
- Ill-conditioned training from wrong physics loss weights: [scientific ML selection](../../decision-protocols/scientific-ml-selection.md).

## See also

- [Scientific simulation](../scientific-simulation/index.md)  
- [Validation and closed-loop evidence](../../validation/index.md)  
- [PDE and operator-learning interface](../../scientific-ml/pde-and-operator-learning.md) · [Inverse problems](../../scientific-ml/inverse-problems.md)  
- [PINN (method page)](candidate-methods.md#pinn)
