# 2.3 React & TypeScript Frontend（React 现代前端工程与 TypeScript 实战）

本目录聚焦第一阶段前端核心框架 React，涵盖新版 React Hooks 思维、TypeScript 强类型规范与企业级可扩展项目架构。

---

## 第一部分：英文完整学习线（English Track）

### 1. `EN/` 已落盘资源清单
| 文件 / 仓库名 | 类型 | 核心价值 |
| :--- | :--- | :--- |
| `EN/bulletproof-react` | Git 仓库 | 社区公认的生产级 React 架构最佳实践模板，涵盖目录规范、状态管理、API 层抽象与测试策略 |
| `EN/react-typescript-cheatsheet` | Git 仓库 | React + TypeScript 实战速查手册，系统梳理 Props、Hooks、事件、Context 与泛型组件类型定义 |

### 2. 英文线学习与实操顺序
- **预计总耗时**：20 ~ 28 小时
- **环境依赖**：Node.js 18+、pnpm 或 npm
- **推荐学习路径**：
  1. **TypeScript + React 类型体操（6h）**：通读 `EN/react-typescript-cheatsheet/docs/basic/`，掌握 `useState`/`useRef`/`useReducer` 与表单事件的标准类型标注。
  2. **生产级架构实战（14h）**：精读 `EN/bulletproof-react/docs/` 下的 `project-structure.md`、`api-layer.md`、`state-management.md` 与 `testing.md`，并本地运行示例应用：
     ```bash
     cd EN/bulletproof-react/apps/react-vite
     npm install
     npm run dev
     ```

### 3. 英文线阶段通关自检标准
- [ ] 能按 Feature-based（基于业务特性）组织大型 React + TypeScript 项目的目录结构。
- [ ] 能熟练区分服务端状态（React Query / TanStack Query）与客户端全局/局部状态（Zustand / Context）。
- [ ] 能对接 `2.2-Spring-Boot` 后端接口完成带 JWT 拦截器、路由守卫与表单校验的完整前端模块。

---

## 第二部分：中文独立学习线（Chinese Track）

### 1. `ZH/` 已落盘资源清单
| 文件 / 仓库名 | 类型 | 核心价值 |
| :--- | :--- | :--- |
| `ZH/zh-hans.react.dev` | Git 仓库 | React 官方新版文档（react.dev）简体中文完整翻译仓库，涵盖纯函数组件、State 快照、Effect 逃生舱等核心心智模型 |

### 2. 中文线学习与实操顺序
- **预计总耗时**：15 ~ 20 小时
- **推荐学习路径**：
  1. **核心心智模型（8h）**：直接阅读 `ZH/zh-hans.react.dev/src/content/learn/` 下的《描述 UI》《添加交互》《状态管理》章节。
  2. **Hooks 深度避坑（8h）**：重点精读《脱围机制（Escape Hatches）》章节，彻底理解 `useEffect` 的依赖项、清理函数以及何时**不需要** `useEffect`。

### 3. 中文线阶段通关自检标准
- [ ] 理解 React 渲染快照（Snapshot）、不可变数据更新及 `useEffect` 竞态清理机制。
- [ ] 能清晰解释 `useMemo`、`useCallback` 与 `React.memo` 的优化边界，避免过度优化。

---

## 第三部分：进阶源码推荐与外部扩展链接（Kernel Source & External Links）

### 核心框架内核源码推荐（建议按模块切入）
- **React 官方主仓**：<https://github.com/facebook/react>
  - **切入点**：`packages/react-reconciler/`（Fiber 架构与调度协调）、`packages/scheduler/`（时间切片与优先级调度）。

### 外部扩展资源与网盘索引
- **React 官方中文文档在线版**：<https://zh-hans.react.dev/>
- **TanStack Query（React Query）官方文档**：<https://tanstack.com/query/latest>
