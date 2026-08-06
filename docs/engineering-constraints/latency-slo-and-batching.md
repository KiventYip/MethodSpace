---
title: Latency SLOs & batching
tags: [engineering, latency]
---

# Latency SLOs & batching

## Vocabulary

- **p50 / p95 / p99** couple with cold starts, queuing, and dynamic batching policies.  
- “Fast on average” does **not** imply an SLO is met.

## Implications for method selection

- Online paths favour compact models and caching; heavy models move to asynchronous workers.  
- See [low-latency inference](../problem-space/low-latency-inference/index.md).

## Detection

Distributed tracing, quantile dashboards, and structured load tests.

## Mitigation

Warm-up pools, rate limiting, fast/slow path separation, and hard caps on batching heuristics.

**Executable validation:** [benchmarks/latency-pipeline](https://github.com/KiventYip/MethodSpace/tree/main/benchmarks/latency-pipeline)

## See also

- [Latency-constrained selection](../decision-protocols/model-routing.md)  
- [When not to use LLMs](../llm-systems/when-not-to-use-llms.md)  
- [GPU memory & throughput](gpu-memory-and-throughput.md)
