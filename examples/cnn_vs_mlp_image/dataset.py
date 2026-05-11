"""Load 8x8 digits: images [N,1,8,8] and flattened [N,64] — split raw, scale on train only in train.py."""

from __future__ import annotations

from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split


def load_split(random_state: int = 0, test_size: float = 0.2):
    digits = load_digits()
    X = digits.images.astype("float32")  # [N,8,8]
    y = digits.target
    X_train, X_val, y_train, y_val = train_test_split(
        X, y, test_size=test_size, random_state=random_state, stratify=y
    )
    return X_train, X_val, y_train, y_val
