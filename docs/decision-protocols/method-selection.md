---
title: Method selection & LLM triage
tags: [decision, llm, baselines]
---

# Method selection & LLM triage

## When LLMs are unnecessary (quick triage)

- The answer is uniquely determined by **SQL or deterministic rules**.  
- Failure is costly and you lack **citations plus an evaluation harness**.  
- Latency or cost SLOs are incompatible with current traffic.

**Credible alternatives:** retrieval plus reranking plus a compact classifier; workflow engines; specialised numerical solvers.

See also [Long-context reasoning](../problem-space/long-context-reasoning/index.md) for when generative stacks are misaligned with the task, and [Method selection](method-selection.md#when-llms-are-unnecessary-quick-triage) above for triage rules.

---

# Baseline method atlas (v0.1)

This section maps **problem structure × data structure × engineering constraints** onto baseline families worth considering first. It is an **elimination aid**, not a leaderboard.

## 1. Start from data structure

| Data regime | Baseline families to prioritise | Treat with care or exclude |
|-------------|--------------------------------|----------------------------|
| Small-to-medium tabular tables | Linear models, SVM, kNN (low dimensions), tree ensembles | Huge Transformers end-to-end |
| Large tabular tables | Gradient boosting, (well-tuned) deep tabular models | Unregularised giant MLPs |
| Images / spatial grids | CNNs | Flattened MLPs as the primary model |
| Token sequences | Transformers when data are ample; RNN / 1D-CNN when resources are tight | Naive Bayes except as a coarse bag-of-words baseline |
| Unsupervised exploration | PCA, then if needed k-means / DBSCAN / autoencoders | k-means on high-dimensional raw inputs without scaling |

## 2. Layer in engineering constraints

| Hard constraint | Bias |
|-----------------|------|
| **Low compute** (training budget) | Linear models, naive Bayes, shallow trees, compact-kernel SVMs — see [small-data constraints](../problem-space/small-data-learning/constraints.md) |
| **Low latency** (serving path) | Linear models, shallow ensembles, small CNNs; avoid large autoregressive Transformers on the hot path — see [low-latency constraints](../problem-space/low-latency-inference/constraints.md) |
| **High interpretability** | Linear models, shallow trees, case-based kNN — see [constraint trade-offs](constraint-tradeoffs.md) |
| **High accuracy / peak quality (tabular)** | Gradient-boosted tree families — see [evidence benchmarks](../evidence/benchmarks.md) |
| **Large-scale training** | Distributed Transformer or CNN stacks — see [scientific simulation constraints](../problem-space/scientific-simulation/constraints.md) |

## 3. Failure-mode cheat sheet

- Small-data deep nets: [overfitting on small data](../problem-space/small-data-learning/failure-regions.md#overfitting-small-data)  
- RNNs: [gradient collapse](failure-analysis.md#rnn-gradient-collapse)  
- Clustering: [instability](../problem-space/small-data-learning/failure-regions.md#clustering-instability)  
- Transformers: [hallucination](../problem-space/long-context-reasoning/failure-regions.md#transformer-hallucination)  
- GNNs: [over-smoothing](../problem-space/graph-structured-data/failure-regions.md#gnn-over-smoothing)

## 4. Method-page entry points

- [Problem space index](../problem-space/index.md)  
- [Unsupervised & representation index](../problem-space/small-data-learning/candidate-methods.md#unsupervised-methods-index)

## See also

- [Baseline-first principle](baseline-first-principle.md)  
- [Core principles](../philosophy/core-principles.md)
