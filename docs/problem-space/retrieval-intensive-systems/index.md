---
title: Retrieval-intensive systems (problem space)
tags: [problem-space, rag, retrieval]
problem_space: retrieval-intensive-systems
data_geometry: []
constraints: []
failure_modes: []
candidate_methods: []
roles:
  - ml-engineer
type: data-definition
summary: Hybrid corpora, multi-hop evidence, and RAG-style stacks where data engineering dominates model size.
evidence_links: []
---

# Retrieval-intensive systems

## Data-structure characteristics

- Knowledge mixes **unstructured documents with structured records**; queries routinely require multi-hop evidence.

## Engineering constraints

- Index freshness, permissioning and multi-tenant isolation, reranker cost, and evaluation coverage for adversarial phrasings.

## Suitable method families

- Hybrid retrieval, reranking, and constrained generation; **tool-backed lookups** for critical facts.

## Unsuitable method families

- Naive RAG that relies solely on vector similarity **without** permission filters or citation discipline.

## Recurring failure patterns

- [Enterprise RAG failures](failure-regions.md#rag-enterprise-failures).

## Practical heuristics

- Treat RAG as **data engineering plus evaluation engineering**; model scale is rarely the first lever.

## See also

- [Failure regions (RAG lessons)](failure-regions.md#rag-enterprise-failures)  
- [Long-context reasoning](../long-context-reasoning/index.md)  
- [LLM hallucination & audit workflows](../long-context-reasoning/failure-regions.md#llm-hallucination-workflows)
