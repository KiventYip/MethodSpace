---
title: MethodSpace v0.1 design note
---

# MethodSpace v0.1: a problem-structure-first decision system

## What it is not

- **Not** an alphabetised model cheat sheet.  
- **Not** a leaderboard-centric catalogue of algorithms.

## What it is

MethodSpace aligns selection language on the intersection of three basemaps:

1. **Problem structure** — extrapolation, sequences, multimodality, uncertainty, scientific constraints, and related regimes.  
2. **Data structure** — tabular features, graphs, tokens, fields, label-noise shapes.  
3. **Engineering constraints** — compute, latency, interpretability, compliance, and scale.

On that intersection each method essay states **fit / misfit, failure modes, inductive bias, and engineering trade-offs**, with optional minimal reproductions under `examples/`.

## Baseline method-page format (v0.1)

Every method note follows **eight fixed sections**, nudging authors to write from **assumptions about the world** rather than from textbook derivations alone:

1. Problem structure  
2. Data structure  
3. Engineering constraints  
4. Suitable regimes  
5. Unsuitable regimes  
6. Failure modes  
7. Inductive bias  
8. Engineering trade-offs  

## Relationship to later versions

v0.1 centres classical ML, unsupervised learning, and deep-learning **baseline families**; LLM systems, scientific ML (problem space plus validation loop), GNNs, and related extensions enter as **horizontal domains** wired into the same decision vocabulary.

## See also

- [Atlas principles](atlas-principles.md)  
- [Non-goals](non-goals.md)  
- [Home](../index.md)
