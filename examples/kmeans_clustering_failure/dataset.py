"""Anisotropic blobs: K-Means assumes spherical groups; scaling matters."""

from __future__ import annotations

import numpy as np
from sklearn.datasets import make_blobs


def make_anisotropic(n_samples: int = 600, random_state: int = 0):
    rng = np.random.RandomState(random_state)
    X, y = make_blobs(
        n_samples=n_samples,
        centers=3,
        n_features=2,
        random_state=random_state,
    )
    # Stretch x1 to break spherical assumption
    T = np.array([[3.0, 0.0], [0.0, 0.35]])
    X = X @ T.T
    # shuffle class colors irrelevant for clustering
    return X, y
