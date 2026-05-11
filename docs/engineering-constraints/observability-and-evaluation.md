---
title: Observability & evaluation
tags: [engineering, eval]
---

# Observability & evaluation

## Vocabulary

- Production logs, offline evaluation suites, adversarial slices, and disaggregated metrics.  
- **Observability precedes** “train a bigger model”.

## Implications for method selection

- Without evaluation harnesses you cannot responsibly iterate on LLM / RAG stacks.  
- Scientific work should be **protocol-first** (lightweight preregistration still counts).

## Detection

Per-slice regressions, leakage signals, A/B variance inflation.

## Mitigation

Stratified evaluation, red-team sets, shadow launches, and rollback playbooks.

## See also

- [Enterprise RAG failures](../problem-space/retrieval-intensive-systems/failure-regions.md#rag-enterprise-failures)  
- [LLM hallucination & audit workflows](../problem-space/long-context-reasoning/failure-regions.md#llm-hallucination-workflows)  
- [Classical vs deep learning](../decision-protocols/baseline-first-principle.md)
