# 贡献指南

MethodSpace **不是**模型仓库或教程站，而是面向 **问题→方法映射、工程约束、数据结构、失败分析、成本–性能权衡** 的结构化知识系统。因此，每一项贡献都必须是 **角色自觉（role-aware）** 与 **结构自觉（structure-aware）** 的：先声明角色与贡献类型，再写内容。

---

## 1. 必须声明的贡献者角色（五选一）

每个 PR、以及新增或实质性修改的 `docs/**/*.md` 页，**必须**显式声明下列 **唯一** 角色：

| `role` 取值 | 职责焦点 | 核心问题 |
|-------------|----------|----------|
| `data-scientist` | 模型在不同条件下的行为、参数敏感性、训练稳定性、优化动态 | **模型表现得怎样？** |
| `domain-scientist` | 真实世界数据结构、特征的物理含义、领域对象表示、不变量与约束 | **数据在现实中长什么样？** |
| `ml-engineer` | 方法选型、性能权衡、基线对照、实践中的失效条件 | **该用哪种方法、为什么？** |
| `systems-engineer` | 延迟、成本、部署约束、路由与推理优化、SLO | **如何高效、可运维地落地？** |
| `researcher` | 归纳偏置、理论化解释、失败机理、泛化行为 | **方法在原理上为何有效或失效？** |

### 1.1 各角色**不做**的事（边界）

- **`data-scientist`**：不单独定义领域数据结构或业务规则；可与 `domain-scientist` 协作，由对方提供数据契约。  
- **`domain-scientist`**：不写「该用哪个 SOTA 模型」的选型结论为主叙事；聚焦表示与约束，引用 `ml-engineer` / `decision-guides`。  
- **`ml-engineer`**：不以排行榜 hype 代替边界分析；必须写清基线与 **When NOT**。  
- **`systems-engineer`**：不重新定义科学假设或领域特征语义；与 `domain-scientist` / `researcher` 文档互链。  
- **`researcher`**：避免脱离工程上下文的纯数学炫技；结论应能落到可检测现象或各问题空间下的 `failure-regions/`（全局索引见 `failure-cases/index.md`）。

若一项工作跨角色，仍须 **指定主角色**，并在正文或 `notes` 字段说明需其他角色补充的部分。

---

## 2. 必须的贡献元数据（YAML）

每一项贡献（PR 描述顶部 **或** 所改文档的 Markdown front matter）**必须**包含以下字段（合法 YAML，可复制模板）：

```yaml
role: ml-engineer                    # 五选一，见上表
domain: null                         # 可选；如 materials-science, drug-discovery
problem_space: small-data-learning   # 与 docs/problem-space 或 ontology 对齐的 slug
type: method-analysis                # 见下表「贡献类型」
summary: >-
  一句话说明本贡献解决的知识缺口或验证目标（中文或英文均可，需可独立理解）
```

### 2.1 `type`（贡献类型，必选其一）

| `type` 取值 | 含义 |
|-------------|------|
| `method-analysis` | 方法族能力边界、归纳偏置、与替代方法比较 |
| `data-definition` | 领域数据结构、特征语义、不变量（通常配合 `domain-scientist`） |
| `failure-case` | 失败模式：成因、触发条件、检测、缓解、替代路径 |
| `benchmark` | 可重复测量、成本/延迟/质量协议（常配合 `systems-engineer` 或 `data-scientist`） |
| `system-design` | RAG/路由/部署/观测等系统层设计说明 |

可选扩展字段（推荐在 PR 描述或 front matter 中按需补充）：

```yaml
related_docs:                        # 可选：本贡献显式依赖或更新的 docs 路径
  - docs/problem-space/small-data-learning/candidate-methods/svm.md
  - docs/problem-space/small-data-learning/failure-regions/small-scientific-overfitting.md
related_examples:                    # 可选：仓库内 examples/ 或 benchmarks/ 路径
  - examples/svm-small-scientific/
notes: >-                           # 可选：跨角色协作说明、审阅假设、已知局限
  主角色为 ml-engineer；领域特征表由 domain-scientist 在另一 PR 维护。
```

### 2.2 放在哪里

| 贡献形态 | 元数据位置 |
|----------|------------|
| 修改/新增 `docs/**/*.md` | 文件顶部 **YAML front matter** 中必须包含 `role`、`problem_space`、`type`；`domain`、`summary` 推荐与 PR 一致。 |
| 仅代码/脚本/示例（`examples/`、`benchmarks/`、`src/`） | PR 描述顶部粘贴完整 YAML 块；并在对应 `README.md` 中复述 `role` / `problem_space` / `type`（可与文档 front matter 对齐）。 |
| 二者兼有 | PR 与关键文档中的元数据应 **一致**，避免审阅歧义。 |

---

## 3. 仓库与站点链接约定

- MkDocs **只发布** `docs/` 下页面。指向 `examples/` 等仓库路径时，在 Markdown 中使用 **`repo_url` + `blob/main/...`** 的绝对链接（在 `mkdocs.yml` 中设置 `repo_url`，发布前将 `your-org/MethodSpace` 替换为真实仓库）。  
- 每个 `examples/<name>/README.md` 顶部建议包含表格：**对应文档路径**、**问题空间标签**、**工程约束**、**失败模式自查**，并补充 **贡献角色 `role`** 与本示例对应的 `type`（如 `benchmark`）。

---

## 4. 文档页面模板（在角色边界内写作）

### 问题空间（`docs/problem-space/<slug>/index.md` 及同目录切片页）

通常以 **`domain-scientist`**（数据与约束定义）或 **`ml-engineer`**（方法映射综述）为主；勿混写未声明的业务逻辑。

1. 数据结构特征  
2. 工程约束  
3. 适合的方法族  
4. 不适合的方法族  
5. 常见失败案例（链接同 slug 下 `failure-regions/`，必要时链到全局 `failure-cases/index.md`）  
6. 工程直觉（链接 `engineering-constraints/` 与相关 `examples/`）

### 条件候选方法页（`docs/problem-space/<slug>/candidate-methods/*.md`）

通常 **`ml-engineer`** 或 **`researcher`** 为主；含实验曲线时可有 **`data-scientist`** 补充段落并声明。

1. 核心思想  
2. 归纳偏置  
3. 适合的问题  
4. 不适合的问题  
5. 计算成本  
6. 可扩展性  
7. 可解释性  
8. 部署约束  
9. 失败模式（链接失败案例）  
10. 与替代方法对比  
11. **When NOT**（使用 `!!! warning` admonition）

### 页尾「另见」

链到至少：同问题或相邻问题的 `problem-space`、一个 `decision-guides` 或 `failure-regions`、一个相关工程约束或证据页。全库须满足 `docs/ontology/metadata-schema.md` 中的机器可读字段（见 `scripts/validate_doc_metadata.py`）。

---

## 5. 命名与标签

- 文档路径：`kebab-case` 英文文件名。  
- Python：`snake_case`；可安装包位于 `src/methodspace/`。  
- `tags` 与 `ontology/`、`problem_space` 切片保持一致（建议 `kebab-case`）。

---

## 6. 读者向说明

贡献者角色与写作边界的**可读版**见站内文档 [`docs/philosophy/contributor-roles.md`](docs/philosophy/contributor-roles.md)（MkDocs 构建后位于「理念」导航下）。
