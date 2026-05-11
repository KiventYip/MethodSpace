# Interpretation notes

## What you should see

- **Anisotropy**: K-means implicitly assumes spherical clusters in Euclidean space; after stretching axes, clusters look elliptical in the original coordinates and **ARI may drop**.  
- **Wrong K**: forcing `k=2` merges distinct clusters.  
- **Initialization**: small `n_init` plus seed changes can cause **instability** (see `raw_ninit1_seed_sweep`).

## Links into MethodSpace

- [K-means method page](../../docs/methods/unsupervised/k-means.md)  
- [Clustering instability failure case](../../docs/failure-cases/clustering-instability.md)

## Non-goals

- We do **not** claim `StandardScaler` always recovers ARI; sometimes you should reformulate (e.g., generative or spectral clustering).
