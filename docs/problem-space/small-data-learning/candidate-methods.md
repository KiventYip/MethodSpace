---
title: Candidate methods
problem_space: small-data-learning
roles:
  - ml-engineer
type: method-analysis
summary: "Consolidated candidate methods for the small-data-learning problem family."
evidence_links: []
---

# Candidate methods

## Autoencoder

# Autoencoders

### Problem structure

- **Unsupervised / self-supervised** representation learning by reconstructing inputs or masked regions.  
- Often a precursor to denoising, anomaly detection, or generative extensions (for example VAE-style heads).

### Data structure

- Vectors, images, or sequences are all plausible; you must define an **information bottleneck** (narrow hidden layers, noise, masking).  
- Tabular inputs need scaling; missingness needs explicit architectures or imputation.

### Engineering constraints

| Axis | Notes |
|------|------|
| Data volume | Deep autoencoders usually need at least moderate sample counts |
| Compute | Training is heavier than PCA; inference is a single forward pass |
| Latency | Encoders can sit inside online paths if sized appropriately |
| Interpretability | Latent semantics require external validation |

### When they help

Nonlinear manifold compression before visualisation, image denoising, and anomaly scores from reconstruction error.

### When they do not help

!!! warning "When NOT"

    - Tiny samples without regularisation: models collapse toward the **identity** or memorise IDs.  
    - Discriminative tasks that need **calibrated probabilities**: attach a proper discriminative head or switch workflows.

### Failure modes

Weak bottlenecks yield blurry reconstructions; overly strong bottlenecks cause **information loss** and hurt downstream tasks. See [overfitting on small data](failure-regions.md#overfitting-small-data).

### Inductive bias

Assumes a **low-dimensional manifold** supports the data; the network family defines a reconstructible subspace.

### Engineering trade-offs

| Gain | Cost |
|------|------|
| More nonlinear expressivity than PCA | Higher tuning and data demands |
| One framework can ingest multiple modalities | Needs extra work on interpretability and stability |

## See also

- [PCA](#pca)  
- [Scientific simulation](../scientific-simulation/index.md)

## Dbscan

# DBSCAN



## Problem structure



- **Density-based** discovery of clusters of arbitrary shape; can label noise points as outliers.  

- Works when cluster density is relatively uniform and the `eps` neighbourhood is meaningful.



## Data structure



- Vector space plus a distance; watch for distance concentration in high dimensions.  

- Jointly sensitive to **scale** and `eps`.



## Engineering constraints



| Dimension | Notes |

|-----------|--------|

| Data scale | Spatial indexes help; large \(n\) remains heavy |

| Compute | Higher than K-means, lower than some spectral methods |

| Latency | Usually offline |

| Interpretability | Noise labels are auditable |



## Suitable regimes



- Coarse grouping for geography, robotics point clouds; front-end to anomaly detection.



## Unsuitable regimes



!!! warning "When NOT"



    - **Strongly varying density** across clusters: consider HDBSCAN and extensions.  

    - High-dimensional sparse text without reduction.



## Failure modes



- Small changes to `eps` or `min_samples` swing cluster counts: see [clustering instability](failure-regions.md#clustering-instability).  

- A single `eps` cannot cover regions with different densities.



## Inductive bias



- Assumes a **local density threshold** separates clusters from noise; core-point expansion encodes a geometric connectivity prior.



## Engineering trade-offs



| Benefit | Cost |

|---------|------|

| No need to choose K; can recover shape | Parameter sensitivity; weak on variable density |

| Explicit noise class | Effectiveness often drops in high dimensions |



## See also



- [K-means](#k-means)  

- [Uncertainty-aware systems](../uncertainty-aware-learning/index.md)

## Decision Tree

# Decision tree



## Problem structure



- Tabular supervised learning needing **axis-aligned rules**, piecewise-constant predictions, and visual “if–then” paths.  

- Small depth suits an initial policy that **humans can read together**.



## Data structure



- Mixed-type features; some implementations support missing values natively.  

- High-cardinality categoricals can cause **biased splits**; constrain with `max_features`, etc.



## Engineering constraints



| Dimension | Notes |

|-----------|--------|

| Data scale | Single trees can scale to large samples; excessive depth overfits |

| Compute | Moderate; pruning keeps it controlled |

| Latency | Inference is a sequence of comparisons, often fast |

| Interpretability | Excellent for shallow trees; deep trees become opaque |



## Suitable regimes



- Draft **explicit business rules** co-built with domain experts.  

- Atomic unit inside random forest / boosting.



## Unsuitable regimes



!!! warning "When NOT"



    - Seeking stable generalisation: **single trees have high variance**, usually worse than ensembles.  

    - Need smooth extrapolation: trees are step functions.



## Failure modes



- No pruning leads to **severe overfitting** and sensitivity to training noise.  

- Small data perturbations can change the root split and destabilise the tree.



## Inductive bias



- **Greedy local-optimal** recursive partitioning; assumes axis-aligned splits that improve impurity exist.



## Engineering trade-offs



| Benefit | Cost |

|---------|------|

| Nonlinearity and interactions with little setup | High variance of a single tree |

| Almost no feature scaling requirement | Interpretability collapses for deep trees |



## See also



- [Random forest](#random-forest)  

- [Gradient boosting](#gradient-boosting)

## Gradient Boosting

# Gradient boosting (GBDT family)



## Problem structure



- **Tabular supervised** learning targeting **high accuracy**; labels may be noisy; boundaries are nonlinear.  

- Iteratively fits **residuals / pseudo-residuals** in an additive model of weak learners (shallow trees).



## Data structure



- Heterogeneous columns; encoding of categoricals has a large impact.  

- Missingness and sparsity are handled explicitly in XGBoost/LightGBM/CatBoost.



## Engineering constraints



| Dimension | Notes |

|-----------|--------|

| Data scale | Industry use often spans millions to billions of rows (library-dependent) |

| Compute | CPU multi-core friendly; moderate cost per tuning iteration |

| Latency | Slower than a single linear model; model compression is an option |

| Interpretability | Mature tooling (e.g. SHAP) but still **approximate** |



## Suitable regimes



- Kaggle-style tabular data, CTR, risk, and multi-descriptor scientific regression or classification as a **primary model candidate**.



## Unsuitable regimes



!!! warning "When NOT"



    - Raw high-dimensional perception inputs that need hierarchical representations: use CNN/ViT-style models.  

    - Need **extremely simple, auditable rules** with ensembles disallowed: use a shallow single tree or a linear model.



## Failure modes



- Hyperparameter tuning overfits the validation set; **leakage features** inflate apparent accuracy.  

- Same **piecewise-constant** extrapolation limits as random forest.  

- Shares risk with [overfitting on small data](failure-regions.md#overfitting-small-data).



## Inductive bias



- Additive shallow trees: can approximate arbitrary functions but remain **axis-aligned**; emphasises **greedy stepwise error correction**.



## Engineering trade-offs



| Benefit | Cost |

|---------|------|

| Often peak tabular performance | Tuning and pipeline complexity |

| Automatic discovery of feature interactions | Deployment size and monitoring cost |



**Implementation reference**: [XGBoost](#xgboost)



**Runnable baselines**: [examples/transformer_vs_xgboost_tabular](https://github.com/KiventYip/MethodSpace/tree/main/examples/transformer_vs_xgboost_tabular), [examples/svm_vs_xgboost_small_data](https://github.com/KiventYip/MethodSpace/tree/main/examples/svm_vs_xgboost_small_data)



## See also



- [Benchmarks](../../evidence/benchmarks.md)  

- [Classical vs deep learning](../../decision-protocols/baseline-first-principle.md)

## Hierarchical Clustering

# Hierarchical clustering



## Core idea



**Agglomerative**: repeatedly merge the closest clusters; **divisive**: recursively split. The result is a **dendrogram** that expresses cluster structure at multiple granularities.



## Inductive bias



**Linkage criteria** (single, complete, Ward, etc.) implicitly encode preferences over cluster shape; single linkage is particularly prone to **chaining**.



## Suitable problem settings



You need to explore **multiple scales** of cluster count, have moderate sample sizes, and can use a dendrogram to support decisions.



## Unsuitable problem settings



!!! warning "When NOT"



    Very large datasets (often \(O(n^2)\) or \(O(n^3)\) cost); ultra-low-latency online assignment.



## Failure modes



See [clustering instability](failure-regions.md#clustering-instability).



## See also



- [K-means](#k-means)  

- [DBSCAN](#dbscan)  

- [PCA](#pca)

## K Means

# K-means clustering



## Problem structure



- **Unsupervised** grouping; assumes clusters are **roughly spherical and similar in size** (in Euclidean sense).  

- **K** is known or searched; objective is to minimise within-cluster sum of squares.  

- Exploratory analysis, label discovery as preprocessing, or a stage inside a representation pipeline.



## Data structure



- Numeric vector sets; **feature scaling is mandatory** (standardisation / normalisation).  

- High-dimensional sparse inputs risk **distance concentration**; dimensionality reduction before clustering should record information loss.  

- Discrete categoricals need encoding; semantics depend on feature engineering.



## Engineering constraints



| Dimension | Notes |

|-----------|--------|

| Data scale | Lloyd iterations are common at medium scale; large scale uses mini-batch K-means |

| Compute | Usually below deep clustering; repeated initialisations add cost |

| Latency | Inference is nearest-centre assignment, fast |

| Interpretability | Centres are inspectable; boundaries are Voronoi-like partitions |



## Suitable regimes



- Engineering clustering where cluster shapes are nearly convex, sizes are balanced, and **noise is moderate**.  

- **Vector quantisation**, RAG chunking, or two-stage “representation + K-means” backends.



## Unsuitable regimes



!!! warning "When NOT"



    - **Non-convex**, chain-like, or extremely density-imbalanced geometry.  

    - Need explicit **noise/outlier** points as a class: consider [DBSCAN](#dbscan).  

    - High-dimensional semantic clustering **without reduction**, where meaning is thin.



## Failure modes



- **Random initialisation sensitivity** and wrong **K** yield empty clusters or poor local optima.  

- Inconsistent scaling lets one coordinate dominate distance.  

- See [clustering instability](failure-regions.md#clustering-instability).



## Inductive bias



- Clusters are approximated by **Euclidean balls**; equivalent to using squared error as a compactness criterion.  

- Hard assignment: **sharp** boundaries, awkward for overlapping clusters.



## Engineering trade-offs



| Benefit | Cost |

|---------|------|

| Simple, many mature implementations | Strong geometric assumptions; need to tune K and preprocessing |

| Very fast inference | Sensitive to noise and shape |



**Runnable baselines**: follow [`CONTRIBUTING.md`](https://github.com/KiventYip/MethodSpace/blob/main/CONTRIBUTING.md) to add clustering-stability experiments under `examples/`; this repository currently emphasises documentation and checklists.



## See also



- [Hierarchical clustering](#hierarchical-clustering)  

- [PCA](#pca)

## Knn

# K-nearest neighbours (KNN)



## Problem structure



- **Local smoothness**: nearby inputs share labels or similar responses.  

- **Nonparametric** discrimination or regression in low dimensions or after effective dimensionality reduction.



## Data structure



- Feature vectors; distance metrics (Euclidean, cosine, etc.) must match semantics.  

- **Curse of dimensionality**: distances become uninformative in high-dimensional sparse settings.



## Engineering constraints



| Dimension | Notes |

|-----------|--------|

| Data scale | Inference retrieves neighbours; large samples need approximate nearest-neighbour indexes |

| Compute | Training is “empty”; inference and storage dominate |

| Latency | Online retrieval dominates; hard real time needs ANN infrastructure |

| Interpretability | Can return neighbour exemplars as **case-based explanations** |



## Suitable regimes



- Small-data exploration, **case-based reasoning**, anomaly detection (often combined with LOF-style methods).  

- Low intrinsic manifold dimension with a trustworthy metric.



## Unsuitable regimes



!!! warning "When NOT"



    - High-dimensional tables without reduction; need a **global** linear boundary under high noise.  

    - Large-scale low-latency online serving without ANN infrastructure.



## Failure modes



- Wrong \(K\) or metric produces jagged decision boundaries.  

- Inconsistent feature scaling lets a single dimension dominate nearest neighbours.  

- Label noise biases local voting.



## Inductive bias



- Assumes **equivalence classes are locally connected** in input space; no explicit training compression.



## Engineering trade-offs



| Benefit | Cost |

|---------|------|

| No training phase, simple implementation | Inference and memory costs |

| Can return evidence exemplars | Performance often collapses in high dimensions |



## See also



- [Constraints for this family](constraints.md) (training budget vs inference trade-offs)  

- [K-means](#k-means) (clustering contrast)

## Linear Regression

# Linear regression



## Problem structure



- **Continuous targets** with an approximately **linear additive** relationship to features; Gaussian homoscedastic noise is a common inferential story.  

- Fast baselines, interpretable coefficients, or a **linear head** atop a richer model.



## Data structure



- Numeric feature matrices; categoricals need one-hot or similar encoding.  

- Sensitive to **multicollinearity**; outliers can strongly pull least-squares solutions.



## Engineering constraints



| Dimension | Notes |

|-----------|--------|

| Data scale | Closed-form or iterative solvers scale to large \(n\) |

| Compute | Very low; suitable for embedded and audit settings |

| Latency | Dot-product-level inference |

| Interpretability | Coefficient sign and magnitude are readable when feature scales are aligned |



## Suitable regimes



- Scientific or industrial relationships that **linearise** acceptably, including uncertainty (with regularised or Bayesian extensions).  

- **Baseline** and leakage checks inside a pipeline.



## Unsuitable regimes



!!! warning "When NOT"



    - Strong nonlinearity or dominant high-order interactions without explicit feature expansion.  

    - Heavy-tailed noise where robustness matters: consider Huber or quantile regression.



## Failure modes



- Collinearity drives coefficient blow-ups; outliers distort **MSE**-optimal fits.  

- Overconfident extrapolation (no intrinsic uncertainty without extensions).



## Inductive bias



- Assumes the response is an **affine function** of features plus noise; a single global slope structure.



## Engineering trade-offs



| Benefit | Cost |

|---------|------|

| Minimal and auditable | Limited expressiveness |

| Extremely fast training | Vulnerable to outliers and collinearity (Ridge, etc., can mitigate) |



## See also



- [Logistic regression](#logistic-regression)  

- [Constraint trade-offs](../../decision-protocols/constraint-tradeoffs.md)

## Logistic Regression

# Logistic regression



## Problem structure



- **Discriminative binary or multi-class** learning; decision boundary is a **linear hyperplane in logit space** (softmax for multi-class).  

- Prefer over hard-margin SVM when **probabilistic outputs** and interpretable coefficients matter.



## Data structure



- Tabular vectors; handle categoricals and scaling sensibly.  

- Under class imbalance, combine `class_weight` or resampling with **calibration**.



## Engineering constraints



| Dimension | Notes |

|-----------|--------|

| Data scale | Large-scale friendly with L-BFGS/SGD |

| Compute | Low |

| Latency | Very low |

| Interpretability | Mature narrative via coefficients and odds ratios |



## Suitable regimes



- Credit, healthcare, and compliance settings needing a **probabilistic baseline**.  

- A **linear calibration layer** on top of deep models.



## Unsuitable regimes



!!! warning "When NOT"



    - Highly nonlinear boundaries without feature crosses or expansions.  

    - Need automatic discovery of high-order interactions without hand features: prefer tree ensembles.



## Failure modes



- **Perfect linear separability without regularisation** leads to weight blow-up (numerical issues).  

- Overconfidence on rare events; apply Platt or isotonic calibration, or Bayesian logistic regression.



## Inductive bias



- Log-odds are a **linear function** of features; assumes monotone additive contributions.



## Engineering trade-offs



| Benefit | Cost |

|---------|------|

| Clear probabilistic semantics | Weak nonlinear expressiveness |

| Extremely light training and deployment | Heavy feature-engineering burden |



## See also



- [SVM](#svm)  

- [Naive Bayes](#naive-bayes) (generative contrast)

## Mlp

# Multilayer perceptron (MLP)



## Problem structure



- **Universal function approximation** on vector inputs; primarily supervised.  

- Fits **nonlinear** tabular or embedded vectors without spatial or sequence priors.



## Data structure



- Dense `batch × feature` matrices; categoricals need embeddings or encoding.  

- Flattening images into vectors **destroys local structure** and is usually worse than a CNN.



## Engineering constraints



| Dimension | Notes |

|-----------|--------|

| Data scale | Small data overfits easily; needs regularisation, early stopping, modest width |

| Compute | Moderate; GPU optional but helpful |

| Latency | Forward matmuls, often below Transformer cost |

| Interpretability | Weak; needs external explainers |



## Suitable regimes



- Nonlinear tabular baselines, post-embedding vectors, or **bottleneck** representation learning blocks.



## Unsuitable regimes



!!! warning "When NOT"



    - Primary architecture for image/speech inputs with **local topology**.  

    - Tiny samples without regularisation: linear or tree models are safer.



## Failure modes



- Very deep nets without residual connections or batch normalisation are hard to optimise; small data leads to **memorisation**.  

- Tightly linked to [overfitting on small data](failure-regions.md#overfitting-small-data).



## Inductive bias



- **Global nonlinear composition**; **almost no structural prior** beyond layer depth (vs CNN/Transformer).



## Engineering trade-offs



| Benefit | Cost |

|---------|------|

| Simple and general | Often lower data efficiency than architectures with priors |

| Relatively light inference | Weak interpretability |



**Runnable baseline**: [examples/cnn_vs_mlp_image](https://github.com/KiventYip/MethodSpace/tree/main/examples/cnn_vs_mlp_image) (flattened-image comparison)



## See also



- [CNN](../low-latency-inference/candidate-methods.md#cnn)  

- [Autoencoder](#autoencoder)

## Naive Bayes

# Naive Bayes

## Core idea

Under **class-conditional feature independence**, estimate \(P(x \mid y)\) and combine with \(P(y)\) to obtain the posterior; implementations are light, with closed-form or count-based estimates.

## Inductive bias

Features are **conditionally independent given the class** (“naive”); multinomial, Gaussian, and other variants encode different feature types.

## Suitable problem settings

Bag-of-words text, small-sample baselines, and settings that need a fast coarse probabilistic estimate.

## Unsuitable problem settings

Strongly correlated features, or settings that need a sharp decision boundary without decorrelation work.

## Comparison with logistic regression

Logistic regression is **discriminative**; see [logistic regression](#logistic-regression).

!!! warning "When NOT"

    When feature correlations cannot be ignored or decomposed, do not expect Naive Bayes to deliver reliably calibrated performance.

## See also

- [Logistic regression](#logistic-regression)  
- [SVM](#svm)

## Pca

# Principal component analysis (PCA)



## Problem structure



- Need **linear subspace** compression, decorrelation, visualisation, or denoising preprocessing.  

- Covariance structure dominates and data are **approximately linear** on the manifold.  

- Often a pipeline step rather than an end-to-end task solution (unless extended with reconstruction objectives).



## Data structure



- **Continuous numeric matrices** `n × d`; categoricals need careful encoding (watch interpretability).  

- Scale-sensitive: heterogeneous units can dominate principal directions.  

- Missing values need imputation or factor models that handle gaps.



## Engineering constraints



| Dimension | Notes |

|-----------|--------|

| Data scale | Classical cost is affected by \(O(n d^2)\) or iterative randomised variants |

| Compute | Relatively light; randomised SVD for large \(d\) |

| Latency | Projection is a matrix multiply; online-friendly |

| Interpretability | Loadings are inspectable; principal-component semantics need domain co-reading |



## Suitable regimes



- Visualisation to two or three dimensions, compressing collinear features, **denoising front-ends** before clustering or regression.  

- First structural pass when **measurement channels are highly correlated** in scientific data.



## Unsuitable regimes



!!! warning "When NOT"



    - **Strongly nonlinear manifolds** (e.g. Swiss roll): kernel PCA, UMAP, or autoencoders may fit better at different costs.  

    - **Margin-driven** supervised problems: PCA ignores labels and may discard discriminative directions.  

    - Category-dominated inputs where the linear assumption is misleading.



## Failure modes



- **No standardisation** yields wrong principal directions.  

- A few outliers **dominate variance** and corrupt components.  

- Treating the “top \(k\) components” as **semantically necessary** without stability checks.



## Inductive bias



- Assumes **high-variance directions** are important; optimal linear basis under \(L_2\) reconstruction error.  

- No guarantee of semantic optimality for non-Gaussian or heavy-tailed distributions.



## Engineering trade-offs



| Benefit | Cost |

|---------|------|

| Closed-form / mature numerical linear algebra | Limited expressiveness for nonlinear structure |

| Auditable, reversible (when all components retained) | Often suboptimal for supervised objectives |



**Typical comparisons**: [autoencoder](#autoencoder), [K-means](#k-means) (different objective than clustering).



## See also



- [Clustering instability](failure-regions.md#clustering-instability) (on PCA-then-cluster pipelines)  

- [Scientific simulation](../scientific-simulation/index.md)

## Random Forest

# Random Forest



## Problem structure



- **Tabular structured** supervised learning with mixed numerical and categorical inputs (after encoding).  

- Noisy labels, nonlinear boundaries, and **feature interactions** without hand-building every term.  

- Need a relatively robust **default strong baseline**; peak SOTA is not guaranteed.



## Data structure



- Row-wise samples and column-wise features; missing values may be handled via built-in impurity routing (implementation-dependent).  

- High-cardinality categoricals need careful encoding to avoid meaningless depth inflation.  

- **Non-image token sequences** are not used natively (hand-crafted window statistics are typical).



## Engineering constraints



| Dimension | Notes |

|-----------|--------|

| Data scale | Often viable at medium-to-large tabular scale; memory and model size grow with very large data |

| Compute | Training parallelises; typically fewer tuning iterations than deep networks |

| Latency | Determined by tree depth and number of trees; usually CPU-friendly |

| Interpretability | Importance scores are available but **biased**; strengthen with permutation tests, etc. |



## Suitable regimes



- Fast baselines, coarse feature-importance ranking, industrial settings tolerant of noise and missingness.  

- A **non-gradient-boosting** ensemble option alongside XGBoost/LightGBM, often with a more “blunt” training trajectory.



## Unsuitable regimes



!!! warning "When NOT"



    - Need **extrapolation** (out-of-distribution) to remain reliable: tree models are piecewise constant and extrapolate poorly.  

    - Sparse ultra-high-dimensional text one-hot inputs: efficiency and generalisation are often poor.  

    - Chasing absolute tabular peak performance with budget for tuning: **gradient-boosting families** often win.



## Failure modes



- Can still overfit on **high-dimensional sparse noise**; watch optimistic OOB estimates.  

- **Out-of-range** predictions can be flat or wrongly confident.  

- Leakage features can dominate importance spuriously.  

- Compounds with [overfitting on small scientific data](failure-regions.md#small-scientific-overfitting).



## Inductive bias



- **Axis-aligned piecewise constants**: decision boundaries split along coordinates; partially robust to monotone transforms.  

- **Bagging reduces variance**: high-variance single trees are averaged; **bias** remains limited by tree capacity.



## Engineering trade-offs



| Benefit | Cost |

|---------|------|

| Relatively easy training, good parallelism | Peak accuracy often below tuned gradient boosting |

| Built-in OOB-style diagnostics | Large model size; strict deployment contracts |

| Friendly to tabular nonlinearity and interactions | Probability calibration still needs extra steps |



**Typical comparisons**: [gradient boosting](#gradient-boosting), [decision tree](#decision-tree), [SVM](#svm).



**Runnable baseline**: [examples/svm_vs_xgboost_small_data](https://github.com/KiventYip/MethodSpace/tree/main/examples/svm_vs_xgboost_small_data) (random forest can be added as a third branch)



## See also



- [Uncertainty-aware systems](../uncertainty-aware-learning/index.md)  

- [Benchmarks](../../evidence/benchmarks.md)

## Svm

# Support vector machine (SVM)



## Problem structure



- **Small-to-medium samples** with class boundaries that are clear or approximately linearly separable under a kernel map.  

- Tasks where **margin maximisation** in high dimensions is more credible than plain training likelihood.  

- Primarily **discriminative** binary or multi-class settings; generative modelling is out of scope.



## Data structure



- **Tables / scientific feature vectors**: engineering descriptors, spectra, process windows; not the primary channel for raw high-resolution images.  

- **Non-sequential** inputs, or sequences already summarised in fixed windows; features need comparable geometric scaling.  

- More stable when label noise is moderate or lower; the margin assumption degrades under extreme noise.



## Engineering constraints



| Dimension | Typical regime |

|-----------|----------------|

| Data scale | Hundreds to tens of thousands of samples are common; full kernel matrices scale poorly in \(n\) |

| Compute | Training time and memory pressure grow for medium-to-large \(n\); inference depends on the number of support vectors |

| Latency | Linear kernel is close to a linear model speed; nonlinear kernels can be slower |

| Interpretability | Linear kernel plus semantic features is easier to narrate; deep kernels are hard to explain |



## Suitable regimes



- Small-data scientific or industrial tables needing a **strong, auditable baseline** (convex optimisation).  

- High-dimensional sparse text (historically common with linear SVM) after an appropriate representation.



## Unsuitable regimes



!!! warning "When NOT"



    - **Very large-scale** homogeneous perception data that needs hierarchical representation pipelines.  

    - Long-range sequence dependence or native graph topology (prefer sequence- or graph-specific families).  

    - Need **well-calibrated probabilities** without Platt scaling / isotonic regression: raw SVM outputs need care.



## Failure modes



- **Unscaled features** destabilise margin optimisation and distort kernel geometry.  

- **Large sample + dense kernel** makes training infeasible or very slow.  

- **Weak feature engineering** caps performance; changing the kernel may not fix it.  

- See [overfitting on small data](failure-regions.md#overfitting-small-data), especially combined with high-dimensional leakage.



## Inductive bias



- **Maximum margin**: assumes (or assumes under a kernel map) a separation geometry where the margin is meaningful.  

- **Global optimum (fixed kernel and hyperparameters)**: optimisation landscape is relatively tame, but **representation learning** still depends on manual features or kernel choice.



## Engineering trade-offs



| Benefit | Cost |

|---------|------|

| Often very competitive on small-to-medium data | Poor scalability at large \(n\) (kernel matrix bottleneck) |

| Convex training, good reproducibility | Nonlinear regimes depend on kernel and tuning experience |

| Fast inference when support vectors are few | Probabilistic interpretation needs extra calibration |



**Typical comparisons**: logistic regression (simpler calibration), gradient boosting (tabular peaks), [Transformer family](../long-context-reasoning/candidate-methods.md#transformer) (large sequence or representation learning).



**Runnable baselines**: [examples/svm_vs_xgboost_small_data](https://github.com/KiventYip/MethodSpace/tree/main/examples/svm_vs_xgboost_small_data), [examples/svm-small-scientific](https://github.com/KiventYip/MethodSpace/tree/main/examples/svm-small-scientific)



## See also



- [Small-data learning](index.md)  

- [Classical vs deep learning](../../decision-protocols/baseline-first-principle.md)  

- [XGBoost (implementation reference)](#xgboost)

## Unsupervised Methods Index

# Unsupervised and representation methods

Baseline v0.1: **clustering, density estimation, linear subspaces, and nonlinear autoencoders**.

| Method | Page |
|--------|------|
| K-means | [k-means](#k-means) |
| Hierarchical clustering | [hierarchical-clustering](#hierarchical-clustering) |
| PCA | [pca](#pca) |
| DBSCAN | [dbscan](#dbscan) |

!!! warning "When NOT"

    This page is a **navigation index only**. It does **not** replace boundary analysis, failure modes, or runnable baselines in each method note under `candidate-methods/` and `failure-regions/`. Read those before choosing clustering or dimensionality-reduction pipelines.

## Related method pages

- [Autoencoder (deep)](#autoencoder)

## See also

- [Clustering instability](failure-regions.md#clustering-instability)

## Xgboost

# XGBoost (gradient-boosted trees)



## Core idea



An **additive tree model** that fits residuals stepwise, with regularisation and sparsity-aware splits, aiming for strong predictive performance on tabular data with relatively controlled overfitting.



## Inductive bias



- **Axis-aligned splits**: strong at low-order interactions and threshold decision boundaries.  

- **Relatively friendly to missing values and mixed types** in common engineering setups.



## Suitable problem settings



Structured tables, ranking/CTR-style objectives, and many Kaggle-like tasks; a strong default at moderate sample sizes.



## Unsuitable problem settings



- Settings that require strong **translation-equivariant vision** or long-range sequence semantics learned end-to-end.  

- Extremely high-dimensional sparse raw text without feature engineering.



## Computational cost and scalability



Highly optimised on CPU; large deep trees and wide hyperparameter search can be expensive to tune.



## Interpretability



Feature importance and SHAP-style attributions; still not causal explanation.



## Deployment constraints



Model artefacts are tied to inference-library versions; monitor feature distribution shift.



## Failure modes



Temporal or grouped leakage inflates scores; very deep trees overfit small samples.



## Comparison with alternatives



On tabular data, commonly compared with **linear models, random forests, and shallow nets**; for Transformer tabular baselines see the example repository.



!!! warning "When NOT"



    When the core task is raw image or audio hierarchy and data and compute support end-to-end deep networks, do not default to XGBoost alone without a proper baseline comparison.



**Runnable check**: [examples/tabular-transformer-vs-xgboost](https://github.com/KiventYip/MethodSpace/tree/main/examples/tabular-transformer-vs-xgboost)



## See also



- [Gradient boosting (GBDT family, v0.1 eight-part layout)](#gradient-boosting)  

- [Random forest](#random-forest)  

- [Small-data learning](index.md)  

- [Tabular comparison example (repository)](https://github.com/KiventYip/MethodSpace/tree/main/examples/tabular-transformer-vs-xgboost)  

- [transformer_vs_xgboost_tabular (repository)](https://github.com/KiventYip/MethodSpace/tree/main/examples/transformer_vs_xgboost_tabular)

