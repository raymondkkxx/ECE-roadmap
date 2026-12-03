# 6.2 Generative AI Applications（生成式 AI 工程应用实战）

本目录聚焦生成式 AI 工程落地全景图，涵盖多模型统一接入（OpenAI / Gemini / DeepSeek / Ollama）、多模态应用、MCP 工具协议与百余个开箱即用 AI 应用模板。

---

## 第一部分：英文完整学习线（English Track）

### 1. `EN/` 已落盘资源清单
| 文件 / 仓库名 | 类型 | 核心价值 |
| :--- | :--- | :--- |
| `EN/awesome-llm-apps` | Git 仓库 | 100+ 独立可运行的生成式 AI 与 LLM 应用模板（涵盖 RAG、多智能体团队、语音 Agent、MCP 集成与多提供商支持） |
| `EN/GenAI_Agents` | Git 仓库 | 系统化 GenAI Agent 教程与 Notebook 合集，覆盖从基础对话机器人到复杂规划与自我进化系统 |

### 2. 英文线学习与实操顺序
- **预计总耗时**：20 ~ 30 小时
- **环境依赖**：Python 3.10+、Streamlit / Gradio、Docker（可选，用于本地向量库/Ollama）
- **推荐学习路径**：
  1. **多场景应用拆解（12h）**：在 `EN/awesome-llm-apps` 中挑选 `rag_tutorials/`、`mcp_ai_agents/` 与 `advanced_ai_agents/` 下的 3~5 个应用本地运行：
     ```bash
     cd EN/awesome-llm-apps/starter_ai_agents/ai_travel_agent
     pip install -r requirements.txt
     streamlit run travel_agent.py
     ```
  2. **核心模式沉淀（10h）**：在 `EN/GenAI_Agents` 中系统研读 Memory 管理、Planning 与 Reflection 模式的实现细节。

### 3. 英文线阶段通关自检标准
- [ ] 能使用统一抽象层（如 LiteLLM 或 OpenAI SDK 兼容接口）无缝切换云端模型（Gemini/GPT）与本地模型（Ollama/vLLM）。
- [ ] 能独立开发带前端交互（Streamlit/React）与后端工具调用的端到端 GenAI 应用。

---

## 第二部分：中文独立学习线（Chinese Track）

### 1. `ZH/` 已落盘资源清单
| 文件 / 仓库名 | 类型 | 核心价值 |
| :--- | :--- | :--- |
| `ZH/happy-llm` | Git 仓库 | Datawhale《Happy-LLM》：从 NLP 基础、手写 Transformer、预训练/SFT 微调到 GenAI 应用落地的完整中文教程 |

### 2. 中文线学习与实操顺序
- **预计总耗时**：20 ~ 28 小时
- **推荐学习路径**：
  1. **大模型底层与微调（12h）**：按 `ZH/happy-llm` 章节顺序学习手写 LLaMA2 结构、LoRA 微调与评测基准。
  2. **工程应用结合（8h）**：结合 `3.1-RAG/ZH/llm-universe` 完成私有化部署 + 微调/RAG 混合方案设计。

### 3. 中文线阶段通关自检标准
- [ ] 理解 Pre-training、SFT（监督微调）、RLHF/DPO 的训练目标差异及各自所需的显存与数据量级。

---

## 第三部分：进阶源码推荐与外部扩展链接（Kernel Source & External Links）

### 核心框架内核源码推荐（建议按模块切入）
- **vLLM 高性能推理引擎**：<https://github.com/vllm-project/vllm>
  - **切入点**：`vllm/core/block_manager.py`（PagedAttention 显存分页调度）。
- **LiteLLM 多模型网关**：<https://github.com/BerriAI/litellm>

### 外部扩展资源与网盘索引
- **Datawhale Happy-LLM 在线文档**：<https://datawhalechina.github.io/happy-llm/>
- **Model Context Protocol (MCP) 官方规范**：<https://modelcontextprotocol.io/>
