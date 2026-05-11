# 解释说明

## 现象

- **各向异性**：K-Means 的等效假设是欧氏球；拉伸坐标轴后，簇在原始坐标中呈椭球，**ARI 可能下降**。  
- **错误 K**：强行 `k=2` 会合并真实簇。  
- **初始化**：`n_init` 小 + 随机种子变化可导致 **不稳定**（见 `raw_ninit1_seed_sweep`）。

## 与 MethodSpace 的链接

- [K-Means 方法页](../../docs/methods/unsupervised/k-means.md)  
- [聚类不稳定失败案例](../../docs/failure-cases/clustering-instability.md)

## 非目标

- 不声称 `StandardScaler` 总能救回 ARI；有时应先 **生成式/谱聚类** 换问题表述。
