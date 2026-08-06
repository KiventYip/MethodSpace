---
title: Ontology (reader view)
tags: [philosophy, ontology]
---

# Ontology (reader view)

MethodSpace treats **problem structures, data regimes, engineering constraints, candidate methods, and failure regions** as first-class vertices in the same graph. A compact mental model is:

- **ProblemStructure** — scarce labels, low-latency serving, retrieval-heavy workloads, simulation-centric tasks.  
- **DataStructure** — tabular IID assumptions, graphs, fields, multimodal alignment pairs.  
- **ModelFamily** — conditional candidates under each problem space (kernels, tree ensembles, CNNs, GNNs, PINNs, neural operators, API-hosted generative families), not a flat brand catalogue.  
- **EngineeringConstraint** — GPU budgets, latency targets, regulatory compliance, grouped validation requirements.  
- **FailureMode** — over-smoothing, hallucination, retrieval–generation mismatch, group leakage, and related pathologies.

Machine-readable exports (`ontology.json`, `edges.json`) are generated at the repository root—see [`ontology/schema.md`](https://github.com/KiventYip/MethodSpace/blob/main/ontology/schema.md). Tag hygiene for contributors is described in the [metadata schema](../contribute/metadata-schema.md).

## See also

- [Metadata schema (contributor)](../contribute/metadata-schema.md)  
- [Why MethodSpace exists](why-methodspace.md)
