---
title: Page metadata schema (machine-readable)
problem_space: problem-space-index
roles:
  - researcher
type: data-definition
summary: Front-matter fields under docs/ used by validation scripts and the knowledge-graph exporter; clarifies preferred singular role vs legacy roles list and method-analysis on candidate-method pages.
evidence_links: []
---

# Page metadata schema

MethodSpace is **rooted in problem spaces**; every page should ship YAML that `scripts/validate_doc_metadata.py` and `scripts/export_knowledge_graph.py` can parse without ambiguity.

## Required fields

| Field | Description |
|------|-------------|
| `problem_space` | Slug aligned with `docs/problem-space/<slug>/`; the umbrella index may use `problem-space-index`. |
| `roles` | Contributor roles (see CONTRIBUTING). |
| `type` | One of `method-analysis` \| `data-definition` \| `failure-case` \| `benchmark` \| `system-design`. |
| `summary` | A single self-contained sentence the reader can rely on out of context. |

## Recommended fields (graph edges)

| Field | Description |
|------|-------------|
| `data_geometry` | String list labelling data regimes / representational assumptions. |
| `constraints` | String list aligned semantically with `engineering-constraints/`. |
| `failure_modes` | Failure-region slugs or stemmed filenames. |
| `candidate_methods` | Method-family tags or conditional candidate labels. |
| `evidence_links` | Relative paths into `examples/`, `benchmarks/`, etc. |

## Exported artefacts

CI runs `python scripts/export_knowledge_graph.py` before `mkdocs build`, emitting under `ontology/`:

- `ontology.json` — nodes (page id plus metadata digest)  
- `edges.json` — directed edges `{from, to, rel}` parsed from Markdown links

## See also

- [CONTRIBUTING](https://github.com/KiventYip/MethodSpace/blob/main/CONTRIBUTING.md)  
- [Tags and facets](tags-and-facets.md)
