"""Compare small CNN vs MLP on 8x8 digits (spatial structure vs flattened)."""

from __future__ import annotations

import json
from pathlib import Path

from sklearn.metrics import accuracy_score
from sklearn.neural_network import MLPClassifier
from sklearn.preprocessing import StandardScaler

from dataset import load_split


def train_sklearn_mlp(X_train, X_val, y_train, y_val):
    mlp = MLPClassifier(
        hidden_layer_sizes=(128, 64),
        max_iter=400,
        random_state=0,
        alpha=1e-3,
    )
    mlp.fit(X_train, y_train)
    return {
        "train_acc": float(mlp.score(X_train, y_train)),
        "val_acc": float(mlp.score(X_val, y_val)),
    }


def train_torch_cnn_mlp(X_train_img, X_val_img, y_train, y_val, X_train_flat, X_val_flat):
    try:
        import torch
        import torch.nn as nn
    except Exception:
        return None

    class SmallCNN(nn.Module):
        def __init__(self) -> None:
            super().__init__()
            self.net = nn.Sequential(
                nn.Conv2d(1, 16, 3, padding=1),
                nn.ReLU(),
                nn.MaxPool2d(2),
                nn.Conv2d(16, 32, 3, padding=1),
                nn.ReLU(),
                nn.AdaptiveAvgPool2d(1),
            )
            self.fc = nn.Linear(32, 10)

        def forward(self, x: torch.Tensor) -> torch.Tensor:
            h = self.net(x).flatten(1)
            return self.fc(h)

    class FlatMLP(nn.Module):
        def __init__(self) -> None:
            super().__init__()
            self.fc = nn.Sequential(
                nn.Linear(64, 128),
                nn.ReLU(),
                nn.Linear(128, 64),
                nn.ReLU(),
                nn.Linear(64, 10),
            )

        def forward(self, x: torch.Tensor) -> torch.Tensor:
            return self.fc(x)

    device = torch.device("cpu")
    Xtr_i = torch.tensor(X_train_img, device=device)
    Xva_i = torch.tensor(X_val_img, device=device)
    Xtr_f = torch.tensor(X_train_flat, device=device)
    Xva_f = torch.tensor(X_val_flat, device=device)
    ytr = torch.tensor(y_train, dtype=torch.long, device=device)
    yva = torch.tensor(y_val, dtype=torch.long, device=device)

    def run_model(model, tr_x, va_x, epochs: int = 150, lr: float = 1e-3):
        opt = torch.optim.AdamW(model.parameters(), lr=lr)
        loss_fn = nn.CrossEntropyLoss()
        for _ in range(epochs):
            model.train()
            opt.zero_grad()
            loss = loss_fn(model(tr_x), ytr)
            loss.backward()
            opt.step()
        model.eval()
        with torch.no_grad():
            pred_va = model(va_x).argmax(-1).cpu().numpy()
            pred_tr = model(tr_x).argmax(-1).cpu().numpy()
        return float(accuracy_score(y_train, pred_tr)), float(accuracy_score(y_val, pred_va))

    cnn = SmallCNN().to(device)
    mlp_t = FlatMLP().to(device)
    cnn_tr, cnn_va = run_model(cnn, Xtr_i, Xva_i)
    mlp_tr, mlp_va = run_model(mlp_t, Xtr_f, Xva_f)
    return {
        "torch_cnn": {"train_acc": cnn_tr, "val_acc": cnn_va},
        "torch_flat_mlp": {"train_acc": mlp_tr, "val_acc": mlp_va},
    }


def main() -> None:
    X_train, X_val, y_train, y_val = load_split()
    flat_train = X_train.reshape(len(X_train), -1)
    flat_val = X_val.reshape(len(X_val), -1)
    scaler = StandardScaler()
    flat_train_s = scaler.fit_transform(flat_train)
    flat_val_s = scaler.transform(flat_val)
    img_train = flat_train_s.reshape(-1, 1, 8, 8)
    img_val = flat_val_s.reshape(-1, 1, 8, 8)

    scores: dict[str, dict[str, float]] = {}
    scores["sklearn_mlp_on_flattened"] = train_sklearn_mlp(flat_train_s, flat_val_s, y_train, y_val)

    torch_scores = train_torch_cnn_mlp(img_train, img_val, y_train, y_val, flat_train_s, flat_val_s)
    if torch_scores is not None:
        scores.update(torch_scores)

    out = Path(__file__).resolve().parent / "artifacts"
    out.mkdir(exist_ok=True)
    (out / "metrics.json").write_text(json.dumps(scores, indent=2), encoding="utf-8")
    print(json.dumps(scores, indent=2))


if __name__ == "__main__":
    main()
