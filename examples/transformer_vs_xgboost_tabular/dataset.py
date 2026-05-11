"""Synthetic tabular classification (no external files)."""

from __future__ import annotations

from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split


def load_split(*, n_samples: int = 2500, random_state: int = 1):
    X, y = make_classification(
        n_samples=n_samples,
        n_features=40,
        n_informative=18,
        n_redundant=8,
        random_state=random_state,
    )
    return train_test_split(X, y, test_size=0.2, random_state=0, stratify=y)
