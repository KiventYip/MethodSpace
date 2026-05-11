"""Compare tree boosting vs neural baselines on a synthetic tabular dataset."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from sklearn.datasets import make_classification
from sklearn.ensemble import GradientBoostingClassifier, RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler


def try_xgb():
    try:
        from xgboost import XGBClassifier

        return XGBClassifier(
            n_estimators=200,
            max_depth=4,
            learning_rate=0.05,
            subsample=0.9,
            colsample_bytree=0.9,
            reg_lambda=1.0,
            random_state=0,
            n_jobs=0,
        )
    except Exception:
        return None


def try_torch_transformer(X_train, y_train, X_val, y_val, epochs: int = 30):
    try:
        import torch
        import torch.nn as nn
    except Exception:
        return None

    class FeatureTransformer(nn.Module):
        def __init__(self, n_features: int, d_model: int = 32, nhead: int = 4) -> None:
            super().__init__()
            self.embed = nn.Linear(1, d_model)
            enc_layer = nn.TransformerEncoderLayer(
                d_model=d_model,
                nhead=nhead,
                dim_feedforward=128,
                batch_first=True,
            )
            self.enc = nn.TransformerEncoder(enc_layer, num_layers=1)
            self.head = nn.Linear(d_model, 2)

        def forward(self, x: torch.Tensor) -> torch.Tensor:
            # x: [B, F] -> tokens [B, F, 1] -> embed [B, F, D]
            b, f = x.shape
            tok = x.view(b, f, 1)
            h = self.embed(tok)
            h = self.enc(h)
            pooled = h.mean(dim=1)
            return self.head(pooled)

    device = torch.device("cpu")
    Xtr = torch.tensor(X_train, dtype=torch.float32, device=device)
    ytr = torch.tensor(y_train, dtype=torch.long, device=device)
    Xv = torch.tensor(X_val, dtype=torch.float32, device=device)
    yv = torch.tensor(y_val, dtype=torch.long, device=device)

    model = FeatureTransformer(X_train.shape[1]).to(device)
    opt = torch.optim.AdamW(model.parameters(), lr=1e-3)
    loss_fn = nn.CrossEntropyLoss()
    for _ in range(epochs):
        model.train()
        opt.zero_grad()
        logits = model(Xtr)
        loss = loss_fn(logits, ytr)
        loss.backward()
        opt.step()
    model.eval()
    with torch.no_grad():
        pred = model(Xv).argmax(dim=-1).cpu().numpy()
    acc = float((pred == y_val).mean())
    return {"val_acc": acc, "model": "tiny-feature-transformer"}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--torch", action="store_true", help="Run optional torch transformer baseline")
    args = parser.parse_args()

    X, y = make_classification(
        n_samples=2000,
        n_features=40,
        n_informative=18,
        n_redundant=8,
        random_state=1,
    )
    X_train, X_val, y_train, y_val = train_test_split(
        X, y, test_size=0.2, random_state=0, stratify=y
    )
    scaler = StandardScaler()
    X_train = scaler.fit_transform(X_train)
    X_val = scaler.transform(X_val)

    scores: dict[str, dict[str, float]] = {}

    gb = GradientBoostingClassifier(random_state=0)
    gb.fit(X_train, y_train)
    scores["sklearn_gbrt"] = {
        "train_acc": float(gb.score(X_train, y_train)),
        "val_acc": float(gb.score(X_val, y_val)),
    }

    rf = RandomForestClassifier(n_estimators=200, random_state=0, n_jobs=-1)
    rf.fit(X_train, y_train)
    scores["random_forest"] = {
        "train_acc": float(rf.score(X_train, y_train)),
        "val_acc": float(rf.score(X_val, y_val)),
    }

    mlp = Pipeline(
        [
            ("mlp", MLPClassifier(hidden_layer_sizes=(128, 64), max_iter=200, random_state=0)),
        ]
    )
    mlp.fit(X_train, y_train)
    scores["sklearn_mlp"] = {
        "train_acc": float(mlp.score(X_train, y_train)),
        "val_acc": float(mlp.score(X_val, y_val)),
    }

    xgb = try_xgb()
    if xgb is not None:
        xgb.fit(X_train, y_train)
        scores["xgboost"] = {
            "train_acc": float(xgb.score(X_train, y_train)),
            "val_acc": float(xgb.score(X_val, y_val)),
        }

    if args.torch:
        tt = try_torch_transformer(X_train, y_train, X_val, y_val)
        if tt is not None:
            scores["tiny_torch_transformer"] = {"val_acc": tt["val_acc"], "train_acc": float("nan")}

    out = Path(__file__).resolve().parent / "artifacts"
    out.mkdir(exist_ok=True)
    (out / "metrics.json").write_text(json.dumps(scores, indent=2), encoding="utf-8")
    print(json.dumps(scores, indent=2))


if __name__ == "__main__":
    main()
