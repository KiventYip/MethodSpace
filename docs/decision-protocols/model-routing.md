---
title: Model routing (latency & cost)
tags: [decision, latency, cost]
---

# Model routing (latency & cost)

## Latency-aware selection

- Capture **p95 / p99** targets, queries per second, and whether asynchronous work is allowed.  
- Prefer compact linear or tree models, distilled networks, and cache-friendly paths; offload heavy computation asynchronously.  
- Avoid serving the entire online load through a huge-context LLM without tail-latency telemetry.

**Executable validation:** [benchmarks/latency-pipeline](https://github.com/KiventYip/MethodSpace/tree/main/benchmarks/latency-pipeline)

## Cost-aware routing

- Route traffic across **small / medium / large** model tiers using difficulty, confidence, or task type.  
- Evaluation must track **quality, dollar cost, and tail latency** jointly.

**Executable validation:** [examples/llm-cost-routing-sim](https://github.com/KiventYip/MethodSpace/tree/main/examples/llm-cost-routing-sim)

## See also

- [Low-latency inference](../problem-space/low-latency-inference/index.md)  
- [Retrieval-intensive systems](../problem-space/retrieval-intensive-systems/index.md) (cost-aware RAG and reranking patterns)  
- [Method selection & LLM triage](method-selection.md)
