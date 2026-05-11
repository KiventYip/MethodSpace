"""Tiny feature-as-token Transformer vs XGBoost on synthetic tabular data."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from sklearn.ensemble import GradientBoostingClassifier
from sklearn.metrics import accuracy_score
from sklearn.preprocessing import StandardScaler

from dataset import load_split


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


def try_torch_transformer(X_train, y_train, X_val, y_val, epochs: int = 35):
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
    return float(accuracy_score(y_val, pred))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--torch", action="store_true")
    args = parser.parse_args()

    X_train, X_val, y_train, y_val = load_split()
    scaler = StandardScaler()
    X_train = scaler.fit_transform(X_train)
    X_val = scaler.transform(X_val)

    scores: dict[str, dict[str, float]] = {}

    gb = GradientBoostingClassifier(random_state=0)
    gb.fit(X_train, y_train)
    scores["sklearn_gbrt_baseline"] = {
        "train_acc": float(gb.score(X_train, y_train)),
        "val_acc": float(gb.score(X_val, y_val)),
    }

    xgb = try_xgb()
    if xgb is not None:
        xgb.fit(X_train, y_train)
        scores["xgboost"] = {
            "train_acc": float(xgb.score(X_train, y_train)),
            "val_acc": float(xgb.score(X_val, y_val)),
        }

    if args.torch:
        acc = try_torch_transformer(X_train, y_train, X_val, y_val)
        if acc is not None:
            scores["tiny_feature_transformer"] = {"train_acc": float("nan"), "val_acc": acc}

    out = Path(__file__).resolve().parent / "artifacts"
    out.mkdir(exist_ok=True)
    (out / "metrics.json").write_text(json.dumps(scores, indent=2), encoding="utf-8")
    print(json.dumps(scores, indent=2))


if __name__ == "__main__":
    main()
