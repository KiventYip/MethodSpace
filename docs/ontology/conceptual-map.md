---
title: Conceptual map
tags: [ontology]
---

# Conceptual map (mental model)

**Entity types:** `ProblemStructure`, `DataStructure`, `ModelFamily`, `EngineeringConstraint`, `FailureMode`.

**Relations (schematic):** Problem → Data; Problem → Constraints; Model → Problem; Failure → Model; Constraints → Model.

- **ProblemStructure** — e.g. scarce data, low-latency serving, retrieval-heavy workloads.  
- **DataStructure** — tabular IID assumptions, graphs, fields, multimodal alignment pairs.  
- **ModelFamily** — on the site these surface as **conditional candidates** under each `ProblemStructure`, not as a flat navigation root: kernel methods, tree ensembles, CNNs, GNNs, Transformers, PINNs, proprietary API inference families, and so on.  
- **EngineeringConstraint** — GPU budgets, latency SLOs, regulatory compliance.  
- **FailureMode** — over-smoothing, hallucination, retrieval–generation mismatch, and related pathologies.

## See also

- [Tags and facets](tags-and-facets.md)  
- [Problem space index](../problem-space/index.md)  
- [Legacy method-family index](../methods/index.md)
