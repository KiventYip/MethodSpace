---
title: Large-scale training constraints
tags: [constraints, scale, distributed]
---

# Large-scale training

## Definition

Data and model scale make **single-machine training infeasible**, forcing distributed strategies, pipeline parallelism, checkpointing, and elastic recovery.

## Implications for method selection

- **Transformers, large CNNs, and wide embedding tables** usually land here; full-kernel SVMs with dense Gram matrices **rarely** scale into this quadrant.  
- Engineering emphasis shifts toward **data plumbing, telemetry, and fault tolerance**, not only algorithmic novelty.

## Detection & quantification

- Estimate **tokens or samples per second**, checkpoint cadence, and retry cost.  
- Monitor gradient noise, stragglers, and data skew.

## Cross-links to problem spaces

- [Long-context reasoning & evidence aggregation](../problem-space/long-context-reasoning/index.md)  
- [LLM systems index](../llm-systems/index.md)

## Common anti-patterns

- Scaling out distributed training while label quality and protocols lag behind.  
- Open-ended pre-training budgets that undermine reproducibility and auditability.

## See also

- [GPU memory & throughput](gpu-memory-and-throughput.md)  
- [Safety & compliance](safety-and-compliance.md)
