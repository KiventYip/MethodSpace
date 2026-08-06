---
title: Failure regions
problem_space: small-data-learning
roles:
  - ml-engineer
type: method-analysis
summary: "Consolidated failure regions for the small-data-learning problem family."
evidence_links: []
---

# Failure regions

## Clustering Instability

# Clustering instability

## Root causes

- **K-means**: random initialisation, non-spherical clusters, inconsistent scaling, incorrect choice of K.  
- **Hierarchical clustering**: chaining effects; distance metric or linkage criterion mismatch.  
- **DBSCAN**: sensitivity of density hyperparameters `eps` / `min_samples`, and highly uneven cluster densities.

## When it surfaces

- High-dimensional sparse inputs, heavy noise, or clusters with extreme imbalance in size or density.  
- Distance spaces without domain semantics (raw one-hot encodings or incorrect scaling).

## How to detect

- Rerun clustering many times and compare **variance of ARI/NMI** or assignment-matching cost.  
- Cluster assignments change sharply under small perturbations to the data.

## Mitigation

- Apply consistent **feature scaling**; dimensionality reduction (e.g. PCA) before clustering, with explicit acknowledgement of information loss.  
- Use **stability selection, spectral clustering, or mixture models** that encode shape more explicitly.  
- For DBSCAN: grid-search `eps` together with k-distance plots.

## Alternatives

- With weak labels, move to **semi-supervised** learning or **discriminative representations + K-means**.  
- For runnable baselines: follow [`CONTRIBUTING.md`](https://github.com/KiventYip/MethodSpace/blob/main/CONTRIBUTING.md) to add clustering-stability experiments under `examples/`; this repository currently emphasises documentation and checklists.

## Related method pages

- [K-means](candidate-methods.md#k-means), [DBSCAN](candidate-methods.md#dbscan)

## See also

- [Hierarchical clustering](candidate-methods.md#hierarchical-clustering)  
- [Small-data learning](../index.md)

## Overfitting Small Data

# Overfitting on small data (cross-method)

## Root causes

Parameter capacity or the hypothesis space is too large relative to the **effective sample size**; leakage in validation design; repeated tuning implicitly inflates effective degrees of freedom.

## When it surfaces

- Scientific or industrial tabular settings with high feature dimensionality and hundreds to a few thousand samples.  
- Deep models trained end-to-end without pretraining or strong regularisation.  
- Iterating “improvements” on the same hold-out split.

## How to detect

- Training and validation curves diverge; cross-validation shows high variance across folds.  
- Permuted-label tests: if the model still fits, there is likely leakage or excess capacity.

## Mitigation

- Simpler models (linear, shallow trees, strongly regularised SVMs); feature selection and domain-informed dimensionality reduction.  
- Early stopping, weight decay, label smoothing; Bayesian or ensemble-based uncertainty.  
- Freeze a backbone and fine-tune a small head rather than full-scale end-to-end fitting of a large model.

## Alternatives

- Anchor on a **strong, interpretable baseline**, then argue whether gains from a complex model justify the risk: see [Baseline-first principle](../../decision-protocols/baseline-first-principle.md).

## Related method pages

- [MLP](candidate-methods.md#mlp), [Transformer family](../long-context-reasoning/candidate-methods.md#transformer), [Gradient boosting](candidate-methods.md#gradient-boosting)

## See also

- [Small-data learning](../index.md)  
- [Overfitting on small scientific datasets](#small-scientific-overfitting)

## Small Scientific Overfitting

# Overfitting on small scientific datasets

## Root causes

- High-dimensional features paired with small sample sizes; **group leakage** (e.g. labels leaking across batches or instruments).  
- Excessive tuning and multiple hypothesis testing.

## When it surfaces

Incorrect cross-validation protocols, features that contain future information, and model complexity that is too high for the effective sample size.

## How to detect

Large gaps between grouped CV and leave-one-out performance, models that still “learn” under label permutation, and abnormal learning curves.

## Mitigation

Regularisation, dimensionality reduction, simpler models, a locked-off evaluation set, and preregistered analysis plans.

## Alternatives

Strong classical ML baselines, ensembles, and more controllable families such as Bayesian linear models.

**Runnable check**: [examples/svm-small-scientific](https://github.com/KiventYip/MethodSpace/tree/main/examples/svm-small-scientific)

## Related method pages

- [SVM](candidate-methods.md#svm)

## See also

- [Small-data learning](../index.md)  
- [Classical vs deep learning](../../decision-protocols/baseline-first-principle.md)

