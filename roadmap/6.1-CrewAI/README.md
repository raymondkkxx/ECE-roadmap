# 6.1 CrewAI Multi-Agent Orchestration（CrewAI 多智能体协同实战）

本目录聚焦第三阶段高阶多智能体协同框架 CrewAI，涵盖 Agent 角色定义（Role / Goal / Backstory）、Task 依赖编排、Sequential/Hierarchical 流程以及 CrewAI Flows 事件驱动架构。

---

## 第一部分：英文完整学习线（English Track）

### 1. `EN/` 已落盘资源清单
| 文件 / 仓库名 | 类型 | 核心价值 |
| :--- | :--- | :--- |
| `EN/crewAI-examples` | Git 仓库 | CrewAI 官方端到端实战案例库（金融分析、代码审查、旅行规划、自动化营销等多智能体协同） |
| `EN/awesome-crewai` | Git 仓库 | CrewAI 官方精选生态列表（社区项目、自定义工具模板与扩展集成） |
| `EN/crewai-llms.txt` | 官方索引 | CrewAI 官方 `llms.txt` 机器可读文档索引，涵盖最新 Flows、Memory 与 MCP 集成说明 |

### 2. 英文线学习与实操顺序
- **预计总耗时**：15 ~ 20 小时
- **环境依赖**：Python 3.10 ~ 3.12、`crewai`、`crewai-tools`、LLM API Key（OpenAI / Gemini / DeepSeek）
- **推荐学习路径**：
  1. **官方案例运行与拆解（10h）**：在 `EN/crewAI-examples` 中挑选 `starter_template`、`stock_analysis` 与 `match_profile_to_positions` 本地运行：
     ```bash
     cd EN/crewAI-examples/starter_template
     pip install -r requirements.txt
     python main.py
     ```
  2. **生态与 Flows 进阶（6h）**：结合 `EN/crewai-llms.txt` 与 `EN/awesome-crewai`，学习使用 CrewAI Flows 实现带条件分支与状态管理的复杂工作流。

### 3. 英文线阶段通关自检标准
- [ ] 能设计一个包含 Researcher、Writer、Reviewer 三个角色的 Crew，并配置自定义 Tool 与结构化 Pydantic 输出（`output_pydantic`）。
- [ ] 理解 Sequential（顺序执行）与 Hierarchical（管理者自动委派）两种 Process 模式的适用差异。

---

## 第二部分：中文独立学习线（Chinese Track）

### 1. `ZH/` 已落盘资源清单
| 文件 / 仓库名 | 类型 | 核心价值 |
| :--- | :--- | :--- |
| `ZH/hello-agents-crewai` | Git 仓库 | Datawhale《从零开始构建智能体》教程，涵盖多智能体协同核心范式、通信协议与主流框架对比实践 |

### 2. 中文线学习与实操顺序
- **预计总耗时**：10 ~ 14 小时
- **推荐学习路径**：
  1. **多智能体协同理论与手写（6h）**：阅读 `ZH/hello-agents-crewai` 中的多智能体协作章节，理解角色分工、共享记忆与冲突消解机制。
  2. **结合国产大模型落地（6h）**：使用 DeepSeek / Qwen 等兼容 OpenAI 接口的模型配置本地 CrewAI 团队运行中文任务。

### 3. 中文线阶段通关自检标准
- [ ] 能够将复杂业务需求拆解为多个职责单一的 Agent 与可验证的 Task，并避免多智能体无限互相踢皮球。

---

## 第三部分：进阶源码推荐与外部扩展链接（Kernel Source & External Links）

### 核心框架内核源码推荐（建议按模块切入）
- **CrewAI 官方主仓**：<https://github.com/crewAIInc/crewAI>
  - **切入点**：`src/crewai/crew.py`（任务调度与上下文传递）、`src/crewai/flow/`（Flows 状态机引擎）。

### 外部扩展资源与网盘索引
- **CrewAI 官方文档**：<https://docs.crewai.com/>
- **CrewAI 官方 MCP 端点**：<https://crewai.com/mcp>
