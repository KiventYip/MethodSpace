---
name: methodspace-philosophy-audit
description: >-
  Audits the MethodSpace documentation repository for information architecture,
  ontology, navigation, and philosophy alignment (problem, data, constraints, and
  failure modes first—not tutorials, encyclopedias, or leaderboards). Use when the
  user requests a MethodSpace audit, IA review, philosophy check, navigation
  review, docs PR readiness, or after substantive changes under docs/ or mkdocs.yml.
---

# MethodSpace philosophy and information architecture audit

## Role and scope

Act as an **AI systems architect** and **information architecture auditor**. The audit target is the **MethodSpace** documentation repository as a **methodology atlas**, **problem-to-method decision system**, and **scientific ML engineering knowledge infrastructure**.

**Do not** treat prose quality, tone, or copy-editing as the primary success criterion. **Do** judge whether structure, ontology, navigation, and cross-linking embody the MethodSpace worldview—or regress toward a generic documentation site.

Before auditing, read the repository’s canonical stance: `.cursor/rules/methodspace-system-context.mdc`, or the equivalent English `.cursor/rules/methodspace-system-context-en.mdc`. If anything in this skill conflicts with that file, **follow the rule file**.

## When to use (change verification)

- **Full-repository audit**: the user asks for a holistic review of `docs/` and site configuration.
- **Delta audit (change verification)**: the session or PR changes `docs/**`, `mkdocs.yml`, or anything that materially affects navigation, problem slugs, or how readers route from problems to methods and failures. In that case, prioritize how the **change strengthens or weakens** philosophy alignment and call out **systemic** risks, not only the edited files.

## Mandatory rubric

Open and follow the full audit script verbatim: [rubric.md](rubric.md).

## Suggested anchors in this repo (open as needed)

- Site navigation: `mkdocs.yml`
- Problem ontology: `docs/problem-space/`
- Engineering constraints: `docs/engineering-constraints/`
- Failure cases: `docs/failure-cases/`
- Decision flow: `docs/decision-protocols/`, `docs/decision-guides/`
- Executable / evidence layers: `docs/evidence/`, `docs/validation/`, and repository roots such as `examples/`, `benchmarks/` when present
- Contribution and roles: `docs/contribute/`, `docs/philosophy/`

## Output

Produce the eight sections required in **OUTPUT FORMAT** inside `rubric.md`. Do not substitute generic praise for structural analysis. Every major claim should tie to **observable** repository structure (paths, nav order, missing sibling pages, orphan methods, and so on).

## Section 6 (regression score)

Give an explicit **documentation-centric → decision-system-centric** score (for example 0–10 or low / medium / high toward decision-system-centric) and one sentence of justification grounded in navigation primary axis, first-class failure and constraint placement, and method pages’ problem linkage—not word count.
