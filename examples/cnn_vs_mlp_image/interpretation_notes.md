# Interpretation notes

## Comparison intent

- **CNN**: uses **8×8 spatial neighborhoods** and translation-related inductive bias (even though digits are tiny).  
- **MLP on flattened inputs**: destroys grid locality; relies on fully connected layers alone.

## Expectations (not theorems)

- On `digits`, the gap may be **small**; this example stresses **experiment structure** and doc cross-links, not a guaranteed margin.  
- With PyTorch installed, `torch_cnn` vs `torch_flat_mlp` is more apples-to-apples under a **shared scaling pipeline**.

## Links

- [CNN method page](../../docs/methods/deep-learning/cnn.md)  
- [MLP method page](../../docs/methods/deep-learning/mlp.md)
