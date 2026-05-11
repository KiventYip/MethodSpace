---
title: Accuracy & quality targets
tags: [constraints, accuracy, quality]
---

# Accuracy & quality targets

## Definition

Under a **fixed dataset and evaluation protocol**, the business demands proximity to strong baselines or state-of-the-art numbers—often **in tension** with cost, latency, and interpretability.

## Implications for method selection

- Tabular IID: **gradient-boosted trees** frequently anchor peak performance; they still demand systematic tuning and cross-validation.  
- Perception and unstructured media: **high-capacity deep nets with augmentation and regularisation**; expect trade-offs in interpretability and compute.

## Detection & quantification

- Declare **primary vs secondary metrics** (e.g. AUC plus calibration plus fairness constraints).  
- Report confidence intervals and variance across random seeds instead of a single lucky split.

## Cross-links to problem spaces

- [Multimodal learning](../problem-space/multimodal-learning/index.md)  
- [Retrieval-intensive systems](../problem-space/retrieval-intensive-systems/index.md)

## Common anti-patterns

- Chasing +0.1% accuracy while multiplying inference cost tenfold without revisiting SLAs.  
- Treating in-distribution accuracy as a deployment guarantee under covariate shift.

## See also

- [Data scale & labelling](data-scale-and-labeling.md)  
- [Decision: small-data regime](../decision-protocols/small-data-regime.md)
