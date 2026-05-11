# MethodSpace

MethodSpace 是一个**混合知识库 + 可执行工程实验室**：用 MkDocs 组织「问题 → 方法 → 约束 → 失败模式」的决策知识，并用 Python 示例提供**可复现的验证骨架**。

## 不是什么

- 教程网站、模型动物园、排行榜、论文摘要合集或「最强模型清单」。

## 是什么

- AI 方法论图谱（问题结构优先）
- 面向工程约束的方法选型与排除规则
- 可运行的最小实验与基准脚本（强调 **WHY**，而非仅 HOW）

## 快速开始

### 文档站（MkDocs + Material）

```bash
python -m pip install -r requirements-docs.txt
mkdocs serve
```

若默认 PyPI 镜像返回 **403**，可临时指定官方索引，例如：

```bash
python -m pip install -r requirements-docs.txt -i https://pypi.org/simple
python -m pip install -e . -i https://pypi.org/simple
```

浏览器打开 `http://127.0.0.1:8000` 查看站点。生产构建：

```bash
mkdocs build --strict
```

### Python 示例（可选依赖分组）

```bash
python -m pip install -e ".[xgboost,torch]"
```

各示例目录见 [`examples/`](examples/)，每个 `README.md` 说明**适用问题、数据结构与何时不应外推**。

### 仓库与文档互链

- 文档内指向源码的链接使用 `mkdocs.yml` 中的 `repo_url`（默认占位：`your-org/MethodSpace`），发布前请替换为你的组织与仓库名。

## 目录一览

| 路径 | 说明 |
|------|------|
| `docs/` | 方法论主站（**问题空间为根**：`problem-space/<slug>/` 含 `data-geometry`、`constraints`、`evidence`、`failure-regions`、`candidate-methods`） |
| `examples/` | 端到端可运行示例 |
| `experiments/` | 扩展消融与多配置复现 |
| `benchmarks/` | 延迟/吞吐等可重复测量 |
| `notebooks/` | 横切分析 |
| `src/methodspace/` | 共享轻量库（指标、路由模拟、计时） |
| `ontology/` | `export_knowledge_graph.py` 生成的 `ontology.json` / `edges.json`（CI 每次构建刷新） |
| `datasets/` | 数据清单与下载说明（不放侵权大文件） |

详见 [`CONTRIBUTING.md`](CONTRIBUTING.md)。

## 许可证

MIT，见 [`LICENSE`](LICENSE)。
