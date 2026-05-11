---
title: Materials science
tags: [domain, materials]
---

# Method trade-offs in materials science

## Problem structure

Small samples, costly experiments, rich descriptors with entrenched physics intuition; graphs and crystal structures appear routinely.

## Method hints

- Tabular descriptors: **XGBoost, random forests, and SVMs** often remain formidable baselines.  
- Structure-sensitive targets: pair **GNNs or equivariant networks** with classical symmetry-aware descriptors.

## Failure modes

Leakage, overfitting, and GNN over-smoothing—see the linked failure notes.

## See also

- [Small-data learning](../problem-space/small-data-learning/index.md)  
- [SVM](../problem-space/small-data-learning/candidate-methods.md#svm)  
- [GNN](../problem-space/graph-structured-data/candidate-methods.md#gnn)
