# 4.1 Docker & Containerization（Docker 容器化部署实战）

本目录聚焦第二阶段容器化基建，涵盖 Dockerfile 多阶段构建、容器网络与数据卷持久化、Docker Compose 多容器编排及监控栈一键部署。

---

## 第一部分：英文完整学习线（English Track）

### 1. `EN/` 已落盘资源清单
| 文件 / 仓库名 | 类型 | 核心价值 |
| :--- | :--- | :--- |
| `EN/example-voting-app` | Git 仓库 | Docker 官方多容器微服务示例（Python + Redis + .NET/Java + PostgreSQL + Node.js），支持 Compose 与 Swarm |
| `EN/dockprom` | Git 仓库 | 基于 Docker Compose 的开箱即用容器监控栈（Prometheus + Grafana + cAdvisor + Alertmanager） |

### 2. 英文线学习与实操顺序
- **预计总耗时**：12 ~ 16 小时
- **环境依赖**：Docker Desktop（开启 WSL2 后端）或 Linux Docker Engine + Docker Compose v2
- **推荐学习路径**：
  1. **多容器微服务编排（8h）**：进入 `EN/example-voting-app`，研读 `compose.yml` 与各服务 `Dockerfile`，本地一键拉起并观察容器网络隔离：
     ```bash
     cd EN/example-voting-app
     docker compose up --build
     ```
  2. **容器监控栈实战（6h）**：运行 `EN/dockprom`，观察 cAdvisor 如何采集容器 CPU/内存/网络指标并在 Grafana 展示：
     ```bash
     cd EN/dockprom
     docker compose up -d
     ```

### 3. 英文线阶段通关自检标准
- [ ] 能为 Java (Maven) 与 React/Node 项目编写多阶段构建（Multi-stage Build）`Dockerfile`，镜像体积压缩至生产级水平。
- [ ] 熟练掌握 `docker compose` 的 `networks`、`volumes`、`healthcheck` 与 `depends_on` 条件启动配置。

---

## 第二部分：中文独立学习线（Chinese Track）

### 1. `ZH/` 已落盘资源清单
| 文件 / 仓库名 | 类型 | 核心价值 |
| :--- | :--- | :--- |
| `ZH/docker_practice` | Git 仓库 | 《Docker — 从入门到实践》官方开源仓库，系统讲解镜像、容器、仓库、Compose、Swarm 及底层 Namespace/Cgroups 原理 |

### 2. 中文线学习与实操顺序
- **预计总耗时**：12 ~ 18 小时
- **推荐学习路径**：
  1. **核心概念与实操（8h）**：按顺序阅读 `ZH/docker_practice/` 下的 `image/`、`container/`、`data_management/` 与 `network/` 章节并逐条敲命令。
  2. **底层原理与安全（6h）**：精读 `underly/`（UnionFS、Namespace、Cgroups）与 `security/` 章节。

### 3. 中文线阶段通关自检标准
- [ ] 能清晰阐述 Docker 隔离机制（Namespace）与资源限制（Cgroups）以及联合文件系统（Overlay2）的工作原理。
- [ ] 掌握常见排障命令：`docker logs -f`、`docker exec -it`、`docker inspect`、`docker stats`。

---

## 第三部分：进阶源码推荐与外部扩展链接（Kernel Source & External Links）

### 核心框架内核源码推荐（建议按模块切入）
- **Moby (Docker Engine) 官方源码**：<https://github.com/moby/moby>
  - **切入点**：`daemon/`（容器生命周期管理）、`builder/`（BuildKit 镜像构建）。
- **containerd 官方源码**：<https://github.com/containerd/containerd>
  - **切入点**：`pkg/cri/`（容器运行时接口实现）。

### 外部扩展资源与网盘索引
- **Docker 官方文档**：<https://docs.docker.com/>
- **Docker 从入门到实践在线阅读**：<https://yeasy.gitbook.io/docker_practice/>
