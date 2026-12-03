# 1.2 Data Structures & Algorithms（数据结构与算法实战实现）

本目录聚焦第一阶段核心数据结构与经典算法的工程级手写实现，覆盖线性表、树、堆、图、哈希表及多语言（Python / Java / JS）标准代码范式。

---

## 第一部分：英文完整学习线（English Track）

### 1. `EN/` 已落盘资源清单
| 文件 / 仓库名 | 类型 | 核心价值 |
| :--- | :--- | :--- |
| `EN/TheAlgorithms-Python` | Git 仓库 | Python 社区维护的纯手写数据结构与算法百科全书，不依赖黑盒库，代码清晰易读 |
| `EN/TheAlgorithms-Java` | Git 仓库 | 基于 Maven 组织的标准面向对象 Java 数据结构与算法实现，附带单元测试 |
| `EN/javascript-algorithms` | Git 仓库 | 附带时间/空间复杂度速查表、Jest 单元测试与详尽原理说明的 JS/TS 算法库 |

### 2. 英文线学习与实操顺序
- **预计总耗时**：25 ~ 35 小时
- **环境依赖**：Python 3.10+、JDK 17+ & Maven、Node.js 18+
- **推荐学习路径**：
  1. **复杂度与基础结构（8h）**：从 `EN/javascript-algorithms` 的 `src/data-structures` 入手，对照复杂度表格手写链表、栈、队列、哈希表与二叉堆。
     ```bash
     cd EN/javascript-algorithms
     npm install && npm test
     ```
  2. **Python 工程实现（10h）**：在 `EN/TheAlgorithms-Python` 中精读 `data_structures/`、`sorts/`、`searches/`、`graphs/` 与 `dynamic_programming/`，运行 `pytest` 验证。
     ```bash
     cd EN/TheAlgorithms-Python
     pytest data_structures/binary_tree/
     ```
  3. **Java 强类型与泛型实现（10h）**：使用 Maven 运行 `EN/TheAlgorithms-Java` 的单元测试，重点学习泛型约束、树与图算法在 Java 中的实现。
     ```bash
     cd EN/TheAlgorithms-Java
     mvn test
     ```

### 3. 英文线阶段通关自检标准
- [ ] 能不查阅资料在 20 分钟内手写归并排序、快速排序、堆排序及二分查找变体。
- [ ] 能独立实现带扩容机制的哈希表、最小堆/最大堆、并查集（Union-Find）与 Trie 树。
- [ ] 能手写图的 BFS/DFS、Dijkstra 最短路径与拓扑排序，并准确分析时间与空间复杂度。

---

## 第二部分：中文独立学习线（Chinese Track）

### 1. `ZH/` 已落盘资源清单
| 文件 / 仓库名 | 类型 | 核心价值 |
| :--- | :--- | :--- |
| `ZH/LeetCode-Book` | Git 仓库 | Krahets《图解算法数据结构》，提供 Python / Java / C++ 三语言对照实现与高清图解 |
| `ZH/leetcode-notes` | Git 仓库 | Datawhale 开源算法与数据结构基础教程，适合零基础系统建立算法思维 |

### 2. 中文线学习与实操顺序
- **预计总耗时**：20 ~ 25 小时
- **推荐学习路径**：
  1. **入门图解（10h）**：按顺序阅读 `ZH/leetcode-notes` 中的数组、链表、哈希表、树与图基础章节。
  2. **多语言实战（12h）**：结合 `ZH/LeetCode-Book` 的剑指 Offer / 热题剖析，选择自己的主力语言（Java 或 Python）逐题手敲实现并运行验证。

### 3. 中文线阶段通关自检标准
- [ ] 能够用递归与迭代两种方式完成二叉树的前/中/后序及层序遍历。
- [ ] 掌握常见数据结构（LRU 缓存、单调栈、单调队列、优先队列）的适用场景与手写实现。

---

## 第三部分：进阶源码推荐与外部扩展链接（Kernel Source & External Links）

### 核心框架内核源码推荐（建议按模块切入）
- **JDK `java.util` 集合框架源码**：<https://github.com/openjdk/jdk>
  - **切入点**：`src/java.base/share/classes/java/util/HashMap.java`（红黑树退化与扩容）、`PriorityQueue.java`（数组二叉堆）。
- **CPython 内置容器实现**：<https://github.com/python/cpython>
  - **切入点**：`Objects/dictobject.c`（紧凑哈希表与开放寻址）、`Objects/listobject.c`（动态数组扩容策略）。

### 外部扩展资源与网盘索引
- **Big-O Cheat Sheet 在线速查**：<https://www.bigocheatsheet.com/>
- **算法可视化交互网站（VisuAlgo）**：<https://visualgo.net/>
