# 3.2 LangChain & LLM Orchestration（LangChain 应用编排实战）

本目录聚焦 LLM 应用开发框架 LangChain（LCEL 表达式语言、Tool Calling、结构化输出与 Memory 管理），打通大模型与外部工具/数据源的标准化连接。

---

## 第一部分：英文完整学习线（English Track）

### 1. `EN/` 已落盘资源清单
| 文件 / 仓库名 | 类型 | 核心价值 |
| :--- | :--- | :--- |
| `EN/langchain-langgraph-tutorial` | Git 仓库 | 模块化 LangChain 到生产级工作流的渐进式实战教程（文档加载、FAISS、LCEL 与工具调用） |
| `EN/langchain-llms.txt` | 官方索引 | LangChain 官方 `llms.txt` 机器可读文档索引，方便本地离线检索与投喂 AI 辅助编程 |

### 2. 英文线学习与实操顺序
- **预计总耗时**：12 ~ 18 小时
- **环境依赖**：Python 3.10+、`langchain`、`langchain-openai` / `langchain-google-genai`
- **推荐学习路径**：
  1. **LCEL 与基础组件（8h）**：运行 `EN/langchain-langgraph-tutorial` 的基础模块，掌握 `Runnable`、`ChatPromptTemplate`、`with_structured_output` 与流式输出。
     ```bash
     cd EN/langchain-langgraph-tutorial
     pip install -r requirements.txt
     ```
  2. **RAG 与 Tool Calling（6h）**：结合 `EN/langchain-llms.txt` 查阅最新 v0.3+ API 规范，完成带自定义工具的 ReAct 链条搭建。

### 3. 英文线阶段通关自检标准
- [ ] 能使用 LCEL（`|` 管道符）串联 Prompt、LLM、OutputParser 与 Retriever，并支持 `astream` 异步流式输出。
- [ ] 能通过 `@tool` 装饰器与 Pydantic Schema 实现稳定的结构化输出与函数调用（Function Calling）。

---

## 第二部分：中文独立学习线（Chinese Track）

### 1. `ZH/` 已落盘资源清单
| 文件 / 仓库名 | 类型 | 核心价值 |
| :--- | :--- | :--- |
| `ZH/happy-llm` | Git 仓库 | Datawhale《Happy-LLM》开源教程，覆盖 NLP 基础、Transformer 手写与大模型应用框架实战 |

### 2. 中文线学习与实操顺序
- **预计总耗时**：15 ~ 20 小时
- **推荐学习路径**：
  1. **原理理解（8h）**：阅读 `ZH/happy-llm` 前四章，理解 Attention 机制、位置编码与 Tokenizer 原理。
  2. **应用实战（8h）**：跟随应用实践章节，对比原生 API 调用与框架编排的工程差异。

### 3. 中文线阶段通关自检标准
- [ ] 能说清 LLM 推理参数（`temperature`、`top_p`、`max_tokens`）对输出分布的影响及适用场景。

---

## 第三部分：进阶源码推荐与外部扩展链接（Kernel Source & External Links）

### 核心框架内核源码推荐（建议按模块切入）
- **LangChain 官方源码**：<https://github.com/langchain-ai/langchain>
  - **切入点**：`libs/core/langchain_core/runnables/`（LCEL Runnable 抽象与异步流式引擎）。

### 外部扩展资源与网盘索引
- **LangChain 官方文档与 MCP 索引**：<https://python.langchain.com/docs/introduction/>
- **LangSmith 可观测性平台**：<https://smith.langchain.com/>
