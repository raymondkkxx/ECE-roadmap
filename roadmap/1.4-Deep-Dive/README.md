# 1.4 System & Project Deep-Dive（面试项目深挖：高并发、JVM、系统设计与缓存）

本目录面向中高级/校招核心岗位技术面试，重点攻克分布式系统设计权衡、JVM 底层原理、高并发架构、数据库索引与 Redis 缓存深挖。

---

## 第一部分：英文完整学习线（English Track）

### 1. `EN/` 已落盘资源清单
| 文件 / 仓库名 | 类型 | 核心价值 |
| :--- | :--- | :--- |
| `EN/system-design-primer` | Git 仓库 | GitHub 殿堂级大规模系统设计教程，涵盖 CAP、负载均衡、分库分表、缓存与经典架构题解 |
| `EN/java-design-patterns` | Git 仓库 | 工业级 Java 设计模式与并发架构模式（Reactor、Producer-Consumer、Circuit Breaker 等） |

### 2. 英文线学习与实操顺序
- **预计总耗时**：25 ~ 35 小时
- **环境依赖**：JDK 17+ & Maven（用于运行设计模式示例）
- **推荐学习路径**：
  1. **系统设计基石（12h）**：精读 `EN/system-design-primer/README.md`，重点掌握延迟与吞吐量估算、一致性哈希、CDN、主从复制与分片策略。
  2. **经典架构实战（10h）**：演练 `EN/system-design-primer/solutions/system_design/` 下的 Twitter、URL 短链、分布式爬虫与聊天系统设计。
  3. **并发与架构模式（8h）**：在 `EN/java-design-patterns` 中运行并研读 `circuit-breaker`、`thread-pool`、`cqrs`、`saga` 等企业级模式。
     ```bash
     cd EN/java-design-patterns/circuit-breaker
     mvn test
     ```

### 3. 英文线阶段通关自检标准
- [ ] 给定任意 10 万 QPS 场景（如秒杀系统/短链服务），能在 30 分钟内完成容量估算、表结构设计、缓存策略与瓶颈优化方案。
- [ ] 能清晰对比最终一致性与强一致性方案（2PC、TCC、Saga、本地消息表）的适用边界。

---

## 第二部分：中文独立学习线（Chinese Track）

### 1. `ZH/` 已落盘资源清单
| 文件 / 仓库名 | 类型 | 核心价值 |
| :--- | :--- | :--- |
| `ZH/JavaGuide` | Git 仓库 | Java 后端面试核心宝典：覆盖 JVM 内存与 GC、JMM 并发、MySQL B+ 树与 MVCC、Redis 持久化与高可用 |
| `ZH/advanced-java` | Git 仓库 | 互联网 Java 工程师进阶知识：高并发秒杀、消息队列幂等与顺序消费、分布式锁、限流熔断降级 |

### 2. 中文线学习与实操顺序
- **预计总耗时**：30 ~ 40 小时
- **推荐学习路径**：
  1. **底层原理深挖（15h）**：精读 `ZH/JavaGuide/docs/` 下的 `java/jvm/`、`java/concurrent/`、`database/mysql/` 与 `database/redis/`。
  2. **高并发与分布式痛点（15h）**：通读 `ZH/advanced-java/docs/` 下的 `high-concurrency/`、`distributed-system/` 与 `high-availability/`，结合自己简历项目准备“问题-方案-压测指标”回答模板。

### 3. 中文线阶段通关自检标准
- [ ] 能完整讲清 MySQL InnoDB 的 B+ 树索引结构、聚簇/非聚簇索引、事务隔离级别与 MVCC + 间隙锁原理。
- [ ] 能详细分析 Redis 缓存穿透、缓存击穿、缓存雪崩及双写一致性的工程落地解法。
- [ ] 能结合项目说明线程池参数调优、JVM OOM 排查思路（`jmap`/`jstat`/MAT）及接口限流降级方案。

---

## 第三部分：进阶源码推荐与外部扩展链接（Kernel Source & External Links）

### 核心框架内核源码推荐（建议按模块切入）
- **Redis 官方源码**：<https://github.com/redis/redis>
  - **切入点**：`src/ae.c`（事件循环）、`src/dict.c`（渐进式 rehash）、`src/rdb.c` & `src/aof.c`（持久化机制）。
- **Netty 官方源码**：<https://github.com/netty/netty>
  - **切入点**：`transport/src/main/java/io/netty/channel/nio/NioEventLoop.java`（主从 Reactor 线程模型）。

### 外部扩展资源与网盘索引
- **JavaGuide 在线阅读站**：<https://javaguide.cn/>
- **Doocs Advanced-Java 在线站**：<https://doocs.github.io/advanced-java/>
- **High Scalability 真实大厂架构案例库**：<http://highscalability.com/>
