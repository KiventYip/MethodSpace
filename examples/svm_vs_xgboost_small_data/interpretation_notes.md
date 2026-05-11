# 解释说明（WHY，而非 WHAT）

## 对照意图

- **SVM**：在小样本、边界相对清晰、特征经缩放后的表格上，最大间隔判别常是强基线。  
- **XGBoost**：在交互与非线性复杂时往往更高峰值，但需要更多调参与泄漏防护。

## 如何读 metrics

- `train_acc >> val_acc`：优先怀疑 **过拟合** 或 **验证过小**；在本玩具数据上也可能因随机性波动。  
- SVM `linear` vs `rbf`：线性核在近似线性可分且特征已构造好时更稳；RBF 在样本极少时更易过拟合。

## 与 MethodSpace 文档的链接

- [SVM 方法页](../../docs/methods/classical/svm.md)  
- [梯度提升 / XGBoost](../../docs/methods/classical/gradient-boosting.md)  
- [失败：小数据过拟合](../../docs/failure-cases/overfitting-small-data.md)
