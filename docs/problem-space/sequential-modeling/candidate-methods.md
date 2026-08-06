---
title: Candidate methods
problem_space: sequential-modeling
roles:
  - ml-engineer
type: method-analysis
summary: "Consolidated candidate methods for the sequential-modeling problem family."
evidence_links: []
---

# Candidate methods

## DQN

### Core idea

Approximate the Q-function with a deep network; learn from replay with offline updates and a target network for stability.

### Inductive bias

- **Value-function estimation**; friendly to discrete action spaces.  
- Replay breaks temporal correlation in the training batch.

### When it fits

Discrete control, Atari-style environments; prototyping and baselines.

### When it does not

Fine continuous control; environments with extremely hard long-horizon credit assignment.

### Compute / scalability

Sample efficiency is often worse than policy-gradient methods on difficult continuous control.

### Interpretability

Limited Q-value visualization; the policy is opaque.

### Deployment constraints

Exploration and safety constraints are hard to honor on real systems.

### Failure modes

Overestimation and unstable training: see [unstable RL](failure-regions.md#unstable-rl).

### Compared to alternatives

For continuous control, **PPO**-style policy methods are common.

!!! warning "When NOT"

    Do not deploy exploratory DQN on safety-critical real systems without simulation and guardrails.

### See also

- [PPO](#ppo)  
- [Unstable RL](failure-regions.md#unstable-rl)  
- [Observability and evaluation](../../engineering-constraints/observability-and-evaluation.md)

## PPO

### Core idea

A **first-order** trust-region flavor: clip the surrogate objective to limit how far each policy update can move.

### Inductive bias

- Optimizes a stochastic policy directly; reasonable for **continuous and discrete** action spaces at moderate control complexity.

### When it fits

Sim-to-real control prototypes, games, and robotics **when simulation coverage is adequate**.

### When it does not

Extremely expensive samples without high-fidelity sim; settings that demand provable safety certificates.

### Compute / scalability

Environment interaction dominates cost; distributed RL adds engineering complexity.

### Interpretability

Policy networks are black boxes; pair with behavior cloning or rule baselines for explanations.

### Deployment constraints

Sim-to-real gap, latency, observation noise; needs extensive evaluation.

### Failure modes

Reward misspecification, local optima, instability: see [unstable RL](failure-regions.md#unstable-rl).

### Compared to alternatives

Versus DQN: PPO/SAC are more common for continuous control.

!!! warning "When NOT"

    Do not treat PPO as the production default without simulation, safety envelopes, and auditable rewards.

### See also

- [DQN](#dqn)  
- [Unstable RL](failure-regions.md#unstable-rl)  
- [Safety and compliance](../../engineering-constraints/safety-and-compliance.md)

## RNN

### 1. Problem structure

- Models **ordered sequences**; hidden state compresses history.  
- Medium-length dependencies, limited compute, or **lightweight online** modules.

### 2. Data structure

- Variable-length sequences need padding/packing; multichannel time series.  
- Large length variance inside a batch wastes compute—watch masking.

### 3. Engineering constraints

| Dimension | Notes |
|-----------|--------|
| Data scale | Small-to-medium can work; long sequences need regularization and truncated BPTT |
| Compute | Usually below Transformers; small models can run on CPU / edge |
| Latency | Stepwise recurrence limits parallelism; trim depth when latency-sensitive |
| Interpretability | Hidden states are hard to interpret; use probes |

### 4. When it fits

- Sensor streams, log sequences, low-resource NLP **encoders**.  
- GRU/LSTM often beat vanilla RNNs for **medium-range** dependencies.

### 5. When it does not

!!! warning "When NOT"

    - Very long-range global dependencies with huge data: Transformers are more common.  
    - Training extremely long sequences at high GPU throughput: recurrence is the bottleneck.

### 6. Failure modes

- **Vanishing/exploding gradients**: see [RNN gradient collapse](failure-regions.md#rnn-gradient-collapse).  
- Hidden-state capacity too small → long-term information loss.

### 7. Inductive bias

- **Raised Markov order**: summarize the past in a hidden state; assumes the summary is sufficient.

### 8. Engineering trade-offs

| Gain | Cost |
|------|------|
| Shared parameters, flexible sequence length | Poor parallelism, hard long-range optimization |
| Controllable deployment footprint | Expressiveness depends on gating and width |

### See also

- [Sequential modeling](index.md)  
- [Transformer](#transformer)

## Transformer

### 1. Problem structure

- **Long-range dependencies** or set-to-set / token relations that need learnable reweighting.  
- Data scale is often **large** (pretraining especially); goals include discrimination, generation, or representation learning.  
- Multimodal alignment (text–image–audio) is common in large-model stacks.

### 2. Data structure

- **Token sequences**, text, code, subwordized symbols; or continuous patches projected to tokens.  
- Tabular data forced into tokens **weakens inductive bias** and raises small-data risk.  
- Usually paired with positional encodings, masks, padding, and length bucketing.

### 3. Engineering constraints

| Dimension | Notes |
|-----------|--------|
| Data scale | Training from scratch usually needs massive data; small data needs pretraining + strong regularization |
| Compute | Standard self-attention scales quadratically with length; distributed training and KV caches are normal |
| Latency | Autoregressive long outputs tighten ceilings; distill / speculative decoding, etc. |
| Interpretability | Attention weights are **not causal explanations**; validate separately |

### 4. When it fits

- NLP/code, large-model fine-tuning, retrieval-augmented generation, multitask platforms needing a **unified backbone**.  
- ViT-style vision when **data and regularization** are sufficient.

### 5. When it does not

!!! warning "When NOT"

    - **Small-sample IID tabular** problems as the default main model (tree/kernel methods often win).  
    - **Extremely low compute** or paths fully covered by deterministic rules.  
    - Strong physical conservation with no external constraints—pure data fitting is risky.

### 6. Failure modes

- **Small-data overfitting**, hallucination out of domain, fluent but evidence-inconsistent continuation.  
- Long-context **misses** and sensitivity to noisy retrieval.  
- Weak supervision → “fluent but wrong”: see [Transformer hallucination](../long-context-reasoning/failure-regions.md#transformer-hallucination).

### 7. Inductive bias

- **Weak locality, high capacity**: attention picks dependencies dynamically; less prior than CNNs.  
- With large data and regularization, structure is **learned**; small data exposes instability from weak priors.

### 8. Engineering trade-offs

| Gain | Cost |
|------|------|
| Clear path to long context and multimodal | Very high train/infer cost and system complexity |
| Mature ecosystem (pretrained weights, tooling) | Interpretability and compliance overhead |

**Typical comparisons:** [RNN](candidate-methods.md#rnn), [CNN](../low-latency-inference/candidate-methods.md#cnn), [XGBoost](../small-data-learning/candidate-methods.md#xgboost) (tabular).

**Executable reference:** [examples/transformer_vs_xgboost_tabular](https://github.com/KiventYip/MethodSpace/tree/main/examples/transformer_vs_xgboost_tabular)

### See also

- [Long-context reasoning](../long-context-reasoning/index.md)  
- [Sequential modeling](index.md)  
- [Method selection & LLM triage](../../decision-protocols/method-selection.md)
