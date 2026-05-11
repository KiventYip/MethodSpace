# Interpretation notes (why, not what)

## Comparison intent

- **SVM**: on small samples with relatively clean margins and scaled features, large-margin classification is often a strong baseline.  
- **XGBoost**: often higher peak when interactions and nonlinearities matter, but needs more tuning and leak protection.

## How to read metrics

- `train_acc >> val_acc`: suspect **overfitting** or **too-small validation**; toy data can also fluctuate from randomness.  
- SVM `linear` vs `rbf`: linear kernels are steadier when the problem is nearly linearly separable with good features; RBF can overfit more easily with very few samples.

## Links into MethodSpace

- [SVM method page](../../docs/methods/classical/svm.md)  
- [Gradient boosting / XGBoost](../../docs/methods/classical/gradient-boosting.md)  
- [Failure: small-data overfitting](../../docs/failure-cases/overfitting-small-data.md)
