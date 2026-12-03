# 1.3 LeetCode & Interview Patterns（高频面试算法题解与刷题模板）

本目录聚焦技术面试高频算法题型，通过“题型模板 + 分类刷题 + 多语言对照”高效突破大厂算法笔试与白板面试。

---

## 第一部分：英文完整学习线（English Track）

### 1. `EN/` 已落盘资源清单
| 文件 / 仓库名 | 类型 | 核心价值 |
| :--- | :--- | :--- |
| `EN/Algorithm_Templates` | Git 仓库 | 高频面试通用解题模板（滑动窗口、双指针、单调栈、回溯、BFS/DFS、动态规划） |
| `EN/neetcode-leetcode` | Git 仓库 | NeetCode 150 / Blind 75 经典路线图对应题解，覆盖 Python / Java / C++ / JS |
| `EN/leetcode-solutions` | Git 仓库 | 按专题分类的 LeetCode 题解集合，适合按标签查漏补缺 |

### 2. 英文线学习与实操顺序
- **预计总耗时**：40 ~ 60 小时
- **环境依赖**：Python 3.10+ / JDK 17+ / g++（任选其一作为主力刷题语言）
- **推荐学习路径**：
  1. **模板先行（8h）**：精读 `EN/Algorithm_Templates`，整理出二分查找、滑动窗口、回溯、并查集与拓扑排序的个人代码模板库。
  2. **Blind 75 核心突破（20h）**：按 `EN/neetcode-leetcode` 分类刷通数组与哈希、双指针、滑动窗口、树与图、动态规划 75 道核心题。
  3. **NeetCode 150 进阶（20h）**：结合 `EN/leetcode-solutions` 补齐二维 DP、区间调度、位运算与高级图论高频题。

### 3. 英文线阶段通关自检标准
- [ ] Blind 75 题单能在不看题解的情况下独立 AC 90% 以上，Medium 题平均耗时 <= 25 分钟。
- [ ] 面对新题能快速识别所属套路（如“求子数组和 -> 前缀和/滑动窗口”、“求方案数/最值 -> DP/回溯”）。

---

## 第二部分：中文独立学习线（Chinese Track）

### 1. `ZH/` 已落盘资源清单
| 文件 / 仓库名 | 类型 | 核心价值 |
| :--- | :--- | :--- |
| `ZH/leetcode-master` | Git 仓库 | 《代码随想录》完整刷题路线，按由浅入深顺序讲解 200+ 经典题并附多语言代码 |
| `ZH/fucking-algorithm` | Git 仓库 | 《labuladong 的算法小抄》，提炼二叉树、回溯、BFS、动态规划状态转移通用框架 |

### 2. 中文线学习与实操顺序
- **预计总耗时**：40 ~ 55 小时
- **推荐学习路径**：
  1. **框架建立（12h）**：优先阅读 `ZH/fucking-algorithm` 中的“核心框架汇总”章节，掌握递归树与状态转移思维。
  2. **系统刷题（30h）**：严格按照 `ZH/leetcode-master` 的目录顺序（数组 -> 链表 -> 哈希表 -> 字符串 -> 栈与队列 -> 二叉树 -> 回溯 -> 贪心 -> 动态规划 -> 单调栈）每日推进 3~5 题。

### 3. 中文线阶段通关自检标准
- [ ] 熟练掌握动态规划五步法（dp 数组含义、递推公式、初始化、遍历顺序、打印调试）。
- [ ] 能在白板环境下流畅写出 Top K、LRU、合并 K 个升序链表、岛屿数量、编辑距离等高频压轴题。

---

## 第三部分：进阶源码推荐与外部扩展链接（Kernel Source & External Links）

### 核心框架内核源码推荐（建议按模块切入）
- **Google Abseil / LLVM ADT 容器与算法**：<https://github.com/abseil/abseil-cpp>
  - **切入点**：`absl/container/flat_hash_map.h`（SwissTable 工业级高性能哈希表）、`absl/algorithm/`。

### 外部扩展资源与网盘索引
- **NeetCode 150 在线刷题路线**：<https://neetcode.io/practice>
- **代码随想录官方在线文档**：<https://programmercarl.com/>
- **labuladong 算法网站**：<https://labuladong.online/algo/>
