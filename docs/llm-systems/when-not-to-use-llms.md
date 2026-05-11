---
title: When large models should not be the default
tags: [llm, decision]
---

# When large language models should not be the default

> **Canonical entry (main nav):** [When LLMs are unnecessary](../decision-protocols/method-selection.md). This page keeps a systems-level checklist and outbound anchors.

1. **Tasks are rule- or retrieval-solvable** — answers already live deterministically in a datastore.  
2. **Numerically verifiable cores dominate** — financial settlement, control laws, scientific inversion.  
3. **SLOs and budgets clash** — high QPS with tight latency ceilings.  
4. **Governance and evaluation are missing** — scaling models only amplifies un-auditable risk.  
5. **Compliance boundaries are unclear** — fix data architecture and audit trails first.

## Decision order

Failure cost → evidence-chain requirements → whether the bottleneck is data, tooling, workflow, or raw model capacity → whether compact models plus tools already meet the bar.

## See also

- [When LLMs are unnecessary](../decision-protocols/method-selection.md)  
- [LLM hallucination & audit workflows](../problem-space/long-context-reasoning/failure-regions.md#llm-hallucination-workflows)  
- [Low-latency inference](../problem-space/low-latency-inference/index.md)
