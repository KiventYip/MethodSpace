---
title: Candidate methods
problem_space: low-latency-inference
roles:
  - ml-engineer
type: method-analysis
summary: "Consolidated candidate methods for the low-latency-inference problem family."
evidence_links: []
---

# Candidate methods

## Cnn

# Convolutional neural networks (CNNs)

### Problem structure

- Inputs exhibit **local stationarity** and **translation equivariance or invariance** that can be exploited spatially: images, video frames, spectrograms, and some grid-like fields.  
- Hierarchical composition from edges and textures toward parts and semantics.  
- Fits classification, detection, segmentation, and decoder-backed generation.

### Data structure

- Tensors shaped as `N×C×H×W` (or spatio-temporal variants); channel semantics simplify architecture choices.  
- Resolution, downsampling, and receptive fields must be co-designed; small samples need augmentation or pre-training.  
- **Pure tabular rows** without spatial neighbourhoods are an awkward fit unless you deliberately embed features into a pseudo-image with a documented rationale.

### Engineering constraints

| Axis | Notes |
|------|------|
| Data volume | Training from scratch usually needs moderate data; ImageNet-style pre-training is common |
| Compute | GPU-friendly; mobile paths need pruning, quantisation, or NAS |
| Latency | Often better than Transformers at matched expressivity, subject to depth and resolution |
| Interpretability | Grad-CAM-style tools are **heuristic**, not causal proofs |

### When they help

Primary perception stacks for imaging and video, and scientific imaging when **spatial priors** hold. CNNs routinely beat unstructured MLPs when local structure matters.

### When they do not help

!!! warning "When NOT"

    - **No spatial topology** in IID tabular features (prefer trees or linear models).  
    - Very long sequences where **global pairwise mixing** and huge data favour Transformer families.  
    - Tiny datasets without pre-training or strong augmentation (overfitting risk).

### Failure modes

Texture bias under distribution shift, adversarial patches, **small-data overfitting**, lost small objects after aggressive downsampling, and threshold errors under class imbalance. Misusing CNNs when [MLP](../small-data-learning/candidate-methods.md#mlp) baselines suffice hides their advantage.

### Inductive bias

**Local connectivity with weight sharing** assumes informative patterns repeat locally. Pooling stacks introduce **hierarchical translation invariance**; rotation and scale need augmentation or multi-scale design.

### Engineering trade-offs

| Gain | Cost |
|------|------|
| Often more data-efficient than fully connected stacks | Requires GPU capacity and augmentation engineering |
| Serving latency often beats similarly expressive Transformers | Large architecture search and tuning surface |

**Runnable check:** [examples/cnn_vs_mlp_image](https://github.com/KiventYip/MethodSpace/tree/main/examples/cnn_vs_mlp_image)

## See also

- [Multimodal learning](../multimodal-learning/index.md)  
- [Scientific simulation constraints](../scientific-simulation/constraints.md) (large training runs)  
- [GNN](../graph-structured-data/candidate-methods.md#gnn) (non-grid graphs)

