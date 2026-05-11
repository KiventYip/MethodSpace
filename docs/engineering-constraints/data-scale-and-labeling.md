---
title: Data scale & labelling
tags: [engineering, data]
---

# Data scale & labelling

## Vocabulary

- Label cost, noise, and grouped structure (instrument, batch, user cohorts).  
- Train/serve **feature contracts** plus drift monitoring.

## Implications for method selection

- Scarce labels favour classical ML and heavily regularised compact models; abundant, clean data unlocks large deep networks.  
- Leakage and flawed cross-validation protocols remain the dominant sources of **illusory gains**.

## Detection

Grouped cross-validation, leave-one-group-out, drift detectors, label-quality spot checks.

## Mitigation

Active learning, weak supervision, stratified sampling, versioned feature stores.

## See also

- [Small-data learning](../problem-space/small-data-learning/index.md)  
- [Overfitting on small scientific datasets](../problem-space/small-data-learning/failure-regions.md#small-scientific-overfitting)  
- [Observability & evaluation](observability-and-evaluation.md)
