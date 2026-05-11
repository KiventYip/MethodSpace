"""Demonstrate K-Means instability: wrong scaling / wrong K vs a mild fix."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score
from sklearn.preprocessing import StandardScaler

from dataset import make_anisotropic


def run_case(name: str, X, true_y, *, n_clusters: int, scale: bool):
    if scale:
        Xp = StandardScaler().fit_transform(X)
    else:
        Xp = X
    km = KMeans(n_clusters=n_clusters, n_init=10, random_state=0)
    pred = km.fit_predict(Xp)
    ari = float(adjusted_rand_score(true_y, pred))
    inertia = float(km.inertia_)
    return {"name": name, "ari": ari, "inertia": inertia, "n_clusters": n_clusters, "scaled": scale}


def main() -> None:
    X, y = make_anisotropic()
    rows = [
        run_case("raw_wrong_k", X, y, n_clusters=2, scale=False),
        run_case("raw_right_k", X, y, n_clusters=3, scale=False),
        run_case("scaled_right_k", X, y, n_clusters=3, scale=True),
    ]
    # stochastic sensitivity: multiple seeds without StandardScaler
    aris = []
    for seed in range(5):
        km = KMeans(n_clusters=3, n_init=1, random_state=seed).fit(X)
        aris.append(float(adjusted_rand_score(y, km.labels_)))
    rows.append({"name": "raw_ninit1_seed_sweep", "ari_mean": float(np.mean(aris)), "ari_std": float(np.std(aris))})

    out = Path(__file__).resolve().parent / "artifacts"
    out.mkdir(exist_ok=True)
    (out / "metrics.json").write_text(json.dumps(rows, indent=2), encoding="utf-8")
    print(json.dumps(rows, indent=2))


if __name__ == "__main__":
    main()
