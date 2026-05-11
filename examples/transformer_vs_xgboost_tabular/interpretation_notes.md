# Interpretation notes

## Comparison intent

- **XGBoost / GBRT**: often the **peak accuracy** and **tuning-efficiency** reference on IID tabular data.  
- **Tiny feature-as-token Transformer**: **proof of concept** only—shows that “shoving a table into a Transformer” does not automatically beat tree models on modest data.

## How to read results

- If `tiny_feature_transformer` `val_acc` is below `xgboost`: aligns with the [Transformer method page](../../docs/methods/deep-learning/transformer.md) guidance on **small tables**.  
- If it occasionally wins: check seeds, epochs, and hidden width; a single run is not a worldview.

## Links

- [Transformer](../../docs/methods/deep-learning/transformer.md)  
- [Gradient boosting](../../docs/methods/classical/gradient-boosting.md)  
- [Failure: overfitting small data](../../docs/failure-cases/overfitting-small-data.md)
