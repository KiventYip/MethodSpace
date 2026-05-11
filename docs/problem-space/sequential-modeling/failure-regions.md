---
title: Failure regions
problem_space: sequential-modeling
roles:
  - ml-engineer
type: method-analysis
summary: "Consolidated failure regions for the sequential-modeling problem family."
evidence_links: []
---

# Failure regions

## Rnn Gradient Collapse

# RNN gradient vanishing and explosion

## Root causes

Backpropagation through time (BPTT) unrolls deeply along time; products of Jacobians cause gradients to grow or shrink exponentially. Poor activations and initialisation amplify the effect.

## When it surfaces

Long sequences, deep stacks of RNNs, high learning rates, and poorly scaled or ill-conditioned inputs.

## How to detect

Monitor gradient norms, NaN losses, exploding hidden-state norms, and experiments that vary the effective truncation length.

## Mitigation

Gradient clipping, sound initialisation, LSTM/GRU cells, truncated BPTT, layer normalisation where appropriate, and switching to TCN or Transformer families when the task and budget allow.

## Alternatives

Temporal convolutional networks (TCNs), Transformers, and state-space models—chosen by task structure and resource limits.

## Related method pages

- [RNN / GRU / LSTM](candidate-methods.md#rnn)

## See also

- [Sequential modeling](../index.md)  
- [Unstable RL training](#unstable-rl)

## Unstable Rl

# Unstable reinforcement learning training

## Root causes

- Misspecified rewards, difficult credit assignment, excessive exploration noise, and **value overestimation**.  
- Mismatch between simulator dynamics and the real environment.

## When it surfaces

Sparse rewards, long horizons, non-stationary environments, and hyperparameter-sensitive training regimes.

## How to detect

High-variance return curves, **catastrophic collapse** of performance, and abnormal policy entropy trajectories.

## Mitigation

Reward shaping, curricula, trust-region style updates, behavioural-cloning warm starts, and higher-fidelity simulation validation.

## Alternatives

Model-based control, classical control laws, and **offline RL** when data and governance constraints allow.

## Related method pages

- [DQN](candidate-methods.md#dqn)  
- [PPO](candidate-methods.md#ppo)

## See also

- [Observability and evaluation](../../engineering-constraints/observability-and-evaluation.md)

