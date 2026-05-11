---
title: Inverse problems — ill-posedness and measurement interface
tags: [scientific-ml, inverse]
---

# Inverse problems — ill-posedness and measurement interface

Inverse maps are usually **ill-posed**. You need regularization, priors, and explicit uncertainty treatment. Learning can sit in the forward block, the inverse block, or both, but it must stay **consistent with the measurement model**.

## Identifiability and measurement model

- Noise and forward-model error enter the likelihood. Skipping them invalidates uncertainty claims.  
- Learned maps do not remove the need for identifiability checks when data are scarce.

## See also

- [Validation and closed-loop evidence](../validation/index.md)  
- [Uncertainty-aware systems../uncertainty-aware-learning/index.md)  
- [PINN](../problem-space/scientific-machine-learning/candidate-methods.md#pinn)  
- [Observability and evaluation](../engineering-constraints/observability-and-evaluation.md)
