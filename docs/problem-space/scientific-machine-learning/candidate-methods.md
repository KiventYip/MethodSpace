---
title: Candidate methods
problem_space: scientific-machine-learning
roles:
  - ml-engineer
type: method-analysis
summary: "Consolidated candidate methods for the scientific-machine-learning problem family."
evidence_links: []
---

# Candidate methods

## Neural Operator

# 神经算子（Neural Operator）

## 核心思想

学习 **函数空间之间的映射**（如参数场到解算子），在一族 PDE/边界上泛化，而非单实例拟合。

## 归纳偏置

- 利用 **离散化不变性或傅里叶/积分核** 结构（依具体架构）逼近算子。

## 适合的问题

多实例 PDE、参数化设计空间探索、加速替代模型（与验证闭环结合）。

## 不适合的问题

单实例一次性求解且经典方法已极快；数据无法覆盖算子定义域时外推失败。

## 计算成本 / 可扩展性

训练数据生成（仿真）成本高；推理相对传统迭代可能更快。

## 可解释性

弱；依赖与真解对照的误差分析。

## 部署约束

需监控输入分布是否超出训练族。

## 失败模式

分布外参数导致物理上不可接受解。

## 与替代方法比较

与 **PINN**：算子学习偏「族」；PINN 偏「单问题硬约束优化」。

!!! warning "When NOT"

    训练族覆盖不足时，不应把神经算子当作通用 PDE 黑盒求解器。

## 另见

- [PINN](#pinn)  
- [PDE 与算子学习](../../scientific-ml/pde-and-operator-learning.md)  
- [科学仿真](../scientific-simulation/index.md)

## Pinn

# PINN（Physics-Informed Neural Networks）

## 核心思想

将 **PDE 残差与边界条件** 作为可微损失，与数据损失联合优化神经网络近似解。

## 归纳偏置

- 显式 **物理一致性** 软约束；适合方程形式已知、数据稀疏场景。

## 适合的问题

逆问题初值、参数识别、部分观测下的场重建（在问题良定与归一化得当前提下）。

## 不适合的问题

方程不确定或混沌系统长期预测；仅靠 PINN 无数据锚点的外推。

## 计算成本 / 可扩展性

高维时空区域上自动微分与残差采样成本高；与经典求解器混合更常见。

## 可解释性

物理项可检查；网络部分仍黑箱。

## 部署约束

需与数值验证流程绑定；版本化 PDE 系数与单位。

## 失败模式

优化病态、权重失衡导致「满足网络不满足物理」或反之。

## 与替代方法比较

与 **神经算子** 相比：PINN 偏单问题求解；算子学习偏族映射。

!!! warning "When NOT"

    当 PDE 形式本身不可靠或缺少边界/初值信息时，不应期待 PINN 自动纠错。

## 另见

- [神经算子](#neural-operator)  
- [科学仿真](../scientific-simulation/index.md)  
- [Scientific ML selection](../../decision-protocols/scientific-ml-selection.md)

