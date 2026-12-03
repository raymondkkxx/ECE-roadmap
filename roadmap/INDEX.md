# ECE 全栈、分布式系统与 AI Agent 工程学习路线总览（INDEX）

本学习库围绕**三阶段工程师进阶路线**构建，全部 21 个专题目录均已落实 **EN（英文完整学习线）** 与 **ZH（中文独立学习线）** 物理隔离，严禁混编；仅收录高质量教程、面试深挖笔记、配置模板、PDF 教材、`llms.txt` 索引与可运行实战 Demo（未克隆大型内核源码主仓，相关源码推荐详见各目录 `README.md` 第三部分）。

- **资源清单**：[manifest.json](./manifest.json)
- **下载报告**：[download_report.md](./download_report.md)
- **实际占用空间**：约 **3.68 GB**（预算上限 20.00 GB）

---

## 第一阶段：CS 基础与全栈 / AI 入门

| 目录 | 专题方向 | `EN/` 核心落盘资源 | `ZH/` 核心落盘资源 | 实战指南 |
| :--- | :--- | :--- | :--- | :--- |
| `1.1-OS` | 操作系统原理与并发 | `ostep-projects`, `xv6-book-riscv-rev2.pdf`, `xv6-riscv-book` | `CS-Notes`, `CS-Books` | [README.md](./1.1-OS/README.md) |
| `1.2-Data-Structure` | 数据结构与算法实现 | `TheAlgorithms-Python`, `TheAlgorithms-Java`, `javascript-algorithms` | `LeetCode-Book`, `leetcode-notes` | [README.md](./1.2-Data-Structure/README.md) |
| `1.3-LeetCode` | 高频面试题解与模板 | `Algorithm_Templates`, `neetcode-leetcode`, `leetcode-solutions` | `leetcode-master`, `fucking-algorithm` | [README.md](./1.3-LeetCode/README.md) |
| `1.4-Deep-Dive` | 高并发 / JVM / 系统设计深挖 | `system-design-primer`, `java-design-patterns` | `JavaGuide`, `advanced-java` | [README.md](./1.4-Deep-Dive/README.md) |
| `2.1-Java` | Java 核心与现代特性 | `JavaTutorialForBeginners`, `java8-tutorial` | `java-books`, `cs-books-pan` | [README.md](./2.1-Java/README.md) |
| `2.2-Spring-Boot` | Spring Boot 后端与全栈 | `full-stack-with-react-and-spring-boot`, `ToDo-Full-Stack-App`, `spring-boot-fullstack` | `mall-learning` | [README.md](./2.2-Spring-Boot/README.md) |
| `2.3-React` | React + TypeScript 工程化 | `bulletproof-react`, `react-typescript-cheatsheet` | `zh-hans.react.dev` | [README.md](./2.3-React/README.md) |
| `3.1-RAG` | 检索增强生成与评估 | `RAG_Techniques`, `complex-RAG-guide`, `Awesome-RAG` | `llm-universe` | [README.md](./3.1-RAG/README.md) |
| `3.2-LangChain` | LangChain 编排与工具调用 | `langchain-langgraph-tutorial`, `langchain-llms.txt` | `happy-llm` | [README.md](./3.2-LangChain/README.md) |
| `3.3-LangGraph` | LangGraph 有状态图工作流 | `awesome-LangGraph`, `langgraph-llms.txt` | `hello-agents` | [README.md](./3.3-LangGraph/README.md) |

---

## 第二阶段：分布式系统与工程化进阶

| 目录 | 专题方向 | `EN/` 核心落盘资源 | `ZH/` 核心落盘资源 | 实战指南 |
| :--- | :--- | :--- | :--- | :--- |
| `4.1-Docker` | 容器化与多容器编排 | `example-voting-app`, `dockprom` | `docker_practice` | [README.md](./4.1-Docker/README.md) |
| `4.2-Kubernetes_(K8s)` | K8s 架构与集群运维 | `kubernetes-the-hard-way`, `alibabacloud-microservice-demo` | `kubernetes-handbook` | [README.md](./4.2-Kubernetes_(K8s)/README.md) |
| `4.3-Spring-Cloud` | Spring Cloud Alibaba 微服务 | `alibabacloud-microservice-demo`, `Spring-Cloud-Alibaba-Practice` | `mall-learning` | [README.md](./4.3-Spring-Cloud/README.md) |
| `5.1-Golang` | Go 核心与手写分布式系统 | `learn-go-with-tests`, `olric` | `7days-golang` | [README.md](./5.1-Golang/README.md) |
| `5.2-DevOps` | 工业界 DevOps 与排障规范 | `devops-exercises`, `DevOps-Guide` | `kubernetes-handbook-devops` | [README.md](./5.2-DevOps/README.md) |
| `5.3-CI-CD` | GitHub Actions 流水线模板 | `awesome-actions`, `spring-boot-fullstack-cicd` | 精简（见 README 中文在线官方入口） | [README.md](./5.3-CI-CD/README.md) |
| `5.4-Scrum` | 敏捷开发与 Scrum 指南 | `2020-Scrum-Guide-US.pdf` | `2020-Scrum-Guide-Chinese-Simplified.pdf` | [README.md](./5.4-Scrum/README.md) |

---

## 第三阶段：AI 工程项目升级与监控

| 目录 | 专题方向 | `EN/` 核心落盘资源 | `ZH/` 核心落盘资源 | 实战指南 |
| :--- | :--- | :--- | :--- | :--- |
| `6.1-CrewAI` | CrewAI 多智能体协同 | `crewAI-examples`, `awesome-crewai`, `crewai-llms.txt` | `hello-agents-crewai` | [README.md](./6.1-CrewAI/README.md) |
| `6.2-GenAI` | 生成式 AI 应用模板库 | `awesome-llm-apps`, `GenAI_Agents` | `happy-llm` | [README.md](./6.2-GenAI/README.md) |
| `6.3-Agent` | 生产级 AI Agent 架构 | `GenAI_Agents`, `write_a_book_with_flows_otel` | `hello-agents` | [README.md](./6.3-Agent/README.md) |
| `6.4-Grafana` | Prometheus + Grafana + OTel | `openlit`, `dockprom`, `grafana-llms.txt` | `prometheus-book` | [README.md](./6.4-Grafana/README.md) |

---

## 使用建议
1. **双语隔离原则**：英文线（`EN/`）100% 完整覆盖全部 21 个目录；中文线（`ZH/`）独立成线，适合快速建立心智模型与准备国内技术面试。
2. **推荐推进节奏**：
   - 先按 `1.1 -> 1.4` 夯实计算机基础与系统设计能力，同步每日推进 `1.3-LeetCode`。
   - 再通过 `2.1 -> 2.3` 与 `3.1 -> 3.3` 完成全栈 + AI 应用入门项目。
   - 第二阶段用 `4.1 -> 5.4` 将项目容器化、微服务化并接入 CI/CD 与 Scrum 流程（并用 Go 手写 `GeeCache`/`GeeRPC`）。
   - 第三阶段通过 `6.1 -> 6.4` 将系统升级为多智能体架构并接入 OpenTelemetry + Prometheus + Grafana 可观测性看板。
