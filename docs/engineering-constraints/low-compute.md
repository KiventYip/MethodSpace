---
title: Low-compute constraints
tags: [constraints, compute, edge]
---

# Low-compute constraints

## Definition

Training or deployment runs **primarily on CPUs, with no GPU or very small VRAM, and tight batch sizes**, while long offline training runs are unacceptable.

## Implications for method selection

- Prefer **convex or near-convex** classical models, shallow ensembles, and linear models with disciplined feature engineering.  
- Deep models demand tight control over parameter count, depth, and sequence length; large Transformer pre-training is **not** the default option.

## Detection & quantification

- Measure **wall-clock** training time, inference p99 latency, and peak resident memory.  
- Compare candidates under a fixed budget (maximum epochs, tree budget) instead of open-ended tuning.

## Cross-links to problem spaces

- [Small-data learning](../problem-space/small-data-learning/index.md)  
- [Low-latency inference](../problem-space/low-latency-inference/index.md)

## Common anti-patterns

- Stacking huge models on small tabular problems “because the run completes”.  
- Ignoring on-device inference limits while training only on large offline machines.

## See also

- [GPU memory & throughput](gpu-memory-and-throughput.md)  
- [Decision: classical vs deep learning](../decision-protocols/baseline-first-principle.md)
