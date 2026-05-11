# 解释说明

## 对照意图

- **XGBoost / GBRT**：在 IID 表格上通常是 **峰值精度** 与 **调参性价比** 的参照物。  
- **特征维当 token 的微型 Transformer**：仅用于 **概念验证**——展示「把表格硬塞进 Transformer」在中小数据上未必赢树模型。

## 如何读结果

- 若 `tiny_feature_transformer` 的 `val_acc` 低于 `xgboost`：符合 [Transformer 方法页](../../docs/methods/deep-learning/transformer.md) 中对 **小表格** 的陈述。  
- 若偶然反超：检查随机种子、训练轮数与隐藏维度；单次结果不是世界观。

## 链接

- [Transformer](../../docs/methods/deep-learning/transformer.md)  
- [梯度提升](../../docs/methods/classical/gradient-boosting.md)  
- [失败：过拟合小数据](../../docs/failure-cases/overfitting-small-data.md)
