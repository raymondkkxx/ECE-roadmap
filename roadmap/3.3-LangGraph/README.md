# 3.3 LangGraph Stateful Workflows（LangGraph 有状态图工作流编排）

本目录聚焦基于有向图与状态机（StateGraph）的复杂 AI 工作流编排，涵盖条件分支、循环反思、人工介入（Human-in-the-loop）与持久化检查点（Checkpointer）。

---

## 第一部分：英文完整学习线（English Track）

### 1. `EN/` 已落盘资源清单
| 文件 / 仓库名 | 类型 | 核心价值 |
| :--- | :--- | :--- |
| `EN/awesome-LangGraph` | Git 仓库 | LangGraph 生态精选集合，汇总多智能体架构、状态管理、RAG 模板与最佳实践 |
| `EN/langgraph-llms.txt` | 官方索引 | LangGraph 官方 `llms.txt` 文档索引，覆盖 StateGraph、MemorySaver、Subgraphs 等核心 API |

### 2. 英文线学习与实操顺序
- **预计总耗时**：15 ~ 22 小时
- **环境依赖**：Python 3.10+、`langgraph`、`langchain-core`
- **推荐学习路径**：
  1. **核心图模型（6h）**：结合 `EN/langgraph-llms.txt` 与 `3.2-LangChain/EN/langchain-langgraph-tutorial` 中的 LangGraph 部分，掌握 `StateGraph`、`TypedDict`/`Annotated` 状态归约（Reducer）与 `add_conditional_edges`。
  2. **Agentic RAG 与多智能体图（10h）**：在 `EN/awesome-LangGraph` 中挑选 Corrective RAG（CRAG）与 Supervisor 多智能体案例复现。

### 3. 英文线阶段通关自检标准
- [ ] 能独立设计包含循环边（Loop）与条件路由的 `StateGraph`，例如“检索 -> 相关性评分 -> 重写查询再检索 -> 生成”。
- [ ] 掌握 `Checkpointer`（如 `MemorySaver` / `SqliteSaver`）实现多轮会话持久化与 `interrupt_before` 人工审批断点。

---

## 第二部分：中文独立学习线（Chinese Track）

### 1. `ZH/` 已落盘资源清单
| 文件 / 仓库名 | 类型 | 核心价值 |
| :--- | :--- | :--- |
| `ZH/hello-agents` | Git 仓库 | Datawhale《从零开始构建智能体》，包含 ReAct、Plan-and-Solve、Reflection 范式及 LangGraph 实战章节 |

### 2. 中文线学习与实操顺序
- **预计总耗时**：12 ~ 18 小时
- **推荐学习路径**：
  1. **手写范式（6h）**：阅读 `ZH/hello-agents` 前期章节，先不依赖框架手写 ReAct 循环。
  2. **图编排落地（8h）**：进入框架实战章节，对照学习如何用 LangGraph 将线性链升级为有状态循环图。

### 3. 中文线阶段通关自检标准
- [ ] 能清晰对比普通 DAG（有向无环图）与 LangGraph（支持循环与状态快照）在 Agent 场景下的核心优势。

---

## 第三部分：进阶源码推荐与外部扩展链接（Kernel Source & External Links）

### 核心框架内核源码推荐（建议按模块切入）
- **LangGraph 官方源码**：<https://github.com/langchain-ai/langgraph>
  - **切入点**：`libs/langgraph/langgraph/graph/state.py`（StateGraph 编译）、`pregel/`（受 Google Pregel 启发的超步执行引擎）。

### 外部扩展资源与网盘索引
- **LangGraph 官方文档**：<https://langchain-ai.github.io/langgraph/>
- **Datawhale Hello-Agents 在线阅读**：<https://datawhalechina.github.io/hello-agents/>
