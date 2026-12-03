# 6.4 Observability: Prometheus + Grafana + OpenTelemetry（AI Agent 可观测性与监控看板实战）

本目录聚焦云原生与 AI Agent 系统的可观测性建设，涵盖 Prometheus 指标采集、Grafana 监控看板、OpenTelemetry（OTel）GenAI 语义规范及 OpenLIT 一键式 LLM/Agent 自动埋点。

---

## 第一部分：英文完整学习线（English Track）

### 1. `EN/` 已落盘资源清单
| 文件 / 仓库名 | 类型 | 核心价值 |
| :--- | :--- | :--- |
| `EN/openlit` | Git 仓库 | OpenTelemetry 原生 GenAI 自动埋点库，一行代码 `openlit.init()` 采集 CrewAI/LangChain/VectorDB 的 Token 消耗、延迟与异常并导出至 Prometheus/Grafana |
| `EN/dockprom` | Git 仓库 | Docker Compose 一键启动 Prometheus + Grafana + cAdvisor + Node Exporter + Alertmanager 完整监控栈 |
| `EN/grafana-llms.txt` | 官方索引 | Grafana 官方 `llms.txt` 文档索引，覆盖 Dashboards、Tempo 链路追踪与 Loki 日志查询 |

### 2. 英文线学习与实操顺序
- **预计总耗时**：16 ~ 22 小时
- **环境依赖**：Docker Desktop、Python 3.10+、`openlit`
- **推荐学习路径**：
  1. **搭建本地监控底座（4h）**：启动 `EN/dockprom`（或 OpenLIT 自带的 Docker Compose 栈），访问 `http://localhost:3000` 登录 Grafana 并熟悉 Prometheus 数据源配置：
     ```bash
     cd EN/dockprom
     docker compose up -d
     ```
  2. **AI Agent 埋点与看板实战（10h）**：进入 `EN/openlit`，将 `openlit.init(otlp_endpoint="http://localhost:4317")` 接入 `6.1-CrewAI` 或 `6.3-Agent` 的 Python 脚本，在 Grafana 中观察输入/输出 Token 趋势、模型耗时 P95、工具调用错误率与 Trace 钻取。
  3. **告警规则配置（4h）**：参照 `EN/grafana-llms.txt` 指引，配置当 Agent 错误率 > 5% 或单日 Token 费用超阈值时触发 Alertmanager 告警。

### 3. 英文线阶段通关自检标准
- [ ] 能通过 OTLP（gRPC 4317 / HTTP 4318）将 AI Agent 应用的 Metrics 与 Traces 稳定采集至 Prometheus 与 Grafana Tempo。
- [ ] 能构建包含“QPS、P95/P99 延迟、Token 吞吐量、预估成本、工具调用失败率”五大核心指标的 Grafana 监控看板。

---

## 第二部分：中文独立学习线（Chinese Track）

### 1. `ZH/` 已落盘资源清单
| 文件 / 仓库名 | 类型 | 核心价值 |
| :--- | :--- | :--- |
| `ZH/prometheus-book` | Git 仓库 | 《Prometheus 操作指南》开源中文书，系统讲解时序数据模型、PromQL 查询语言、Exporter 开发与 Grafana 告警配置 |

### 2. 中文线学习与实操顺序
- **预计总耗时**：12 ~ 16 小时
- **推荐学习路径**：
  1. **PromQL 与数据模型（8h）**：精读 `ZH/prometheus-book` 中的架构、Metric 类型（Counter / Gauge / Histogram / Summary）与 PromQL 聚合函数（`rate()`、`histogram_quantile()`）。
  2. **自定义 Exporter 与告警（6h）**：学习使用 Alertmanager 配置告警路由与静默规则，并了解服务发现机制。

### 3. 中文线阶段通关自检标准
- [ ] 能手写计算 P99 延迟与 5 分钟错误率的 PromQL 语句：如 `histogram_quantile(0.99, sum(rate(http_request_duration_seconds_bucket[5m])) by (le))`。
- [ ] 能清晰区分 Metrics（指标）、Logs（日志）与 Traces（链路追踪）三大可观测性支柱的定位与联动方式。

---

## 第三部分：进阶源码推荐与外部扩展链接（Kernel Source & External Links）

### 核心框架内核源码推荐（建议按模块切入）
- **Prometheus 官方主仓**：<https://github.com/prometheus/prometheus>
  - **切入点**：`tsdb/`（时序数据库倒排索引与压缩存储）、`promql/`（查询引擎）。
- **Grafana 官方主仓**：<https://github.com/grafana/grafana>
- **OpenTelemetry Collector**：<https://github.com/open-telemetry/opentelemetry-collector>

### 外部扩展资源与网盘索引
- **Grafana 官方文档**：<https://grafana.com/docs/>
- **OpenTelemetry GenAI Semantic Conventions**：<https://opentelemetry.io/docs/specs/semconv/gen-ai/>
- **Prometheus 操作指南在线阅读**：<https://yunlzheng.gitbook.io/prometheus-book/>
