---
title: Small-data learning (problem space)
tags: [problem-space, small-data, scientific-ml]
problem_space: small-data-learning
data_geometry: []
constraints: []
failure_modes: []
candidate_methods: []
roles:
  - ml-engineer
type: data-definition
summary: Scarce labels, grouped sampling, and classical baselines that still dominate many deployments.
evidence_links: []
---

# Small-data learning

## Data-structure characteristics

- Labels are costly or constrained by physics and ethics; cohort sizes from tens to a few thousand are typical.  
- Representations are often **tabular with rich domain features** (descriptors, process parameters, spectra) or compact graphs.  
- Distributions frequently exhibit **device, batch, or laboratory grouping**, so IID assumptions rarely hold verbatim.

## Engineering constraints

- **Reproducible validation protocols** (grouped cross-validation, leave-one-group-out).  
- Sensitivity to deployment and maintenance cost; teams favour auditable, interpretable baselines.

## Suitable method families

- **Classical ML**: random forests, gradient-boosted trees (XGBoost), kernel SVMs, and related strong defaults.  
- **Compact deep models with heavy regularisation** when raw features are learnable and grouped validation is enforced.  
- **Scientific simulation**: PINNs and neural operators when governing equations and validation loops are explicit (see [scientific simulation](../scientific-simulation/index.md)).

## Unsuitable method families

- Large-parameter models trained end-to-end on tiny samples **without** pre-training or regularisation.  
- Elaborate self-bootstrapped data pipelines that lack label-quality controls.

## Recurring failure patterns

- Group leakage that inflates reported metrics—see [overfitting on small scientific datasets](failure-regions.md#small-scientific-overfitting).

## Practical heuristics

- Establish a **strong classical baseline** first, then justify whether deep models yield genuine gains under **covariate shift**; encoding domain knowledge in features routinely beats blindly scaling model capacity.

**Executable validation:** [examples/svm-small-scientific](https://github.com/KiventYip/MethodSpace/tree/main/examples/svm-small-scientific)

## See also

- [SVM](candidate-methods.md#svm)  
- [Related domains](related-domains.md)  
- [Method selection & LLM triage](../../decision-protocols/method-selection.md)  
- [Baseline-first principle](../../decision-protocols/baseline-first-principle.md)
