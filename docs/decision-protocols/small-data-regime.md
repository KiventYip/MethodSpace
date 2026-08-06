---
title: Model selection under small-data regimes
tags: [decision, small-data]
---

# Model selection under small-data regimes

## Inputs

Sample counts, interpretability of features, label noise, and whether grouped structure exists.

## Candidate families

Run controlled comparisons among **tree ensembles**, **SVM / linear models**, and shallow regularised networks; on graphs, prefer shallow GNNs first.

## Eliminate

End-to-end huge models on minuscule high-dimensional raw inputs; claims of generalisation **without** grouped cross-validation.

**Executable validation:** [examples/svm-small-scientific](https://github.com/KiventYip/MethodSpace/tree/main/examples/svm-small-scientific)

## See also

- [Small-data learning](../problem-space/small-data-learning/index.md)  
- [XGBoost](../problem-space/small-data-learning/candidate-methods.md#xgboost)  
- [Overfitting on small scientific datasets](../problem-space/small-data-learning/failure-regions.md#small-scientific-overfitting)
