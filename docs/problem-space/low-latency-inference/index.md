---
title: Low-latency inference (problem space)
tags: [problem-space, latency]
problem_space: low-latency-inference
data_geometry: []
constraints: []
failure_modes: []
candidate_methods: []
roles:
  - ml-engineer
type: data-definition
summary: Online serving where p95/p99 latency dominates average throughput metrics.
evidence_links: []
---

# Low-latency inference

## Data-structure characteristics

- Online feature vectors, short sequences, small graphs, or single-frame inputs; **SLOs are expressed primarily in p95/p99 terms**.

## Engineering constraints

- CPU and GPU quotas, batching versus tail latency, cold starts, network RTT, plus caching and warm-up strategies.

## Suitable method families

- Linear models or shallow trees, distilled compact networks, and hybrid **rules plus retrieval**.

## Unsuitable method families

- Defaulting to a large-context LLM as the **sole** online inference path.

## Recurring failure patterns

- Dynamic batching and cold starts that trigger **p99 explosions** (see engineering notes on latency and batching).

## Practical heuristics

- Optimise **tail latency**, not averages alone; move heavy computation off the online critical path.

**Executable validation:** [benchmarks/latency-pipeline](https://github.com/KiventYip/MethodSpace/tree/main/benchmarks/latency-pipeline)

## See also

- [Low-latency constraints](constraints.md)  
- [Latency-constrained selection](../../decision-protocols/model-routing.md)  
- [Method selection & LLM triage](../../decision-protocols/method-selection.md)
