"""Normalize internal links after problem-centric migration. Run from repo root."""

from __future__ import annotations

import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"


def fix_text(path: Path, text: str) -> str:
    rel = path.relative_to(DOCS).as_posix()
    original = text

    def rp(dest_posix: str) -> str:
        return os.path.relpath(DOCS / dest_posix, path.parent).replace("\\", "/")

    # Remove erroneous duplicate problem-space prefix from migration
    text = text.replace("](../../problem-space/", "](../../")
    text = text.replace("](../problem-space/", "../")

    # failure-cases/*.md -> problem-space/<slug>/failure-regions/*.md (absolute from docs/)
    fc_map = {
        "overfitting-small-data.md": "problem-space/small-data-learning/failure-regions/overfitting-small-data.md",
        "small-scientific-overfitting.md": "problem-space/small-data-learning/failure-regions/small-scientific-overfitting.md",
        "clustering-instability.md": "problem-space/small-data-learning/failure-regions/clustering-instability.md",
        "gnn-over-smoothing.md": "problem-space/graph-structured-data/failure-regions/gnn-over-smoothing.md",
        "rag-enterprise-failures.md": "problem-space/retrieval-intensive-systems/failure-regions/rag-enterprise-failures.md",
        "llm-hallucination-workflows.md": "problem-space/long-context-reasoning/failure-regions/llm-hallucination-workflows.md",
        "transformer-hallucination.md": "problem-space/long-context-reasoning/failure-regions/transformer-hallucination.md",
        "rnn-gradient-collapse.md": "problem-space/sequential-modeling/failure-regions/rnn-gradient-collapse.md",
        "unstable-rl.md": "problem-space/sequential-modeling/failure-regions/unstable-rl.md",
    }

    for fname, dest in fc_map.items():
        text = re.sub(
            rf"\]\(\.\./failure-cases/{re.escape(fname)}\)",
            lambda m, d=dest: "](" + rp(d) + ")",
            text,
        )
        text = re.sub(
            rf"\]\(failure-cases/{re.escape(fname)}\)",
            lambda m, d=dest: "](" + rp(d) + ")",
            text,
        )

    # methods/* paths -> problem-space targets
    method_map = {
        "methods/classical/linear-regression.md": "problem-space/small-data-learning/candidate-methods/linear-regression.md",
        "methods/classical/logistic-regression.md": "problem-space/small-data-learning/candidate-methods/logistic-regression.md",
        "methods/classical/naive-bayes.md": "problem-space/small-data-learning/candidate-methods/naive-bayes.md",
        "methods/classical/svm.md": "problem-space/small-data-learning/candidate-methods/svm.md",
        "methods/classical/decision-tree.md": "problem-space/small-data-learning/candidate-methods/decision-tree.md",
        "methods/classical/knn.md": "problem-space/small-data-learning/candidate-methods/knn.md",
        "methods/classical/random-forest.md": "problem-space/small-data-learning/candidate-methods/random-forest.md",
        "methods/classical/gradient-boosting.md": "problem-space/small-data-learning/candidate-methods/gradient-boosting.md",
        "methods/classical/xgboost.md": "problem-space/small-data-learning/candidate-methods/xgboost.md",
        "methods/unsupervised/index.md": "problem-space/small-data-learning/candidate-methods/unsupervised-methods-index.md",
        "methods/unsupervised/k-means.md": "problem-space/small-data-learning/candidate-methods/k-means.md",
        "methods/unsupervised/hierarchical-clustering.md": "problem-space/small-data-learning/candidate-methods/hierarchical-clustering.md",
        "methods/unsupervised/dbscan.md": "problem-space/small-data-learning/candidate-methods/dbscan.md",
        "methods/unsupervised/pca.md": "problem-space/small-data-learning/candidate-methods/pca.md",
        "methods/deep-learning/mlp.md": "problem-space/small-data-learning/candidate-methods/mlp.md",
        "methods/deep-learning/cnn.md": "problem-space/low-latency-inference/candidate-methods/cnn.md",
        "methods/deep-learning/autoencoder.md": "problem-space/small-data-learning/candidate-methods/autoencoder.md",
        "methods/deep-learning/rnn.md": "problem-space/sequential-modeling/candidate-methods/rnn.md",
        "methods/deep-learning/transformer.md": "problem-space/sequential-modeling/candidate-methods/transformer.md",
        "methods/deep-learning/gnn.md": "problem-space/graph-structured-data/candidate-methods/gnn.md",
        "methods/reinforcement-learning/dqn.md": "problem-space/sequential-modeling/candidate-methods/dqn.md",
        "methods/reinforcement-learning/ppo.md": "problem-space/sequential-modeling/candidate-methods/ppo.md",
        "methods/scientific-ml/pinn.md": "problem-space/scientific-machine-learning/candidate-methods/pinn.md",
        "methods/scientific-ml/neural-operator.md": "problem-space/scientific-machine-learning/candidate-methods/neural-operator.md",
    }

    for old, dest in method_map.items():
        # ](../methods/...) or ](methods/...) or ](../../methods/...)
        for prefix in ("../methods/", "../../methods/", "methods/"):
            needle = f"]({prefix}{old[len('methods/'):]})"
            if needle in text:
                text = text.replace(needle, f"]({rp(dest)})")

    # Wrong rewrites: ../candidate-methods from decision-protocols (should be problem-space/...)
    if rel.startswith("decision-protocols/"):
        text = text.replace(
            "](../candidate-methods/",
            "](../problem-space/small-data-learning/candidate-methods/",
        )
        text = text.replace(
            "](failure-regions.md#overfitting-small-data)",
            "](../problem-space/small-data-learning/failure-regions.md#overfitting-small-data)",
        )

    # baseline-method-atlas wrong ../failure-regions -> small-data overfitting path
    if rel == "decision-protocols/baseline-method-atlas.md":
        text = text.replace(
            "](failure-regions.md#overfitting-small-data)",
            "](../problem-space/small-data-learning/failure-regions.md#overfitting-small-data)",
        )

    # engineering-constraints: ../../sequential-modeling -> ../sequential-modeling (from engineering-constraints/)
    if rel.startswith("engineering-constraints/"):
        text = text.replace(
            "](../../sequential-modeling/",
            "](../sequential-modeling/",
        )

    # domain-applications materials-science ../candidate-methods -> problem-space path
    if rel.startswith("domain-applications/"):
        text = text.replace(
            "](candidate-methods.md#svm)",
            "](../problem-space/small-data-learning/candidate-methods.md#svm)",
        )

    # problem-space/*/index.md : ../failure-cases -> ./failure-regions (same slug directory)
    m = re.match(r"problem-space/([^/]+)/index\.md$", rel)
    if m:
        slug = m.group(1)
        local_failures = {
            "graph-structured-data": ["gnn-over-smoothing.md"],
            "small-data-learning": [
                "overfitting-small-data.md",
                "small-scientific-overfitting.md",
                "clustering-instability.md",
            ],
            "retrieval-intensive-systems": ["rag-enterprise-failures.md", "llm-hallucination-workflows.md"],
            "long-context-reasoning": [
                "llm-hallucination-workflows.md",
                "transformer-hallucination.md",
                "rag-enterprise-failures.md",
            ],
            "sequential-modeling": [
                "rnn-gradient-collapse.md",
                "unstable-rl.md",
            ],
            "topology-sensitive-problems": ["gnn-over-smoothing.md"],
            "uncertainty-aware-learning": ["small-scientific-overfitting.md"],
        }
        for fn in local_failures.get(slug, []):
            text = text.replace(f"](../failure-cases/{fn})", f"](failure-regions/{fn})")
        text = text.replace("](../methods/", "](candidate-methods/")
        text = text.replace("](../engineering-constraints/", "](../../engineering-constraints/")
        text = text.replace("](../decision-protocols/", "](../../decision-protocols/")
        text = text.replace("](../validation/", "](../../validation/")
        text = text.replace("](../scientific-ml/", "](../../scientific-ml/")
        text = text.replace("](../llm-systems/", "](../../llm-systems/")
        text = text.replace("](../candidate-methods/", "](candidate-methods/")
        # sibling problem index without ../
        text = re.sub(
            r"\]\(([a-z0-9-]+)/index\.md\)",
            r"](../\1/index.md)",
            text,
        )

    # candidate-methods: depth fixes
    if "/candidate-methods/" in rel:
        text = text.replace("../../failure-regions/", "../failure-regions/")
        text = text.replace("../../failure-cases/", "../failure-regions/")
        text = text.replace("../../engineering-constraints/", "../../../engineering-constraints/")
        text = text.replace("../../decision-protocols/", "../../../decision-protocols/")
        text = text.replace("../unsupervised/", "")
        text = text.replace("../deep-learning/", "")
        text = text.replace("../classical/", "../")  # xgboost in transformer - fix to small-data
        text = text.replace("](../classical/xgboost.md)", "](../../small-data-learning/candidate-methods.md#xgboost)")
        # transformer cnn in sequential - points to low-latency cnn
        if "sequential-modeling/candidate-methods/transformer.md" in rel:
            text = text.replace(
                "](cnn.md)",
                "](../../low-latency-inference/candidate-methods.md#cnn)",
            )
        if "small-data-learning/candidate-methods/mlp.md" in rel:
            text = text.replace(
                "](cnn.md)",
                "](../../low-latency-inference/candidate-methods.md#cnn)",
            )

    # failure-regions under problem-space
    if re.match(r"problem-space/[^/]+/failure-regions/", rel):
        text = text.replace("../methods/unsupervised/", "../candidate-methods/")
        text = text.replace("../methods/deep-learning/", "../candidate-methods/")
        text = text.replace("../methods/reinforcement-learning/", "../candidate-methods/")
        text = text.replace("../methods/scientific-ml/", "../candidate-methods/")
        text = text.replace("../problem-space/", "../")
        text = text.replace("](../decision-protocols/", "](../../decision-protocols/")
        text = text.replace("](../engineering-constraints/", "](../../engineering-constraints/")
        text = text.replace("](../llm-systems/", "](../../llm-systems/")
        text = text.replace("](../scientific-ml/", "](../../scientific-ml/")

    # low-latency cnn: mlp in small-data
    if rel == "problem-space/low-latency-inference/candidate-methods/cnn.md":
        text = text.replace(
            "](mlp.md)",
            "](../../small-data-learning/candidate-methods.md#mlp)",
        )
        text = text.replace(
            "](gnn.md)",
            "](../../graph-structured-data/candidate-methods.md#gnn)",
        )
        text = text.replace(
            "](../../engineering-constraints/large-scale-training.md)",
            "](../../../engineering-constraints/large-scale-training.md)",
        )
        text = text.replace(
            "](../../problem-space/multimodal-learning/index.md)",
            "](../../multimodal-learning/index.md)",
        )

    # multimodal index
    if rel == "problem-space/multimodal-learning/index.md":
        text = text.replace(
            "](../../sequential-modeling/candidate-methods.md#transformer)",
            "](../sequential-modeling/candidate-methods.md#transformer)",
        )
        text = text.replace(
            "](long-context-reasoning/index.md)",
            "](../long-context-reasoning/index.md)",
        )
        text = text.replace(
            "](../engineering-constraints/observability-and-evaluation.md)",
            "](../../engineering-constraints/observability-and-evaluation.md)",
        )

    # scientific-ml index wrong path
    if rel == "problem-space/scientific-machine-learning/index.md":
        text = text.replace(
            "](failure-regions.md#overfitting-small-data)",
            "](../small-data-learning/failure-regions.md#overfitting-small-data)",
        )
        text = text.replace("](../methods/scientific-ml/", "](candidate-methods/")
        text = text.replace("](../decision-protocols/", "](../../decision-protocols/")
        text = text.replace("](../validation/", "](../../validation/")
        text = text.replace("](../scientific-ml/", "](../../scientific-ml/")
        text = text.replace(
            "](scientific-simulation/index.md)",
            "](../scientific-simulation/index.md)",
        )

    # scientific-ml pde inverse experimental - methods links
    if rel.startswith("scientific-ml/"):
        for _old, dest in method_map.items():
            if "scientific-ml" in _old:
                short = f"]({_old})"
                if short in text:
                    text = text.replace(short, f"]({rp(dest)})")

    # neural-operator / pinn under scientific-machine-learning/candidate-methods
    if "scientific-machine-learning/candidate-methods" in rel:
        text = text.replace("](../../scientific-ml/", "](../../../scientific-ml/")
        text = text.replace("](../../problem-space/scientific-simulation", "](../../scientific-simulation")
        text = text.replace("](../../decision-protocols/", "](../../../decision-protocols/")

    # sequential modeling index
    if rel == "problem-space/sequential-modeling/index.md":
        text = text.replace("](../failure-cases/", "](failure-regions/")
        text = text.replace("](../methods/deep-learning/rnn.md)", "](candidate-methods.md#rnn)")
        text = text.replace(
            "](../../sequential-modeling/candidate-methods.md#transformer)",
            "](candidate-methods.md#transformer)",
        )
        text = text.replace("](../decision-protocols/", "](../../decision-protocols/")
        text = text.replace(
            "](long-context-reasoning/index.md)",
            "](../long-context-reasoning/index.md)",
        )

    # long-context index
    if rel == "problem-space/long-context-reasoning/index.md":
        text = text.replace("](../failure-cases/", "](failure-regions/")
        text = text.replace("](../methods/llm-systems/", "](../../methods/llm-systems/")
        text = text.replace("](../llm-systems/", "](../../llm-systems/")
        text = text.replace("](../decision-protocols/", "](../../decision-protocols/")

    # retrieval index
    if rel == "problem-space/retrieval-intensive-systems/index.md":
        text = text.replace("](../failure-cases/", "](failure-regions/")
        text = text.replace("](../llm-systems/", "](../../llm-systems/")
        text = text.replace(
            "](long-context-reasoning/index.md)",
            "](../long-context-reasoning/index.md)",
        )
        text = text.replace(
            "](../failure-cases/llm-hallucination-workflows.md)",
            "](../long-context-reasoning/failure-regions.md#llm-hallucination-workflows)",
        )

    # retrieval failure rag-enterprise
    if rel == "problem-space/retrieval-intensive-systems/failure-regions/rag-enterprise-failures.md":
        text = text.replace("](../llm-systems/", "](../../../llm-systems/")
        text = text.replace("](../problem-space/retrieval-intensive-systems/index.md)", "](../index.md)")
        text = text.replace(
            "](../engineering-constraints/observability-and-evaluation.md)",
            "](../../../engineering-constraints/observability-and-evaluation.md)",
        )

    # long-context failure llm workflows
    if rel == "problem-space/long-context-reasoning/failure-regions/llm-hallucination-workflows.md":
        text = text.replace("(../llm-systems/when-not-to-use-llms.md)", "(../../../llm-systems/when-not-to-use-llms.md)")
        text = text.replace(
            "](rag-enterprise-failures.md)",
            "](../../retrieval-intensive-systems/failure-regions.md#rag-enterprise-failures)",
        )
        text = text.replace(
            "](../engineering-constraints/safety-and-compliance.md)",
            "](../../../engineering-constraints/safety-and-compliance.md)",
        )

    if rel == "problem-space/long-context-reasoning/failure-regions/transformer-hallucination.md":
        text = text.replace(
            "](../decision-protocols/when-llms-unnecessary.md)",
            "](../../../decision-protocols/when-llms-unnecessary.md)",
        )

    # low-latency index
    if rel == "problem-space/low-latency-inference/index.md":
        text = text.replace("(../engineering-constraints/", "](../../engineering-constraints/")
        text = text.replace("(../decision-protocols/", "](../../decision-protocols/")
        text = text.replace("(../llm-systems/", "](../../llm-systems/")

    # scientific-simulation index
    if rel == "problem-space/scientific-simulation/index.md":
        text = text.replace("(../methods/scientific-ml/", "](../scientific-machine-learning/candidate-methods/")
        text = text.replace("(../decision-protocols/", "](../../decision-protocols/")

    # uncertainty index
    if rel == "problem-space/uncertainty-aware-learning/index.md":
        text = text.replace("(../candidate-methods/", "](../small-data-learning/candidate-methods/")
        text = text.replace("(../engineering-constraints/", "](../../engineering-constraints/")
        text = text.replace("(../failure-cases/", "](../small-data-learning/failure-regions/")

    # topology index
    if rel == "problem-space/topology-sensitive-problems/index.md":
        text = text.replace("(../failure-cases/gnn-over-smoothing.md)", "](../graph-structured-data/failure-regions.md#gnn-over-smoothing)")
        text = text.replace("(../methods/deep-learning/gnn.md)", "](../graph-structured-data/candidate-methods.md#gnn)")
        text = text.replace(
            "](graph-structured-data/index.md)",
            "](../graph-structured-data/index.md)",
        )
        text = text.replace(
            "](scientific-simulation/index.md)",
            "](../scientific-simulation/index.md)",
        )

    # failure-cases/index.md — hub
    if rel == "failure-cases/index.md":
        for fname, dest in fc_map.items():
            text = text.replace(f"]({fname})", f"](../{dest})")

    # methods/index.md — redirect attic
    if rel == "methods/index.md":
        text = text.replace("](../candidate-methods/", "](../problem-space/small-data-learning/candidate-methods/")
        text = text.replace("](unsupervised/", "](../problem-space/small-data-learning/candidate-methods/")
        text = text.replace("](deep-learning/", "](../problem-space/small-data-learning/candidate-methods/")
        text = text.replace("](reinforcement-learning/", "](../sequential-modeling/candidate-methods/")
        text = text.replace("](scientific-ml/", "](../scientific-machine-learning/candidate-methods/")
        # cnn special
        text = text.replace(
            "](../problem-space/small-data-learning/candidate-methods.md#cnn)",
            "](../problem-space/low-latency-inference/candidate-methods.md#cnn)",
        )
        text = text.replace(
            "](../problem-space/small-data-learning/candidate-methods.md#rnn)",
            "](../sequential-modeling/candidate-methods.md#rnn)",
        )
        text = text.replace(
            "](../problem-space/small-data-learning/candidate-methods.md#transformer)",
            "](../sequential-modeling/candidate-methods.md#transformer)",
        )
        text = text.replace(
            "](../problem-space/small-data-learning/candidate-methods.md#gnn)",
            "](../graph-structured-data/candidate-methods.md#gnn)",
        )
        text = text.replace(
            "](../problem-space/small-data-learning/candidate-methods.md#dqn)",
            "](../sequential-modeling/candidate-methods.md#dqn)",
        )
        text = text.replace(
            "](../problem-space/small-data-learning/candidate-methods.md#ppo)",
            "](../sequential-modeling/candidate-methods.md#ppo)",
        )

    # llm-systems pages
    if rel.startswith("llm-systems/"):
        for fname, dest in fc_map.items():
            if "rag" in fname or "llm" in fname:
                text = re.sub(
                    rf"\]\(\.\./failure-cases/{re.escape(fname)}\)",
                    lambda m, d=dest: "](" + rp(d) + ")",
                    text,
                )

    # methods/llm-systems fix failure link
    if rel.startswith("methods/llm-systems/"):
        text = text.replace(
            "](../../failure-cases/llm-hallucination-workflows.md)",
            "](../../problem-space/long-context-reasoning/failure-regions.md#llm-hallucination-workflows)",
        )

    # dqn ppo rnn transformer sequential candidate-methods failure + engineering
    if rel.startswith("problem-space/sequential-modeling/candidate-methods/"):
        text = text.replace("../../failure-cases/unstable-rl.md", "../failure-regions/unstable-rl.md")
        text = text.replace("../../failure-cases/rnn-gradient-collapse.md", "../failure-regions/rnn-gradient-collapse.md")
        text = text.replace("../../failure-cases/transformer-hallucination.md", "../failure-regions/transformer-hallucination.md")
        text = text.replace(
            "](../../engineering-constraints/observability-and-evaluation.md)",
            "](../../../engineering-constraints/observability-and-evaluation.md)",
        )
        text = text.replace(
            "](../../engineering-constraints/safety-and-compliance.md)",
            "](../../../engineering-constraints/safety-and-compliance.md)",
        )
        text = text.replace(
            "](../../problem-space/sequential-modeling/index.md)",
            "](../index.md)",
        )
        text = text.replace(
            "](../../problem-space/long-context-reasoning/index.md)",
            "](../../long-context-reasoning/index.md)",
        )
        text = text.replace(
            "](../../decision-protocols/when-llms-unnecessary.md)",
            "](../../../decision-protocols/when-llms-unnecessary.md)",
        )

    # sequential failure regions
    if rel.startswith("problem-space/sequential-modeling/failure-regions/"):
        text = text.replace("../methods/deep-learning/rnn.md", "../candidate-methods/rnn.md")
        text = text.replace("../methods/reinforcement-learning/dqn.md", "../candidate-methods/dqn.md")
        text = text.replace("../methods/reinforcement-learning/ppo.md", "../candidate-methods/ppo.md")
        text = text.replace("../problem-space/sequential-modeling/index.md", "../index.md")
        text = text.replace(
            "../engineering-constraints/observability-and-evaluation.md",
            "../../../engineering-constraints/observability-and-evaluation.md",
        )

    # graph gnn candidate-methods
    if rel == "problem-space/graph-structured-data/candidate-methods/gnn.md":
        text = text.replace("../../failure-cases/gnn-over-smoothing.md", "../failure-regions/gnn-over-smoothing.md")
        text = text.replace("../../problem-space/graph-structured-data/index.md", "../index.md")
        text = text.replace(
            "../../problem-space/topology-sensitive-problems/index.md",
            "../../topology-sensitive-problems/index.md",
        )

    # graph failure gnn-over-smoothing
    if rel == "problem-space/graph-structured-data/failure-regions/gnn-over-smoothing.md":
        text = text.replace("../methods/deep-learning/gnn.md", "../candidate-methods/gnn.md")
        text = text.replace("../problem-space/graph-structured-data/index.md", "../index.md")
        text = text.replace(
            "../problem-space/topology-sensitive-problems/index.md",
            "../../topology-sensitive-problems/index.md",
        )

    # small-data-learning failure overfitting link to decision-protocols
    if rel == "problem-space/small-data-learning/failure-regions/overfitting-small-data.md":
        text = text.replace(
            "](../decision-protocols/small-data-regime.md)",
            "](../../../decision-protocols/small-data-regime.md)",
        )

    if rel == "problem-space/small-data-learning/failure-regions/small-scientific-overfitting.md":
        text = text.replace("../problem-space/small-data-learning/index.md", "../index.md")
        text = text.replace(
            "](../decision-protocols/classical-vs-deep.md)",
            "](../../../decision-protocols/classical-vs-deep.md)",
        )

    if rel == "problem-space/small-data-learning/failure-regions/clustering-instability.md":
        text = text.replace("../methods/unsupervised/k-means.md", "../candidate-methods/k-means.md")
        text = text.replace("../methods/unsupervised/dbscan.md", "../candidate-methods/dbscan.md")

    return text if text != original else text


def main() -> None:
    for path in sorted(DOCS.rglob("*.md")):
        text = path.read_text(encoding="utf-8")
        new = fix_text(path, text)
        if new != text:
            path.write_text(new, encoding="utf-8")


if __name__ == "__main__":
    main()
