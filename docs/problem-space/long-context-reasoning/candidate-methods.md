---
title: Candidate methods (long-context & LLM APIs)
problem_space: long-context-reasoning
data_geometry:
  - token-streams
  - multi-document-evidence
constraints:
  - cost-latency-quality
  - compliance-api-availability
failure_modes:
  - llm-hallucination-workflows
  - transformer-hallucination
candidate_methods:
  - api-tiered-llm-family
roles:
  - systems-engineer
  - ml-engineer
type: system-design
summary: Organises closed-source LLM options around engineering constraints and failure domains instead of a product SKU ontology.
evidence_links:
  - examples/llm-cost-routing-sim
---

# Closed-source LLMs: conditional candidate families (not a product catalogue)

!!! info "Ontology note"

    This page is **not rooted in vendors or model names**; it summarises what API-hosted Transformer families share when they act as **interchangeable inference backends** under **long-context, tool orchestration, and cost–quality** regimes. Versioning and quotas remain vendor-specific.

## Shared inductive bias

- Transformer families bring strong linguistic priors and react sharply to prompt scaffolding and tool returns; they remain weak at provable numerics and rigid causal chains.

## Transformer {#transformer}

Transformer stacks are the default backbone for **token sequences** when data and budget support them: self-attention enables long-range mixing at the price of compute and memory. For tabular or purely numeric cores, prefer the classical families in [small-data learning](../small-data-learning/candidate-methods.md) unless you have a clear representation story.

## Problem structures that fit

- Coding assistants, long-form document synthesis, workflow automation paired with retrieval or function calling.  
- Fact chains that require **human review** and explicit citations.

## Unsuitable regimes / When NOT

- Do **not** rely on any single closed-source model as the sole source of truth when evaluation harnesses and citation discipline are absent.  
- Deterministic numeric cores, ultra-low-latency high-QPS gateways, or air-gapped settings without compliant API paths.

## Vendor-family comparison (engineering axes, not a leaderboard)

| Axis | Typical trade-off |
|------|-------------------|
| Tooling & ecosystem | Some families excel at orchestration and IDE integration; choose against existing stack and lock-in risk. |
| Cost vs latency | Strongly coupled to context length and batching / caching—see [Model routing](../../decision-protocols/model-routing.md). |
| Compliance | Data residency, audit logs, and private-link requirements determine which families are admissible. |

## Routing logic (abstract)

1. Map **difficulty or risk tiers** to model tiers (see `examples/llm-cost-routing-sim` for a synthetic skeleton).  
2. Force high-risk paths through **retrieval, tool-backed ground truth, or abstention**.  
3. Apply elimination rules from [Method selection & LLM triage](../../decision-protocols/method-selection.md).

## See also

- [LLM hallucination & audit workflows](failure-regions.md#llm-hallucination-workflows)  
- [Enterprise RAG failures](../retrieval-intensive-systems/failure-regions.md#rag-enterprise-failures)  
- [Retrieval-intensive systems](../retrieval-intensive-systems/index.md)
