---
title: Constraint trade-offs
tags: [decision, engineering]
---

# Constraint trade-offs

Engineering limits rarely appear in isolation. The table below highlights **pairwise tensions** that routinely force model or workflow changes.

| Tension | Typical resolution |
|---------|-------------------|
| Peak accuracy vs latency | Distil, prune, or move heavy inference off the synchronous path |
| Interpretability vs expressiveness | Start with linear / shallow trees; add complexity only with documented residual analysis |
| Labelling budget vs model capacity | Prefer classical baselines or physics-informed heads before scaling parameters |
| Compliance vs rapid iteration | Freeze data contracts, add shadow evaluation, gate releases behind audit checklists |

## See also

- [Problem space index](../problem-space/index.md) (per-family `constraints.md` pages)  
- [Model routing](model-routing.md)  
- [Evidence standards](../contribute/evidence-standards.md)
