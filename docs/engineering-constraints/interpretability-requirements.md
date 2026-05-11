---
title: Interpretability requirements
tags: [constraints, interpretability, compliance]
---

# Interpretability requirements

## Definition

Business, regulatory, or scientific peer review expects **articulated rationales**—feature attributions, sensitivities, counterfactual boundaries—not only black-box accuracy.

## Implications for method selection

- Tabular IID settings: **linear models, shallow trees, rule-plus-linear stacks, and GAMs** are easier to narrate; forests and boosters expose global/local importances but remain biased estimators.  
- Deep models demand **independent probes, calibration, and error analysis**; attention heatmaps are **not** causal explanations.

## Detection & quantification

- Predefine interpretability deliverables (global coefficients, ICE/PDP plots, SHAP budgets, stability tests).  
- Retrain with multiple seeds and check whether explanations align directionally.

## Cross-links to problem spaces

- [Uncertainty-aware systems](../problem-space/uncertainty-aware-learning/index.md)  
- [Scientific machine learning](../problem-space/scientific-machine-learning/index.md)

## Common anti-patterns

- Treating attention maps as the sole compliance artefact.  
- Over-reading single-feature importances in high-dimensional sparse regimes.

## See also

- [Observability & evaluation](observability-and-evaluation.md)  
- [Failure: overfitting on small scientific datasets](../problem-space/small-data-learning/failure-regions.md#small-scientific-overfitting)
