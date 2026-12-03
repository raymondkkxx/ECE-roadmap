# 5.2 DevOps Engineering（工业界 DevOps 规范与运维实战）

本目录聚焦第二阶段工程化运维能力，涵盖 Linux 排障、网络与安全基线、基础设施即代码（IaC）、云原生运维及 SRE 面试/生产实战题库。

---

## 第一部分：英文完整学习线（English Track）

### 1. `EN/` 已落盘资源清单
| 文件 / 仓库名 | 类型 | 核心价值 |
| :--- | :--- | :--- |
| `EN/devops-exercises` | Git 仓库 | 涵盖 Linux、Docker、Kubernetes、AWS、Terraform、Prometheus 与网络排障的数千道实战练习与面试题库 |
| `EN/DevOps-Guide` | Git 仓库 | 开发到生产全链路配置与高效 Debug 笔记（涵盖 CI/CD、Terraform、Kubernetes 与可观测性配置） |

### 2. 英文线学习与实操顺序
- **预计总耗时**：18 ~ 25 小时
- **环境依赖**：Linux / WSL2、Docker、Terraform CLI（可选）
- **推荐学习路径**：
  1. **系统与网络排障基本功（10h）**：在 `EN/devops-exercises/topics/` 下按专题刷练 `linux/`、`networking/`、`docker/` 与 `kubernetes/` 实战题。
  2. **生产配置对照（10h）**：查阅 `EN/DevOps-Guide` 中的 Terraform、Nginx 反向代理、SSL/TLS 证书与服务监控配置模板。

### 3. 英文线阶段通关自检标准
- [ ] 熟练使用 `ss`/`netstat`、`tcpdump`、`curl -v`、`top`/`htop`、`df -h`、`journalctl` 定位网络不通、端口占用、磁盘满与 OOM Kill 问题。
- [ ] 理解基础设施即代码（IaC）幂等性原则及生产环境密钥管理（Secrets Management）规范。

---

## 第二部分：中文独立学习线（Chinese Track）

### 1. `ZH/` 已落盘资源清单
| 文件 / 仓库名 | 类型 | 核心价值 |
| :--- | :--- | :--- |
| `ZH/kubernetes-handbook-devops` | Git 仓库 | 云原生 DevOps 与集群运维实战指南（涵盖 GitOps、Service Mesh、集群安全与生产运维规范） |

### 2. 中文线学习与实操顺序
- **预计总耗时**：12 ~ 18 小时
- **推荐学习路径**：
  1. **云原生运维规范（8h）**：阅读 `ZH/kubernetes-handbook-devops` 中的最佳实践、监控告警与日志收集章节。
  2. **GitOps 理念落地（6h）**：结合 `5.3-CI-CD` 建立声明式配置仓库与集群状态自动同步流程。

### 3. 中文线阶段通关自检标准
- [ ] 能制定一套完整的“代码规范检查 -> 容器化构建 -> 灰度发布 -> 监控告警 -> 故障回滚”研发运维闭环流程。

---

## 第三部分：进阶源码推荐与外部扩展链接（Kernel Source & External Links）

### 核心框架内核源码推荐（建议按模块切入）
- **Terraform 官方源码**：<https://github.com/hashicorp/terraform>
  - **切入点**：`internal/states/`（状态文件管理）、`internal/command/`（`plan`/`apply` 依赖图执行引擎）。

### 外部扩展资源与网盘索引
- **The Twelve-Factor App（十二要素应用中文版）**：<https://12factor.net/zh_cn/>
- **Google SRE Book 免费在线阅读**：<https://sre.google/sre-book/table-of-contents/>
