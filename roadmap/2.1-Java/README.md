# 2.1 Java Core & Modern Java（Java 核心基础与现代特性实战）

本目录聚焦第一阶段后端主力语言 Java 的语法基础、面向对象设计、集合框架、Java 8+ 函数式编程与并发异步编程实战。

---

## 第一部分：英文完整学习线（English Track）

### 1. `EN/` 已落盘资源清单
| 文件 / 仓库名 | 类型 | 核心价值 |
| :--- | :--- | :--- |
| `EN/JavaTutorialForBeginners` | Git 仓库 | in28Minutes 系统化 Java 基础实战项目，涵盖 OOP、集合、泛型、异常与多线程编程 |
| `EN/java8-tutorial` | Git 仓库 | 极简精炼的现代 Java 指南，深入 Lambda、Stream API、Optional 与并发 CompletableFuture |

### 2. 英文线学习与实操顺序
- **预计总耗时**：18 ~ 24 小时
- **环境依赖**：JDK 17+（推荐 Eclipse Temurin）、Maven 3.8+、IntelliJ IDEA / VS Code
- **推荐学习路径**：
  1. **核心语法与 OOP（10h）**：通读并运行 `EN/JavaTutorialForBeginners` 中的各模块示例，巩固封装/继承/多态、接口与异常处理。
  2. **现代 Java 特性与异步并发（8h）**：精读 `EN/java8-tutorial/README.md`，并在本地运行 `src/` 下的 Stream 流式处理、`AtomicInteger` 与 `CompletableFuture` 示例。
     ```bash
     cd EN/java8-tutorial
     mvn test-compile
     ```

### 3. 英文线阶段通关自检标准
- [ ] 能够熟练使用 Stream API 完成分组聚合、过滤映射与并行流操作。
- [ ] 理解并能使用 `CompletableFuture` 编排多任务异步调用与异常兜底。
- [ ] 掌握 `equals`/`hashCode` 契约、`Comparable`/`Comparator` 以及泛型通配符（PECS 原则）。

---

## 第二部分：中文独立学习线（Chinese Track）

### 1. `ZH/` 已落盘资源清单
| 文件 / 仓库名 | 类型 | 核心价值 |
| :--- | :--- | :--- |
| `ZH/java-books` | Git 仓库 | Java 后端工程师经典书单与核心知识路线整理（基础、JVM、并发、网络） |
| `ZH/cs-books-pan` | Git 仓库 | Java、Spring、多线程与分布式系统电子书清单及社区网盘分享链接汇总 |

### 2. 中文线学习与实操顺序
- **预计总耗时**：10 ~ 15 小时（配合精读书籍持续深化）
- **推荐学习路径**：
  1. **书单与路线定位（3h）**：查阅 `ZH/java-books/README.md`，明确《Effective Java》《Java 并发编程实战》《深入理解 Java 虚拟机》的阅读优先级。
  2. **专题补强（10h）**：结合 `1.4-Deep-Dive/ZH/JavaGuide` 的 Java 基础与并发篇，手写线程池、阻塞队列与动态代理 Demo。

### 3. 中文线阶段通关自检标准
- [ ] 能清晰解释 `HashMap`、`ConcurrentHashMap` 在 JDK 8 中的数据结构与线程安全实现。
- [ ] 理解 `synchronized` 锁升级过程与 `ReentrantLock`（AQS）的底层原理。

---

## 第三部分：进阶源码推荐与外部扩展链接（Kernel Source & External Links）

### 核心框架内核源码推荐（建议按模块切入）
- **OpenJDK 官方源码**：<https://github.com/openjdk/jdk>
  - **切入点**：`java.util.concurrent.ThreadPoolExecutor`、`java.util.concurrent.locks.AbstractQueuedSynchronizer`、`java.util.concurrent.ConcurrentHashMap`。

### 外部扩展资源与网盘索引
- **Java/CS 经典电子书网盘资源索引**：已收录于本地 `ZH/cs-books-pan/README.md`（包含仓库维护的百度网盘链接与提取码，请按需前往查看）。
- **Oracle 官方 Java 文档与教程**：<https://dev.oracle.com/learn/>
