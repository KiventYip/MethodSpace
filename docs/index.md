---
title: MethodSpace home
description: A problem-first atlas of ML methods with executable validation hooks
---

# MethodSpace

MethodSpace is a **hybrid knowledge base and executable engineering lab**. The narrative spine runs from **problem structure → data → engineering constraints → method-family boundaries and failure modes**, while `examples/` and `benchmarks/` supply **minimal, reproducible checks** that answer:

> Given a stated problem, data regime, and deployment constraints, which approach is defensible—and **which alternatives should be ruled out**, and why?

**Information architecture:** problem spaces sit at the root; each family exposes `candidate-methods.md` and `failure-regions.md` alongside shared slices (`data-geometry.md` or `invariances.md`, `constraints.md`, `evidence.md`). Editorial rules and YAML metadata are documented in the [metadata schema](contribute/metadata-schema.md).

## Two complementary tracks

| Track | Entry | Purpose |
|------|-------|---------|
| Reading & decisions | Problem space → evidence hub | Stabilise the formulation and data geometry first, narrow the candidate set, then use executable evidence and failure regions to exclude weak options |
| Executable checks | Repository [`examples/`](https://github.com/your-org/MethodSpace/tree/main/examples) | Every example README foregrounds **scope and limits**, not only shell commands |

Before publishing, replace `your-org/MethodSpace` in links with your GitHub organisation and repository name so it matches `repo_url` in `mkdocs.yml`.

## Suggested reading order

1. [Problem space](problem-space/index.md) — pick the family that best matches your task.  
2. Within each problem folder, read **candidate methods** and **failure regions** for inductive bias and explicit **When NOT** guidance.  
3. [Evidence & reproducibility](evidence/index.md) — experiments, benchmarks, case studies, and reproducibility.  
4. [Decision protocols](decision-protocols/index.md) — elimination rules, trade-offs, routing, and scientific ML selection.  
5. [Ontology (reader view)](philosophy/ontology.md) — conceptual cross-links; machine-readable exports live under `ontology/` at the repository root.

## What we deliberately omit

Leaderboard-driven rankings, hype-led storytelling, hand-wavy tutorials, and passive paraphrases of paper abstracts.

See [anti-patterns](philosophy/anti-patterns.md) for the full rationale.

## See also

- [Core principles](philosophy/core-principles.md)  
- [Small-data learning](problem-space/small-data-learning/index.md)  
- [Baseline-first principle](decision-protocols/baseline-first-principle.md)
