"""Common evaluation metrics for tabular / classification examples."""

from __future__ import annotations

import numpy as np
from sklearn import metrics


def classification_report_dict(y_true: np.ndarray, y_pred: np.ndarray) -> dict:
    """Return sklearn classification report as dict (for JSON logging)."""
    return metrics.classification_report(
        y_true, y_pred, output_dict=True, zero_division=0
    )


def rmse(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    return float(np.sqrt(metrics.mean_squared_error(y_true, y_pred)))
