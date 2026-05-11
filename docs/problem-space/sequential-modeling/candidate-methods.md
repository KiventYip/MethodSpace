---
title: Candidate methods
problem_space: sequential-modeling
roles:
  - ml-engineer
type: method-analysis
summary: "Consolidated candidate methods for the sequential-modeling problem family."
evidence_links: []
---

# Candidate methods

## Dqn

# DQN（Deep Q-Network）

## 核心思想

用深度网络近似 Q 函数，从回放中采样离线更新，目标网络稳定训练。

## 归纳偏置

- **值函数估计**；离散动作空间友好。  
- 回放打破相关性。

## 适合的问题

离散控制、Atari 类环境；原型研究与基线。

## 不适合的问题

连续动作精细控制；长程信用分配极难环境。

## 计算成本 / 可扩展性

样本效率常低于策略梯度族在复杂连续控制上的表现。

## 可解释性

Q 值可视化有限；策略不透明。

## 部署约束

探索与安全约束在现实系统难落地。

## 失败模式

过估计、不稳定训练：见 [RL 不稳定](failure-regions.md#unstable-rl)。

## 与替代方法比较

对连续控制常选 **PPO** 等策略方法。

!!! warning "When NOT"

    现实安全关键系统不应直接部署探索性 DQN 而无仿真与护栏。

## 另见

- [PPO](#ppo)  
- [RL 不稳定](failure-regions.md#unstable-rl)  
- [观测与评测](../../engineering-constraints/observability-and-evaluation.md)

## Ppo

# PPO（Proximal Policy Optimization）

## 核心思想

信任域思想的 **一阶近似**，裁剪目标函数限制策略更新幅度，稳定训练。

## 归纳偏置

- 直接优化随机策略；适合 **连续与离散** 动作空间的中等复杂度控制。

## 适合的问题

仿真到现实的控制原型、游戏与机器人（在仿真充分时）。

## 不适合的问题

样本极其昂贵且无高保真仿真；需要强安全证书的可证明控制。

## 计算成本 / 可扩展性

环境交互步数主导；分布式 RL 工程复杂。

## 可解释性

策略网络黑箱；需行为克隆/规则兜底解释。

## 部署约束

sim-to-real gap、延迟与观测噪声；需大量评测。

## 失败模式

奖励设计错误、局部最优、不稳定：见 [RL 不稳定](failure-regions.md#unstable-rl)。

## 与替代方法比较

相对 DQN：连续控制更常用 PPO/SAC 等。

!!! warning "When NOT"

    无仿真、无安全边界、奖励不可审计时，不应以 PPO 作为生产默认方案。

## 另见

- [DQN](#dqn)  
- [RL 不稳定](failure-regions.md#unstable-rl)  
- [安全与合规](../../engineering-constraints/safety-and-compliance.md)

## Rnn

# 循环神经网络（RNN）

## 1. 问题结构

- **有序序列** 建模；隐状态压缩历史信息。  
- 中等长度依赖、算力受限、或作为 **轻量在线** 模块。

## 2. 数据结构

- 变长序列需 padding/pack；多通道时间序列。  
- 批内长度差异大时注意计算浪费与掩码。

## 3. 工程约束

| 维度 | 说明 |
|------|------|
| 数据规模 | 小到中等亦可；长序列需正则与截断 BPTT |
| 算力 | 通常低于 Transformer；易在 CPU/边缘部署（小模型） |
| 延迟 | 逐步递归可能难并行；延迟敏感需裁剪 |
| 可解释性 | 隐状态难解释；需探针 |

## 4. 适用场景

- 传感器流、日志序列、低资源 NLP **编码器**。  
- GRU/LSTM 处理 **中长程** 优于 vanilla RNN。

## 5. 不适用场景

!!! warning "When NOT"

    - 极长程全局依赖且数据极大：Transformer 更常见。  
    - 需高吞吐 GPU 训练极长序列：递归步序瓶颈。

## 6. 失败模式

- **梯度消失/爆炸**：见 [RNN 梯度坍塌](failure-regions.md#rnn-gradient-collapse)。  
- 隐状态容量不足导致长期信息丢失。

## 7. 归纳偏置说明

- **马尔可夫阶提升**：通过隐状态总结过去；假设压缩摘要充分。

## 8. 工程权衡

| 增益 | 代价 |
|------|------|
| 参数可共享、对序列长度灵活 | 并行度差、长程优化难 |
| 部署 footprint 可控 | 表达力依赖门控与宽度 |

## 另见

- [序列建模](index.md)  
- [Transformer](#transformer)

## Transformer

# Transformer

## 1. 问题结构

- 存在 **长程依赖** 或 set-to-set/token 配对关系需可学习重加权。  
- 数据规模常 **大**（预训练尤甚）；目标为判别、生成或表征学习。  
- 多模态对齐（文本—图像—音频）在大模型栈中常见。

## 2. 数据结构

- **Token 序列**、文本、代码、离散符号经子词化；或经投影的连续 patch 序列。  
- 表格若强行 token 化需知会 **归纳偏置变弱** 与小数据风险。  
- 常配合位置编码、掩码、批内填充与长度分桶。

## 3. 工程约束

| 维度 | 说明 |
|------|------|
| 数据规模 | 从零训练通常需要海量数据；小数据依赖预训练+强正则 |
| 算力 | 标准自注意力对序列长度平方级；分布式与 KV cache 为常态 |
| 延迟 | 自回归长输出链路上限紧；需蒸馏/投机解码等工程 |
| 可解释性 | 注意力权重 **非因果解释**；需独立评测 |

## 4. 适用场景

- NLP/代码、大预训练微调、检索增强生成、需要 **统一骨干** 的多任务平台。  
- 视觉中的 ViT 路线在 **数据与正则到位** 时。

## 5. 不适用场景

!!! warning "When NOT"

    - **小样本 IID 表格** 上作为默认主模型（常被树/核方法碾压）。  
    - **极低算力、严格确定性规则可覆盖** 的业务路径。  
    - 强物理守恒且无外置约束的纯数据拟合。

## 6. 失败模式

- **小数据过拟合**、域外幻觉与证据不一致续写。  
- 长上下文 **漏读**、对检索噪声敏感。  
- 弱监督下「流畅但错误」：见 [Transformer 幻觉](../long-context-reasoning/failure-regions.md#transformer-hallucination)。

## 7. 归纳偏置说明

- **弱局部性、强表达**：通过注意力动态选择依赖，先验少于 CNN。  
- 配合大规模数据与正则，**可学习** 结构；小数据下先验不足暴露为不稳定。

## 8. 工程权衡

| 增益 | 代价 |
|------|------|
| 长程与多模态扩展路径清晰 | 训练/推理成本与系统复杂度极高 |
| 生态（预训练、工具链）成熟 | 可解释与合规成本高 |

**Typical comparisons:** [RNN](candidate-methods.md#rnn), [CNN](../low-latency-inference/candidate-methods.md#cnn), [XGBoost](../small-data-learning/candidate-methods.md#xgboost) (tabular).

**可执行对照**：[examples/transformer_vs_xgboost_tabular](https://github.com/your-org/MethodSpace/tree/main/examples/transformer_vs_xgboost_tabular)

## 另见

- [长上下文推理](../long-context-reasoning/index.md)  
- [序列建模](index.md)  
- [Method selection & LLM triage](../../decision-protocols/method-selection.md)

