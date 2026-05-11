---
title: Baseline-first principle
tags: [decision, classical-ml, deep-learning]
---

# When classical ML still beats deep learning in scientific work

## Classical ML often leads

- **Small sample sizes** with interpretable domain features (spectra, descriptors, process parameters).  
- You need **stable baselines with low variance** and a disciplined grouped cross-validation protocol.  
- Data exhibit **instrument, batch, or laboratory grouping**, so leakage must be tightly controlled.

## Why this pattern is common in science

Expensive labels make end-to-end representation learning **not always cost-effective**; encoding known structure into features routinely yields credible baselines faster than learning everything from raw pixels or waveforms.

## Where deep learning shines

- Raw high-dimensional sensing (microscopy, waveforms) once dataset scale grows.  
- Multi-task shared representations or self-supervised pre-training are feasible.

## Failure signals

Huge cross-validation variance, metrics that hinge on leakage, sensitivity to random seeds.

## Action items

1. Establish strong RF / XGBoost / SVM baselines.  
2. Demand evidence of **out-of-distribution or covariate-shift** gains from deep models, not training-set tricks.  
3. Combine with physics-informed or scientific ML constraints instead of naked parameter scaling.

## See also

- [SVM](../problem-space/small-data-learning/candidate-methods.md#svm)  
- [Small-data learning](../problem-space/small-data-learning/index.md)  
- [Overfitting on small scientific datasets](../problem-space/small-data-learning/failure-regions.md#small-scientific-overfitting)
