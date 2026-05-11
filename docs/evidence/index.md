---
title: Evidence & reproducibility
description: How claims stay tethered to protocols, artefacts, and counterexamples after a method is chosen.
---

# Evidence & reproducibility

This hub defines **how you justify an ML choice once the problem space and candidate family are fixed**. It complements the [problem space index](../problem-space/index.md), where each family publishes `candidate-methods.md` and `failure-regions.md` with explicit **When NOT** guidance.

## Evidence chain

1. **Problem space** — [problem space index](../problem-space/index.md): structure, data regime, and constraints.  
2. **Candidate methods** — consolidated under each `problem-space/<slug>/candidate-methods.md`.  
3. **This hub** — experiments, benchmarks, case studies, and reproducibility contracts.

## Canonical entry points

| Role | Document |
|------|----------|
| Experiments & protocols | [Experiments](experiments.md) |
| Benchmarks & cost or latency suites | [Benchmarks](benchmarks.md) |
| Field narratives | [Case studies](case-studies.md) |
| Reproducibility checklist | [Reproducibility](reproducibility.md) |
| Failure catalogue | [Failure analysis](../decision-protocols/failure-analysis.md) |
| Constraint trade-offs | [Constraint trade-offs](../decision-protocols/constraint-tradeoffs.md) |

## Cross-cutting reminder

Deployment limits (memory, latency, compliance) constrain **what you can run**, not **whether a claim is true**. Keep that distinction explicit in reviews, and anchor operational limits in each problem family’s `constraints.md` plus [Model routing](../decision-protocols/model-routing.md) when traffic steering matters.

## See also

- [Scientific simulation](../problem-space/scientific-simulation/index.md)  
- [Scientific ML selection](../decision-protocols/scientific-ml-selection.md)
