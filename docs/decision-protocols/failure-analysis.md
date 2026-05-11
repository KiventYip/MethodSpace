---
title: Failure analysis catalogue
tags: [decision, failure]
---

# Failure analysis catalogue

Each failure region follows a consistent scaffold: **root causes**, **when it surfaces**, **how to detect it**, **how to mitigate it**, and **credible alternatives / workflows**.

| Topic | Anchor |
|-------|--------|
| Small-data overfitting (cross-method) | [small-data learning](../problem-space/small-data-learning/failure-regions.md#overfitting-small-data) |
| RNN gradient collapse / explosion | [RNN gradient collapse](#rnn-gradient-collapse) |
| Clustering instability | [small-data learning](../problem-space/small-data-learning/failure-regions.md#clustering-instability) |
| Transformer hallucination (weak supervision) | [long-context reasoning](../problem-space/long-context-reasoning/failure-regions.md#transformer-hallucination) |
| Enterprise RAG failures | [retrieval-intensive systems](../problem-space/retrieval-intensive-systems/failure-regions.md#rag-enterprise-failures) |
| Overfitting on small scientific datasets | [small-data learning](../problem-space/small-data-learning/failure-regions.md#small-scientific-overfitting) |
| GNN over-smoothing | [graph-structured data](../problem-space/graph-structured-data/failure-regions.md#gnn-over-smoothing) |
| LLM hallucination & auditability | [long-context reasoning](../problem-space/long-context-reasoning/failure-regions.md#llm-hallucination-workflows) |
| Unstable reinforcement learning | [Unstable RL](#unstable-rl) |

## RNN gradient collapse {#rnn-gradient-collapse}

### Root causes

Backpropagation through time unrolls across many steps; products of Jacobians can shrink or explode gradients. Poor activations and scaling make the effect worse.

### When it appears

Long sequences, deep RNN stacks, aggressive learning rates, and poorly conditioned inputs.

### How to detect it

Watch gradient norms, NaN losses, exploding hidden-state norms, and sensitivity to truncation length.

### Mitigation

Gradient clipping, careful initialisation, LSTM or GRU cells, truncated BPTT, layer normalisation where appropriate, and—when budget allows—TCNs or attention-based sequence models.

### Alternatives

Temporal convolutional networks, Transformers, and state-space models, chosen from task structure and resource limits.

## Unstable RL {#unstable-rl}

### Root causes

Misspecified rewards, difficult credit assignment, excessive exploration noise, value overestimation, and simulator–reality mismatch.

### When it appears

Sparse rewards, long horizons, non-stationary environments, and hyperparameter-sensitive training.

### How to detect it

Noisy return curves, sudden performance collapse, and abnormal policy entropy trajectories.

### Mitigation

Reward shaping, curricula, trust-region style updates, behavioural-cloning warm starts, and higher-fidelity simulation checks.

### Alternatives

Model-based control, classical control laws, and offline RL when governance and data coverage allow.

## See also

- [Evidence index](../evidence/index.md)  
- [Method selection](method-selection.md)  
- [Constraint trade-offs](constraint-tradeoffs.md)
