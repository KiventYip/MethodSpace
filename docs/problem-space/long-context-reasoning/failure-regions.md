---
title: Failure regions
problem_space: long-context-reasoning
roles:
  - ml-engineer
type: method-analysis
summary: "Consolidated failure regions for the long-context-reasoning problem family."
evidence_links: []
---

# Failure regions

## Llm Hallucination Workflows

# Hallucination and audit gaps in LLM workflows

## Root causes

- The model may still produce fluent answers when evidence is thin, with weak **citation checks** and weak validation of **tool return values**.  
- Evaluation suites that omit boundary phrasings and adversarial probes.

## When it surfaces

Incomplete enterprise knowledge bases, RAG misalignment (retrieval, chunking, or domain shift), and critical workflows without human-in-the-loop review.

## How to detect

Red-team suites, structured-output **schema validation failure rates**, and audits that compare outputs against authoritative sources of truth.

## Mitigation

Mandatory citations where appropriate, tool-backed factual lookup, shadow mode before full rollout, tiered release with explicit risk gates.

## Alternatives

Route with a **small discriminative model** plus rules; confine the LLM to **low-risk copy** layers when policy allows.

## Related method pages

- [Transformer](candidate-methods.md#transformer)

## See also

- [Method selection & LLM triage](../../decision-protocols/method-selection.md)  
- [Enterprise RAG failures](../retrieval-intensive-systems/failure-regions.md#rag-enterprise-failures)  
- [Constraint trade-offs](../../decision-protocols/constraint-tradeoffs.md)

## Transformer Hallucination

# Transformer hallucination (including weak-supervision settings)

## Root causes

Autoregressive training objectives reward **fluent continuation** rather than faithfulness to evidence; under noisy data, misalignment, or conflicting retrieved context, the model may still emit high-likelihood continuations.

## When it surfaces

- Fine-tuning large models on little data, poor RAG retrieval quality, prompt injection, and multi-hop reasoning.  
- Using generative Transformers as the primary discriminative model on small structured data such as tables.

## How to detect

- **Citation coverage**, fact-consistency probes, and adversarial prompt sets.  
- Human audit of high-risk outputs; track abstention rate and calibration curves.

## Mitigation

- Retrieval augmentation, **constrained decoding**, and human-in-the-loop review; uncertainty quantification and abstention.  
- When the task is fundamentally discriminative tabular prediction, prefer **tree models or linear models** as the main channel.

## Alternatives

- Complements [LLM hallucination and audit workflows](#llm-hallucination-workflows): this note stresses risks under the **general Transformer inductive bias**, not only chat-style products.

## Related method pages

- [Transformer](candidate-methods.md#transformer)  
- [When LLMs are unnecessary](../../decision-protocols/method-selection.md)

## See also

- [Long-context reasoning](index.md)

