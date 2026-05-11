---
title: Safety & compliance
tags: [engineering, compliance]
---

# Safety & compliance

## Vocabulary

- Data residency, personally identifiable information, audit logs, model supply chains, and third-party API terms.  
- Prompt injection, tool overreach, and output filtering policies.

## Implications for method selection

- LLM plus toolchains widen the attack surface; defence must be layered.  
- Self-hosting open weights does **not** automatically satisfy regulatory obligations.

## Detection

Red teaming, policy regression suites, logging gap scans.

## Mitigation

Least privilege, human-in-the-loop checkpoints, secret hygiene, and schema validation on outputs.

## See also

- [When LLMs are unnecessary](../decision-protocols/method-selection.md)  
- [Qwen (legacy stub)](../methods/llm-systems/qwen.md)  
- [RAG architecture](../llm-systems/rag-architecture.md)
