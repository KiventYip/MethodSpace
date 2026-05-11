# 解释说明

## 对照意图

- **CNN**：利用 **8×8 空间邻域** 与平移相关归纳偏置（尽管 digits 很小）。  
- **MLP on flattened**：破坏网格邻域，仅依赖全连接拟合。

## 期望（非定理）

- 在 `digits` 这种极小图上，二者差距可能 **不大**；本示例重在 **实验结构** 与文档互链，而非绝对差距。  
- 若安装 PyTorch，`torch_cnn` 与 `torch_flat_mlp` 在 **同一缩放管道** 下更可对照。

## 链接

- [CNN 方法页](../../docs/methods/deep-learning/cnn.md)  
- [MLP 方法页](../../docs/methods/deep-learning/mlp.md)
