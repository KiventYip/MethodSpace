"""Train SVM vs tree boosting baselines on a small synthetic tabular dataset."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from sklearn.metrics import accuracy_score
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

from dataset import load_split


def try_xgb():
    try:
        from xgboost import XGBClassifier

        return XGBClassifier(
            n_estimators=200,
            max_depth=3,
            learning_rate=0.08,
            subsample=0.9,
            colsample_bytree=0.9,
            reg_lambda=1.0,
            random_state=0,
            n_jobs=0,
        )
    except Exception:
        return None


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--kernel", default="rbf", choices=["linear", "rbf"])
    args = parser.parse_args()

    X_train, X_val, y_train, y_val = load_split()
    scaler = StandardScaler()
    X_train = scaler.fit_transform(X_train)
    X_val = scaler.transform(X_val)

    rows: dict[str, dict[str, float]] = {}

    svm = SVC(kernel=args.kernel, C=1.0, gamma="scale", random_state=0)
    svm.fit(X_train, y_train)
    rows[f"svm_{args.kernel}"] = {
        "train_acc": float(accuracy_score(y_train, svm.predict(X_train))),
        "val_acc": float(accuracy_score(y_val, svm.predict(X_val))),
    }

    xgb = try_xgb()
    if xgb is not None:
        xgb.fit(X_train, y_train)
        rows["xgboost"] = {
            "train_acc": float(accuracy_score(y_train, xgb.predict(X_train))),
            "val_acc": float(accuracy_score(y_val, xgb.predict(X_val))),
        }

    out = Path(__file__).resolve().parent / "artifacts"
    out.mkdir(exist_ok=True)
    (out / "metrics.json").write_text(json.dumps(rows, indent=2), encoding="utf-8")
    print(json.dumps(rows, indent=2))


if __name__ == "__main__":
    main()
