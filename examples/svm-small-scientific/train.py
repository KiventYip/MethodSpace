"""Train SVM baselines on a small synthetic scientific-style tabular dataset."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
from sklearn.datasets import make_classification
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC


def main() -> None:
    rng = np.random.default_rng(42)
    X, y = make_classification(
        n_samples=240,
        n_features=32,
        n_informative=12,
        n_redundant=6,
        random_state=int(rng.integers(0, 1_000_000)),
    )
    X_train, X_val, y_train, y_val = train_test_split(
        X, y, test_size=0.25, random_state=0, stratify=y
    )

    models = {
        "svm_rbf": Pipeline(
            [
                ("scaler", StandardScaler()),
                ("svc", SVC(kernel="rbf", C=1.0, gamma="scale")),
            ]
        ),
        "svm_linear": Pipeline(
            [
                ("scaler", StandardScaler()),
                ("svc", SVC(kernel="linear", C=1.0)),
            ]
        ),
        "logreg": Pipeline(
            [
                ("scaler", StandardScaler()),
                ("clf", LogisticRegression(max_iter=200)),
            ]
        ),
    }

    out_dir = Path(__file__).resolve().parent / "artifacts"
    out_dir.mkdir(exist_ok=True)

    scores: dict[str, dict[str, float]] = {}
    for name, model in models.items():
        model.fit(X_train, y_train)
        train_acc = float(model.score(X_train, y_train))
        val_acc = float(model.score(X_val, y_val))
        scores[name] = {"train_acc": train_acc, "val_acc": val_acc}

    payload = {"scores": scores, "n_train": int(len(X_train)), "n_val": int(len(X_val))}
    (out_dir / "metrics.json").write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()
