# MethodSpace

MethodSpace is a **hybrid methodology atlas and executable engineering lab**: MkDocs organizes decision knowledge as **problem → method → constraints → failure modes**, and Python examples provide **minimal reproducible validation scaffolds**.

## What it is not

- A tutorial site, model zoo, leaderboard, paper digest, or “strongest model” checklist.

## What it is

- A problem-first AI methodology map  
- Method selection and exclusion rules under engineering constraints  
- Small runnable experiments and benchmark scripts focused on **why**, not only **how**

## Quick start

### Documentation site (MkDocs + Material)

```bash
python -m pip install -r requirements-docs.txt
mkdocs serve
```

If your default PyPI mirror returns **403**, point pip at the official index, for example:

```bash
python -m pip install -r requirements-docs.txt -i https://pypi.org/simple
python -m pip install -e . -i https://pypi.org/simple
```

Open `http://127.0.0.1:8000` in a browser. Production build:

```bash
mkdocs build --strict
```

### Python examples (optional dependency groups)

```bash
python -m pip install -e ".[xgboost,torch]"
```

See [`examples/`](examples/); each `README.md` states **problem fit, data assumptions, and when not to extrapolate**.

### Links between docs and the repo

- Links from docs into source use `repo_url` in `mkdocs.yml` (placeholder `your-org/MethodSpace`—replace with your org and repo before publishing).

## Repository layout

| Path | Purpose |
|------|---------|
| `docs/` | Main methodology site (**problem-space root**: `problem-space/<slug>/` with `data-geometry`, `constraints`, `evidence`, `failure-regions`, `candidate-methods`) |
| `examples/` | End-to-end runnable examples |
| `experiments/` | Ablations and multi-config reproductions |
| `benchmarks/` | Repeatable latency/throughput measurements |
| `notebooks/` | Cross-cutting analyses |
| `src/methodspace/` | Shared lightweight library (metrics, routing toy, timing) |
| `ontology/` | `ontology.json` / `edges.json` produced by `export_knowledge_graph.py` (refreshed on CI builds) |
| `datasets/` | Manifests and download notes (no large copyrighted blobs in git) |

See [`CONTRIBUTING.md`](CONTRIBUTING.md).

## License

GNU General Public License v3.0 only (**GPL-3.0-only**). See [`LICENSE`](LICENSE).
