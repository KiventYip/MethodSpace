---
title: Sequential modelling (problem space)
tags: [problem-space, sequence, time-series]
roles:
  - ml-engineer
domain: null
problem_space: sequential-modeling
type: method-analysis
summary: Maps ordered-dependence problems to data regimes, engineering constraints, and sequence method families (RNN, CNN, Transformer) plus canonical failure modes.
---

# Sequential modelling

## Problem-structure traits

- Observations exhibit **ordered dependence** (time, language, trajectories, sensor streams).  
- Targets include next-step prediction, sequence labelling, sequence-to-vector, or sequence-to-sequence maps.  
- Informative structure may concentrate in **local windows** or **long-range** interactions.

## Typical data regimes

- Regular or irregular time series; variable-length token sequences; multi-channel waveforms.  
- Alignment, missing-value handling, causal masks, and chronological train/validation splits are usually mandatory.

## Coupling to engineering constraints

- **Low-latency online serving** often rules out large autoregressive Transformer stacks in favour of lightweight RNNs, 1D CNNs, or distilled models.  
- **Small samples** favour classical sequence models with strong features over stacking depth.  
- **Auditable deployments** require segmented baselines and error attribution, not only end-to-end black boxes.

## Method-family sketch

| Often appropriate | Exercise caution or exclude |
|-------------------|-----------------------------|
| State-space / Kalman-style models, ARIMA-class models when structural assumptions hold | Blind ARIMA when the process is clearly non-stationary without exogenous controls |
| 1D CNNs, compact RNN/GRU stacks, temporal convolutional networks | Deep Transformers as the primary model on very small data |
| Transformers / large pre-training when data and compute are ample | Defaulting to Transformers when compute is tiny and causal latency is strict |

## Recurring failure patterns

- **Leakage**: imputing with future information, shuffling time when causality matters.  
- **Non-stationarity**: train/serve drift that collapses sequence models.  
- **RNN gradient pathologies**—see [RNN gradient collapse / explosion](failure-regions.md#rnn-gradient-collapse).

## See also

- [Long-context reasoning & evidence aggregation](../long-context-reasoning/index.md)  
- [RNN](candidate-methods.md#rnn), [Transformer](candidate-methods.md#transformer)  
- [Latency-constrained selection](../../decision-protocols/model-routing.md)
