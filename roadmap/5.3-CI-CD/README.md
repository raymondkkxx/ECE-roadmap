# 5.3 CI/CD Pipelines & GitHub Actions（持续集成与持续交付流水线）

本目录聚焦自动化测试、代码静态检查（Lint）、容器镜像构建推送及自动化部署流水线模板，重点以 GitHub Actions 为核心落地载体。

---

## 第一部分：英文完整学习线（English Track）

### 1. `EN/` 已落盘资源清单
| 文件 / 仓库名 | 类型 | 核心价值 |
| :--- | :--- | :--- |
| `EN/awesome-actions` | Git 仓库 | 社区精选 GitHub Actions 生态大全，覆盖测试、构建、Docker 发布、安全扫描与通知集成 |
| `EN/spring-boot-fullstack-cicd` | Git 仓库 | 完整可参考的全栈 CI/CD 实战仓库，内置 `.github/workflows/` 自动化构建、镜像打包与部署流水线 |

### 2. 英文线学习与实操顺序
- **预计总耗时**：10 ~ 14 小时
- **环境依赖**：GitHub 账号、Docker Hub / GHCR 账号、act（可选，用于本地调试 GitHub Actions）
- **推荐学习路径**：
  1. **Workflow 语法与真实流水线解剖（6h）**：精读 `EN/spring-boot-fullstack-cicd/.github/workflows/` 下的 YAML 文件，理解 `on`、`jobs`、`needs`、`secrets` 与缓存策略（`actions/cache`）。
  2. **生态检索与模板组装（6h）**：浏览 `EN/awesome-actions/README.md`，为自己的 Go / Java / React / Python 项目编写包含 Lint + 单元测试 + Docker Build & Push 到 GHCR 的 `.github/workflows/ci.yml`。

### 3. 英文线阶段通关自检标准
- [ ] 能独立编写支持 Pull Request 自动触发单测 + `golangci-lint`/`eslint`/`mvn test` 的 CI 流水线，并在失败时阻断合并。
- [ ] 能配置带 Tag 触发的多架构 Docker 镜像构建并推送至 `ghcr.io`（GitHub Container Registry）。

---

## 第二部分：中文独立学习线（Chinese Track）

### 1. `ZH/` 已落盘资源清单
> 说明：GitHub Actions 官方简体中文文档与国内权威教程以在线结构化文档为主，本目录 `ZH/` 保持精简，不混入英文资料；请直接使用下方中文官方与社区入口学习。

### 2. 中文线学习与实操顺序
- **预计总耗时**：6 ~ 8 小时
- **推荐学习路径**：
  1. **5 分钟快速建立概念（2h）**：阅读阮一峰《GitHub Actions 入门教程》，跑通第一个自动构建发布 Workflow。
  2. **多语言生产模板实战（5h）**：参照 GitHub Actions 官方中文文档中的 Java/Maven、Go、Node.js 与 Docker 发布指南，为本地仓库配置完整 CI/CD。

### 3. 中文线阶段通关自检标准
- [ ] 清晰掌握 `Workflow -> Job -> Step -> Action` 四层结构以及 `GITHUB_TOKEN` 权限最小化配置。

---

## 第三部分：进阶源码推荐与外部扩展链接（Kernel Source & External Links）

### 核心框架内核源码推荐（建议按模块切入）
- **GitHub Actions Runner 官方源码**：<https://github.com/actions/runner>
  - **切入点**：`src/Runner.Worker/`（任务调度与 Step 执行引擎）。
- **Argo CD（K8s GitOps CD 引擎）**：<https://github.com/argoproj/argo-cd>
  - **切入点**：`controller/`（集群期望状态与实际状态同步逻辑）。

### 外部扩展资源与网盘索引
- **GitHub Actions 官方简体中文文档**：<https://docs.github.com/zh/actions>
- **阮一峰 GitHub Actions 入门教程**：<https://www.ruanyifeng.com/blog/2019/09/getting-started-with-github-actions.html>
