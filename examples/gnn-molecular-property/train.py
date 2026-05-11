"""Minimal GNN vs MLP baseline on synthetic graph classification (Torch required)."""

from __future__ import annotations

import json
import random
from pathlib import Path

import numpy as np

try:
    import torch
    import torch.nn as nn
    import torch.nn.functional as F
except ImportError as e:  # pragma: no cover
    raise SystemExit("Install torch: pip install -e \".[gnn]\"") from e


def set_seed(seed: int) -> None:
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)


def random_graph(n_nodes: int, p_edge: float, rng: random.Random) -> tuple[torch.Tensor, torch.Tensor]:
    """Undirected edge index of shape [2, E] (duplicated both directions)."""
    edges: list[tuple[int, int]] = []
    for i in range(n_nodes):
        for j in range(i + 1, n_nodes):
            if rng.random() < p_edge:
                edges.append((i, j))
                edges.append((j, i))
    if not edges:
        return torch.empty((2, 0), dtype=torch.long), torch.zeros(n_nodes, 16)
    ei = torch.tensor(edges, dtype=torch.long).t().contiguous()
    x = torch.randn(n_nodes, 16)
    return ei, x


class TinyGCN(nn.Module):
    def __init__(self, in_dim: int = 16, hidden: int = 32) -> None:
        super().__init__()
        self.lin1 = nn.Linear(in_dim, hidden)
        self.lin2 = nn.Linear(hidden, hidden)
        self.head = nn.Linear(hidden, 2)

    def forward(self, x: torch.Tensor, edge_index: torch.Tensor) -> torch.Tensor:
        if edge_index.numel() == 0:
            h = torch.relu(self.lin1(x))
        else:
            row, col = edge_index
            deg = torch.bincount(row, minlength=x.size(0)).float().clamp(min=1.0).unsqueeze(-1)
            neigh = torch.zeros_like(x)
            neigh.index_add_(0, row, x[col])
            agg = neigh / deg
            h = torch.relu(self.lin1(agg + x))
        h = torch.relu(self.lin2(h))
        return self.head(h.mean(dim=0, keepdim=True))


class TinyMLP(nn.Module):
    def __init__(self, in_dim: int = 16, hidden: int = 32) -> None:
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(in_dim, hidden),
            nn.ReLU(),
            nn.Linear(hidden, hidden),
            nn.ReLU(),
            nn.Linear(hidden, 2),
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.net(x.mean(dim=0, keepdim=True))


def graph_label(rng: random.Random) -> tuple[float, int, int]:
    # Prefer denser graphs -> class 1 (synthetic rule)
    p = 0.15 if rng.random() < 0.5 else 0.35
    n = rng.randint(8, 18)
    return p, n, (1 if p > 0.22 else 0)


def main() -> None:
    set_seed(0)
    rng = random.Random(0)
    graphs: list[tuple[torch.Tensor, torch.Tensor, int]] = []
    for _ in range(320):
        p, n, y = graph_label(rng)
        ei, x = random_graph(n, p, rng)
        graphs.append((ei, x, y))

    split = int(0.8 * len(graphs))
    train_g = graphs[:split]
    val_g = graphs[split:]

    def run_model(name: str, model: nn.Module) -> dict[str, float]:
        opt = torch.optim.Adam(model.parameters(), lr=1e-2)
        for _ in range(25):
            model.train()
            for ei, x, y in train_g:
                opt.zero_grad()
                logits = model(x, ei) if name == "gcn" else model(x)
                loss = F.cross_entropy(logits, torch.tensor([y]))
                loss.backward()
                opt.step()
        model.eval()
        correct = 0
        total = 0
        with torch.no_grad():
            for ei, x, y in val_g:
                logits = model(x, ei) if name == "gcn" else model(x)
                pred = int(logits.argmax(dim=-1).item())
                correct += int(pred == y)
                total += 1
        return {"val_acc": float(correct / max(total, 1))}

    gcn = TinyGCN()
    mlp = TinyMLP()
    scores = {"gcn": run_model("gcn", gcn), "mlp_baseline": run_model("mlp", mlp)}

    out = Path(__file__).resolve().parent / "artifacts"
    out.mkdir(exist_ok=True)
    (out / "metrics.json").write_text(json.dumps(scores, indent=2), encoding="utf-8")
    print(json.dumps(scores, indent=2))


if __name__ == "__main__":
    main()
