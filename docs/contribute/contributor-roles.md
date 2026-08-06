---
title: Contributor roles & responsibilities
roles:
  - researcher
domain: null
problem_space: ontology
type: system-design
summary: Five contributor roles and their boundaries so problem, method, and engineering narratives stay distinct.
---

# Contributor roles & responsibilities

MethodSpace contributions must be **role-aware**: each author declares exactly **one** `role` in PRs and page metadata, and writes within that remit. Full YAML guidance lives in the repository root [**CONTRIBUTING.md**](https://github.com/KiventYip/MethodSpace/blob/main/CONTRIBUTING.md).

## Role overview

| Role | Core question |
|------|----------------|
| **data-scientist** | How does the model behave **under shifting conditions**? How sensitive is it to optimisation and hyperparameters? |
| **domain-scientist** | What does data **look like in the wild**? What invariants, semantics, and measurement artefacts matter? |
| **ml-engineer** | **Which method family** fits, against which baselines, and **where does it fail** in production? |
| **systems-engineer** | **How should we deploy** to control latency, cost, observability, and routing? |
| **researcher** | **Why** might a family succeed or fail in principle (inductive bias, generalisation, failure mechanisms)? |

## Boundaries (avoid role drift)

- **data-scientist** does not own canonical business schemas; cross-link domain essays instead.  
- **domain-scientist** does not centre leaderboard-driven selection; point readers to `decision-protocols/` and ML-engineer material.  
- **ml-engineer** argues with comparisons and boundaries, not “strongest model” marketing.  
- **systems-engineer** does not rewrite scientific assumptions; cost and latency tie back to each problem family’s `constraints.md` and to [Model routing](../decision-protocols/model-routing.md).  
- **researcher** keeps claims tethered to observable failure modes and the [failure analysis catalogue](../decision-protocols/failure-analysis.md).

## See also

- [Core principles](../philosophy/core-principles.md)  
- [Anti-patterns](../philosophy/anti-patterns.md)  
- [Ontology (reader-facing)](../philosophy/ontology.md)
