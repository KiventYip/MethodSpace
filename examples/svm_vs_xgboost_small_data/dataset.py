"""Synthetic small-tabular dataset for SVM vs boosting comparison (no external files)."""

from __future__ import annotations

from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split


def load_split(*, n_samples: int = 600, random_state: int = 0):
    X, y = make_classification(
        n_samples=n_samples,
        n_features=24,
        n_informative=12,
        n_redundant=4,
        n_clusters_per_class=1,
        flip_y=0.03,
        class_sep=0.9,
        random_state=random_state,
    )
    return train_test_split(X, y, test_size=0.25, random_state=random_state, stratify=y)
