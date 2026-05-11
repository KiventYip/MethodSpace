---
title: GPU memory & throughput
tags: [engineering, gpu]
---

# GPU memory & throughput

## Vocabulary

- **Peak VRAM** — jointly determined by weights, activation checkpointing, batch size, and sequence length.  
- **Throughput vs latency** — large batches raise throughput but can damage tail latency.

## Implications for method selection

- Large models and giant graph workloads routinely hit memory ceilings; tree models on tabular data often train comfortably on CPUs.  
- Serving paths benefit from distillation, quantisation, and deliberate KV-cache management.

## Detection

Profilers, CUDA OOM traces, and per-step latency distributions.

## Mitigation

Gradient checkpointing, ZeRO-style sharding, smaller batches, fused kernels, heterogeneous pipelines.

## See also

- [Transformer](../problem-space/sequential-modeling/candidate-methods.md#transformer)  
- [Latency SLOs & batching](latency-slo-and-batching.md)  
- [Small-data regime](../decision-protocols/small-data-regime.md)
