---
title: Candidate methods
problem_space: scientific-machine-learning
roles:
  - ml-engineer
type: method-analysis
summary: "Consolidated candidate methods for the scientific-machine-learning problem family."
evidence_links: []
---

# Candidate methods

## Neural operator

### Core idea

Learn a **mapping between function spaces** (e.g., from a parameter field to a solution operator) that generalizes across a family of PDEs and boundary conditions, rather than fitting a single instance.

### Inductive bias

- Exploit **discretization invariance or Fourier/integral-kernel** structure (architecture-dependent) to approximate the operator.

### When it fits

Multi-instance PDEs, parameterized design-space exploration, surrogate acceleration **with a verification loop**.

### When it does not

Single-instance solves where classical methods are already extremely fast; extrapolation fails when data do not cover the operator’s domain of definition.

### Compute / scalability

Generating training data (simulation) is expensive; inference can be faster than classical iterative solvers in some regimes.

### Interpretability

Weak; rely on error analysis against ground truth or trusted solvers.

### Deployment constraints

Monitor whether inputs stay within the trained family’s distribution.

### Failure modes

Out-of-family parameters can yield physically unacceptable solutions.

### Compared to alternatives

Versus **PINNs**: operator learning emphasizes **families**; PINNs emphasize **single-problem hard-constraint optimization**.

!!! warning "When NOT"

    Do not treat neural operators as a universal PDE black-box solver when the training family does not cover your use case.

### See also

- [PINN](#pinn)  
- [PDE and operator learning](../../scientific-ml/pde-and-operator-learning.md)  
- [Scientific simulation](../scientific-simulation/index.md)

## PINN

### Core idea

Use **PDE residuals and boundary conditions** as differentiable losses, jointly optimized with any data losses, to train a neural approximation of the solution.

### Inductive bias

- Explicit **physics-consistency** soft constraints; suited when the governing equations are known and data are sparse.

### When it fits

Inverse problems for initial values, parameter identification, field reconstruction from partial observations (when the problem is well posed and normalization is sound).

### When it does not

Unknown or misspecified equations; long-horizon prediction in chaotic systems; extrapolation with **no** data anchors beyond the PINN loss.

### Compute / scalability

Autodifferentiation and residual sampling over high-dimensional space–time are costly; hybrid pipelines with classical solvers are common.

### Interpretability

Physics terms can be inspected; the network remains a black box.

### Deployment constraints

Tie to numerical validation workflows; version PDE coefficients and units.

### Failure modes

Ill-conditioned optimization and loss weighting can yield “network fits but physics does not,” or the opposite.

### Compared to alternatives

Versus **neural operators**: PINNs target **single-problem** solves; operator learning targets **family** mappings.

!!! warning "When NOT"

    Do not expect PINNs to fix unreliable PDE specifications or missing boundary/initial data.

### See also

- [Neural operator](#neural-operator)  
- [Scientific simulation](../scientific-simulation/index.md)  
- [Scientific ML selection](../../decision-protocols/scientific-ml-selection.md)
