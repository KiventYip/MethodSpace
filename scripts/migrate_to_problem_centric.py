"""
One-time (or repeatable) migration: flatten methods/ + failure-cases/ into
problem-space/<slug>/candidate-methods/ and failure-regions/.

Run from repo root:
  python scripts/migrate_to_problem_centric.py
"""

from __future__ import annotations

import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"

PROBLEM_SLUGS = [
    "small-data-learning",
    "graph-structured-data",
    "multimodal-learning",
    "long-context-reasoning",
    "uncertainty-aware-systems",
    "topology-sensitive-problems",
    "scientific-simulation",
    "scientific-machine-learning",
    "low-latency-inference",
    "retrieval-intensive-systems",
    "sequential-modeling",
]

METHOD_MOVES: list[tuple[str, str]] = [
    # (source under docs/methods/, dest problem slug / filename under candidate-methods/)
    ("classical/linear-regression.md", "small-data-learning/linear-regression.md"),
    ("classical/logistic-regression.md", "small-data-learning/logistic-regression.md"),
    ("classical/naive-bayes.md", "small-data-learning/naive-bayes.md"),
    ("classical/svm.md", "small-data-learning/svm.md"),
    ("classical/decision-tree.md", "small-data-learning/decision-tree.md"),
    ("classical/knn.md", "small-data-learning/knn.md"),
    ("classical/random-forest.md", "small-data-learning/random-forest.md"),
    ("classical/gradient-boosting.md", "small-data-learning/gradient-boosting.md"),
    ("classical/xgboost.md", "small-data-learning/xgboost.md"),
    ("unsupervised/index.md", "small-data-learning/unsupervised-methods-index.md"),
    ("unsupervised/k-means.md", "small-data-learning/k-means.md"),
    ("unsupervised/hierarchical-clustering.md", "small-data-learning/hierarchical-clustering.md"),
    ("unsupervised/dbscan.md", "small-data-learning/dbscan.md"),
    ("unsupervised/pca.md", "small-data-learning/pca.md"),
    ("deep-learning/mlp.md", "small-data-learning/mlp.md"),
    ("deep-learning/cnn.md", "low-latency-inference/cnn.md"),
    ("deep-learning/autoencoder.md", "small-data-learning/autoencoder.md"),
    ("deep-learning/rnn.md", "sequential-modeling/rnn.md"),
    ("deep-learning/transformer.md", "sequential-modeling/transformer.md"),
    ("deep-learning/gnn.md", "graph-structured-data/gnn.md"),
    ("reinforcement-learning/dqn.md", "sequential-modeling/dqn.md"),
    ("reinforcement-learning/ppo.md", "sequential-modeling/ppo.md"),
    ("scientific-ml/pinn.md", "scientific-machine-learning/pinn.md"),
    ("scientific-ml/neural-operator.md", "scientific-machine-learning/neural-operator.md"),
]

FAILURE_MOVES: list[tuple[str, str, str]] = [
    # (failure_cases_name, problem_slug, dest_filename)
    ("overfitting-small-data.md", "small-data-learning", "overfitting-small-data.md"),
    ("small-scientific-overfitting.md", "small-data-learning", "small-scientific-overfitting.md"),
    ("clustering-instability.md", "small-data-learning", "clustering-instability.md"),
    ("gnn-over-smoothing.md", "graph-structured-data", "gnn-over-smoothing.md"),
    ("rag-enterprise-failures.md", "retrieval-intensive-systems", "rag-enterprise-failures.md"),
    ("llm-hallucination-workflows.md", "long-context-reasoning", "llm-hallucination-workflows.md"),
    ("transformer-hallucination.md", "long-context-reasoning", "transformer-hallucination.md"),
    ("rnn-gradient-collapse.md", "sequential-modeling", "rnn-gradient-collapse.md"),
    ("unstable-rl.md", "sequential-modeling", "unstable-rl.md"),
]


def ensure_dir(p: Path) -> None:
    p.mkdir(parents=True, exist_ok=True)


def move_problem_indexes() -> None:
    ps = DOCS / "problem-space"
    for slug in PROBLEM_SLUGS:
        src = ps / f"{slug}.md"
        if not src.exists():
            continue
        dest_dir = ps / slug
        ensure_dir(dest_dir)
        dest = dest_dir / "index.md"
        if dest.exists():
            continue
        shutil.move(str(src), str(dest))


def move_methods() -> None:
    for rel, dest in METHOD_MOVES:
        src = DOCS / "methods" / rel
        if not src.exists():
            continue
        slug, name = dest.split("/", 1)
        dest_dir = DOCS / "problem-space" / slug / "candidate-methods"
        ensure_dir(dest_dir)
        dest_path = dest_dir / name
        if dest_path.exists():
            continue
        shutil.move(str(src), str(dest_path))


def move_failures() -> None:
    fc = DOCS / "failure-cases"
    for fname, slug, dest_name in FAILURE_MOVES:
        src = fc / fname
        if not src.exists():
            continue
        dest_dir = DOCS / "problem-space" / slug / "failure-regions"
        ensure_dir(dest_dir)
        dest_path = dest_dir / dest_name
        if dest_path.exists():
            continue
        shutil.move(str(src), str(dest_path))


def rewrite_markdown_links(content: str, file_rel: str) -> str:
    """Best-effort global rewrites for moved tree."""
    # Old problem-space single-file links -> nested index
    for slug in PROBLEM_SLUGS:
        content = content.replace(
            f"](problem-space/{slug}.md)",
            f"](problem-space/{slug}/index.md)",
        )
        content = content.replace(
            f"](../problem-space/{slug}.md)",
            f"](../problem-space/{slug}/index.md)",
        )
        content = content.replace(
            f"]({slug}.md)",
            f"]({slug}/index.md)",
        )
        content = content.replace(
            f"](../../problem-space/{slug}.md)",
            f"](../../problem-space/{slug}/index.md)",
        )
        content = content.replace(
            f"](../problem-space/{slug}.md)",
            f"](../problem-space/{slug}/index.md)",
        )

    # failure-cases -> failure-regions under same slug when obvious
    content = re.sub(
        r"\]\(\.\./failure-cases/(overfitting-small-data\.md)\)",
        r"](../failure-regions/\1)",
        content,
    )
    content = re.sub(
        r"\]\(\.\./\.\./failure-cases/(overfitting-small-data\.md)\)",
        r"](../../failure-regions/\1)",
        content,
    )
    content = re.sub(
        r"\]\(failure-cases/(overfitting-small-data\.md)\)",
        r"](failure-regions/overfitting-small-data.md)",
        content,
    )

    # methods classical -> small-data-learning candidate-methods
    for name in [
        "linear-regression.md",
        "logistic-regression.md",
        "naive-bayes.md",
        "svm.md",
        "decision-tree.md",
        "knn.md",
        "random-forest.md",
        "gradient-boosting.md",
        "xgboost.md",
    ]:
        content = content.replace(f"](../methods/classical/{name}", f"](../candidate-methods/{name}")
        content = content.replace(f"](methods/classical/{name}", f"](problem-space/small-data-learning/candidate-methods/{name}")
        content = content.replace(f"](classical/{name}", f"](../candidate-methods/{name}")

    # deep-learning relative from classical folder was ../deep-learning/ -> sequential or low-latency
    content = content.replace(
        "](../deep-learning/transformer.md)",
        "](../../sequential-modeling/candidate-methods/transformer.md)",
    )
    content = content.replace(
        "](../deep-learning/mlp.md)",
        "](../candidate-methods/mlp.md)",
    )
    content = content.replace(
        "](../methods/deep-learning/mlp.md)",
        "](../../small-data-learning/candidate-methods/mlp.md)",
    )
    content = content.replace(
        "](../methods/deep-learning/transformer.md)",
        "](../../sequential-modeling/candidate-methods/transformer.md)",
    )
    content = content.replace(
        "](../methods/classical/gradient-boosting.md)",
        "](../../small-data-learning/candidate-methods/gradient-boosting.md)",
    )

    return content


def rewrite_all_docs() -> None:
    for path in DOCS.rglob("*.md"):
        rel = path.relative_to(DOCS).as_posix()
        text = path.read_text(encoding="utf-8")
        new = rewrite_markdown_links(text, rel)
        if new != text:
            path.write_text(new, encoding="utf-8")


def main() -> None:
    move_problem_indexes()
    move_methods()
    move_failures()
    rewrite_all_docs()


if __name__ == "__main__":
    main()
