# 3.1 Retrieval-Augmented Generation（RAG 检索增强生成实战）

本目录聚焦第一阶段 AI 应用核心技术 RAG，覆盖文档解析分块、向量检索、重排序（Reranking）、GraphRAG / Self-RAG / CRAG 进阶架构与 RAGAS 评估。

---

## 第一部分：英文完整学习线（English Track）

### 1. `EN/` 已落盘资源清单
| 文件 / 仓库名 | 类型 | 核心价值 |
| :--- | :--- | :--- |
| `EN/RAG_Techniques` | Git 仓库 | NirDiamant 维护的 30+ 进阶 RAG 实战 Notebook，涵盖语义分块、融合检索、RAPTOR、GraphRAG、Self-RAG 与 CRAG |
| `EN/complex-RAG-guide` | Git 仓库 | 生产级 RAG 全流程指南：数据清洗脱敏、子图检索、幻觉过滤与 RAGAS 量化评估 |
| `EN/Awesome-RAG` | Git 仓库 | RAG 生态全景索引（主流框架、评估指标、向量数据库与经典论文列表） |

### 2. 英文线学习与实操顺序
- **预计总耗时**：20 ~ 30 小时
- **环境依赖**：Python 3.10+、Jupyter Notebook / JupyterLab、OpenAI / Gemini / Ollama API Key
- **推荐学习路径**：
  1. **基础与高级检索技巧（12h）**：在 `EN/RAG_Techniques` 中依次运行 `simple_rag.ipynb`、`semantic_chunking.ipynb`、`fusion_retrieval.ipynb` 与 `reranking.ipynb`。
     ```bash
     cd EN/RAG_Techniques
     pip install -r requirements.txt
     jupyter lab
     ```
  2. **生产级管道与评估（10h）**：研读并运行 `EN/complex-RAG-guide`，重点学习使用 RAGAS 评估 Context Precision、Faithfulness 与 Answer Relevancy。
  3. **全景拓展（3h）**：浏览 `EN/Awesome-RAG` 跟踪最新论文与评估基准。

### 3. 英文线阶段通关自检标准
- [ ] 能独立搭建“PDF 解析 -> 语义分块 -> 混合检索（BM25 + 向量）-> Cross-Encoder 重排序”完整 RAG 管道。
- [ ] 能使用 RAGAS 对检索召回率与生成忠实度进行量化评估与调优。

---

## 第二部分：中文独立学习线（Chinese Track）

### 1. `ZH/` 已落盘资源清单
| 文件 / 仓库名 | 类型 | 核心价值 |
| :--- | :--- | :--- |
| `ZH/llm-universe` | Git 仓库 | Datawhale《动手学大模型应用开发》，以搭建个人知识库助手为主线，系统讲解 Prompt、向量库与 RAG 全流程 |

### 2. 中文线学习与实操顺序
- **预计总耗时**：12 ~ 18 小时
- **推荐学习路径**：
  1. **知识库实战（12h）**：按 `ZH/llm-universe/notebook/` 目录顺序从 C1 到 C5 逐章运行代码，完成文本切分、Chroma 向量库构建与 Streamlit / Gradio 前端部署。
  2. **评估与优化（4h）**：完成 C6 章节的系统评估与常见 Bad Case 优化。

### 3. 中文线阶段通关自检标准
- [ ] 能结合开源 Embedding 模型（如 BGE-M3）与本地向量数据库（Chroma / Milvus）构建离线中文知识库问答系统。

---

## 第三部分：进阶源码推荐与外部扩展链接（Kernel Source & External Links）

### 核心框架内核源码推荐（建议按模块切入）
- **LlamaIndex 官方源码**：<https://github.com/run-llama/llama_index>
  - **切入点**：`llama-index-core/llama_index/core/node_parser/`（分块器）、`retrievers/`（检索器抽象）。
- **RAGFlow 开源引擎**：<https://github.com/infiniflow/ragflow>
  - **切入点**：`deepdoc/`（复杂 PDF/表格版面分析与深度文档解析）。

### 外部扩展资源与网盘索引
- **RAGAS 官方评估文档**：<https://docs.ragas.io/>
- **Datawhale LLM-Universe 在线阅读**：<https://datawhalechina.github.io/llm-universe/>
