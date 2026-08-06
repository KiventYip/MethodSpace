# Contributing

MethodSpace is **not** a model zoo or tutorial hub; it is structured knowledge for **problem→method mapping, engineering constraints, data structure, failure analysis, and cost–performance trade-offs**. Every contribution must be **role-aware** and **structure-aware**: declare role and contribution type first, then write content.

---

## 1. Contributor role (pick exactly one)

Each PR and each new or materially edited `docs/**/*.md` page **must** declare exactly **one** primary role:

| `role` | Focus | Central question |
|--------|--------|------------------|
| `data-scientist` | Behavior under varying conditions, hyperparameter sensitivity, training stability, optimization dynamics | **How does the model behave?** |
| `domain-scientist` | Real-world data structure, physical meaning of features, domain objects, invariants, constraints | **What does data look like in the wild?** |
| `ml-engineer` | Method choice, performance trade-offs, baselines, practical failure modes | **Which method and why?** |
| `systems-engineer` | Latency, cost, deployment constraints, routing and inference optimization, SLOs | **How do we ship and operate it?** |
| `researcher` | Inductive bias, explanatory framing, failure mechanisms, generalization | **Why does it work or fail in principle?** |

### 1.1 What each role does **not** do (boundaries)

- **`data-scientist`**: Does not unilaterally define domain schemas or business rules; pair with `domain-scientist` for data contracts.  
- **`domain-scientist`**: Does not lead with “which SOTA model to pick”; focus on representation and constraints, cite `ml-engineer` / decision guides.  
- **`ml-engineer`**: Does not replace boundary analysis with leaderboard hype; always state baselines and **When NOT**.  
- **`systems-engineer`**: Does not redefine scientific assumptions or feature semantics; cross-link `domain-scientist` / `researcher` docs.  
- **`researcher`**: Avoid math-for-display detached from engineering context; tie claims to observable behavior or `failure-regions/` under each problem slug (global index: `failure-cases/index.md`).

If work spans roles, still pick a **primary role** and use the `notes` field (or prose) to say what other roles must supply.

---

## 2. Required contribution metadata (YAML)

Every contribution (top of the PR description **or** YAML front matter on changed docs) **must** include valid YAML like:

```yaml
role: ml-engineer                    # one of five, see table above
domain: null                         # optional, e.g. materials-science, drug-discovery
problem_space: small-data-learning   # slug aligned with docs/problem-space or ontology
type: method-analysis                # contribution type, see below
summary: >-
  One sentence on the knowledge gap or validation goal (must stand alone)
```

### 2.1 `type` (pick exactly one)

| `type` | Meaning |
|--------|---------|
| `method-analysis` | Method-family limits, inductive bias, comparison to alternatives |
| `data-definition` | Domain data layout, feature semantics, invariants (often with `domain-scientist`) |
| `failure-case` | Failure modes: cause, trigger, detection, mitigation, alternatives |
| `benchmark` | Repeatable measurement, cost/latency/quality protocols (often `systems-engineer` or `data-scientist`) |
| `system-design` | RAG, routing, deployment, observability, and related system design |

Optional fields (recommended in PR or front matter when relevant):

```yaml
related_docs:
  - docs/problem-space/small-data-learning/candidate-methods/svm.md
  - docs/problem-space/small-data-learning/failure-regions/small-scientific-overfitting.md
related_examples:
  - examples/svm-small-scientific/
notes: >-
  Primary role ml-engineer; domain feature table maintained by domain-scientist in another PR.
```

### 2.2 Where metadata lives

| Contribution shape | Metadata location |
|---------------------|-------------------|
| Edits/additions under `docs/**/*.md` | YAML front matter at top of the file: required `role`, `problem_space`, `type`; `domain` and `summary` should match the PR. |
| Code/scripts/examples only (`examples/`, `benchmarks/`, `src/`) | Full YAML block at top of PR; repeat `role` / `problem_space` / `type` in the relevant `README.md`. |
| Both | Keep PR and key docs **consistent** to avoid review ambiguity. |

---

## 3. Repository and site linking

- MkDocs **publishes only** pages under `docs/`. For paths like `examples/`, use absolute Markdown links built from **`repo_url` + `blob/main/...`** (set `repo_url` in `mkdocs.yml`; replace `KiventYip/MethodSpace` with the real repo).  
- Each `examples/<name>/README.md` should open with a short table: **linked doc paths**, **problem-space tags**, **engineering constraints**, **failure-mode checklist**, plus contributor **`role`** and example **`type`** (e.g. `benchmark`).

---

## 4. Page templates (stay inside role boundaries)

### Problem space (`docs/problem-space/<slug>/index.md` and sibling slices)

Usually led by **`domain-scientist`** (data and constraints) or **`ml-engineer`** (method mapping overview); do not mix undeclared business logic.

1. Data-structure characteristics  
2. Engineering constraints  
3. Suitable method families  
4. Unsuitable method families  
5. Common failure cases (link `failure-regions/` under the same slug; link global `failure-cases/index.md` when needed)  
6. Engineering intuition (link `engineering-constraints/` and relevant `examples/`)

### Conditional candidate method pages (`docs/problem-space/<slug>/candidate-methods/*.md`)

Usually **`ml-engineer`** or **`researcher`**; add **`data-scientist`** paragraphs when showing curves, and declare it.

1. Core idea  
2. Inductive bias  
3. Suitable problems  
4. Unsuitable problems  
5. Compute cost  
6. Scalability  
7. Interpretability  
8. Deployment constraints  
9. Failure modes (link failure cases)  
10. Comparison to alternatives  
11. **When NOT** (use `!!! warning`)

### Footer “See also”

Link to at least: another `problem-space` page (same or adjacent problem), one `decision-guides` or `failure-regions` page, and one engineering-constraint or evidence page. Machine-readable fields must satisfy `docs/ontology/metadata-schema.md` (see `scripts/validate_doc_metadata.py`).

---

## 5. Naming and tags

- Docs: `kebab-case` English filenames.  
- Python: `snake_case`; installable package under `src/methodspace/`.  
- `tags` should align with `ontology/` and `problem_space` slices (prefer `kebab-case`).

---

## 6. Reader-facing overview

Contributor roles and writing boundaries are summarized for readers in [`docs/philosophy/contributor-roles.md`](docs/philosophy/contributor-roles.md) (under “Philosophy” in the MkDocs nav).
