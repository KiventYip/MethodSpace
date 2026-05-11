---
title: Long-context reasoning (problem space)
tags: [problem-space, llm, reasoning]
problem_space: long-context-reasoning
data_geometry: []
constraints: []
failure_modes: []
candidate_methods: []
roles:
  - ml-engineer
type: data-definition
summary: Evidence scattered across long documents, attachments, or transcripts that must be aggregated and cited reliably.
evidence_links: []
---

# Long-context reasoning

## Data-structure characteristics

- Evidence is spread across long documents, multi-attachment bundles, or multi-turn transcripts; systems must **aggregate and align** disparate spans.  
- Mixtures of free text with structured artefacts (logs, tickets) are common.

## Engineering constraints

- Context windows, dollar cost, and tail latency; production stacks need **retrieval, chunking, and citation guardrails**.

## Suitable method families

- Large-context LLMs augmented with RAG or tools; **verifiable queries** for business-critical facts.

## Unsuitable method families

- Dumping huge, unsegmented corpora into a single prompt **without** retrieval, chunking, or citation mechanisms.

## Recurring failure patterns

- Enterprise RAG misconfiguration and evidence stitching—see [enterprise RAG failures](../retrieval-intensive-systems/failure-regions.md#rag-enterprise-failures).  
- Hallucination without audit trails—see [LLM hallucination & audit workflows](failure-regions.md#llm-hallucination-workflows).

## Practical heuristics

- A long context window **does not** imply high reliability; bottlenecks usually sit in **index quality and evaluation coverage**.

## See also

- [Candidate methods (LLM API families)](candidate-methods.md)  
- [Retrieval-intensive systems](../retrieval-intensive-systems/index.md)  
- [Method selection & LLM triage](../../decision-protocols/method-selection.md)
