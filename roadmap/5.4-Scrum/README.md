# 5.4 Agile & Scrum Methodology（敏捷开发与 Scrum 工程落地）

本目录聚焦工业界主流敏捷开发框架 Scrum 的核心角色、仪式（Ceremonies）、工件（Artifacts）以及在 GitHub Projects / Jira 中的工程落地规范。

---

## 第一部分：英文完整学习线（English Track）

### 1. `EN/` 已落盘资源清单
| 文件 / 仓库名 | 类型 | 核心价值 |
| :--- | :--- | :--- |
| `EN/2020-Scrum-Guide-US.pdf` | 官方 PDF | Scrum 创始人 Ken Schwaber & Jeff Sutherland 编写的 2020 最新版官方英文指南（权威定义） |

### 2. 英文线学习与实操顺序
- **预计总耗时**：4 ~ 6 小时
- **环境依赖**：PDF 阅读器、GitHub Projects（用于实操看板）
- **推荐学习路径**：
  1. **精读官方权威定义（3h）**：通读 `EN/2020-Scrum-Guide-US.pdf`（仅 14 页），彻底厘清 Scrum Theory（透明、检视、适应）、Scrum Team（PO / SM / Developers）与五大事件。
  2. **GitHub Projects 看板实战（2h）**：结合正在进行的后端或 AI 项目，在 GitHub Projects 建立 `Product Backlog -> Sprint Backlog -> In Progress -> In Review -> Done` 看板，并配置 User Story 与 Story Point 标签。

### 3. 英文线阶段通关自检标准
- [ ] 能准确区分 Product Backlog、Sprint Backlog 与 Increment（增量）及各自对应的承诺（Product Goal、Sprint Goal、Definition of Done）。
- [ ] 能主持或参与规范的 Sprint Planning、Daily Scrum（15 分钟同步阻塞）、Sprint Review 与 Sprint Retrospective。

---

## 第二部分：中文独立学习线（Chinese Track）

### 1. `ZH/` 已落盘资源清单
| 文件 / 仓库名 | 类型 | 核心价值 |
| :--- | :--- | :--- |
| `ZH/2020-Scrum-Guide-Chinese-Simplified.pdf` | 官方 PDF | ScrumGuides.org 官方认证 2020 版《Scrum 指南》简体中文版 |

### 2. 中文线学习与实操顺序
- **预计总耗时**：3 ~ 5 小时
- **推荐学习路径**：
  1. **核心术语对齐（2h）**：精读 `ZH/2020-Scrum-Guide-Chinese-Simplified.pdf`，准确掌握产品负责人（PO）、Scrum Master、冲刺（Sprint）与“完成的定义（DoD）”等标准中文术语。
  2. **个人/团队研发规范制定（2h）**：为自己的工程项目编写一份 `CONTRIBUTING.md` 与 PR 模板，将 DoD（单测通过、Lint 无报错、CI 变绿、Code Review 完成）固化到团队规范中。

### 3. 中文线阶段通关自检标准
- [ ] 能够在团队面试或项目复盘中清晰说明如何拆解 Epic -> User Story，以及如何利用燃尽图（Burndown Chart）追踪 Sprint 进度。

---

## 第三部分：进阶源码推荐与外部扩展链接（Kernel Source & External Links）

### 核心工具与规范参考
- Scrum 属于方法论规范而非代码框架，建议结合开源项目协作仓库研读真实 Issue/PR/Milestone 工作流（如 `github.com/kubernetes/kubernetes` 的 `KEP` 提案与 Release 周期管理）。

### 外部扩展资源与网盘索引
- **Scrum.org 官方学习资源中心**：<https://www.scrum.org/resources/what-is-scrum>
- **Scrum Guides 多语言官方下载页**：<https://scrumguides.org/download.html>
