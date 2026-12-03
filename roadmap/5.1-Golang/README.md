# 5.1 Golang & Distributed Systems（Go 语言核心与分布式系统实战）

本目录聚焦云原生第一语言 Go 的并发编程（Goroutine / Channel / Context）以及独立从零构建分布式缓存、KV 存储与 RPC 框架的实战训练。

---

## 第一部分：英文完整学习线（English Track）

### 1. `EN/` 已落盘资源清单
| 文件 / 仓库名 | 类型 | 核心价值 |
| :--- | :--- | :--- |
| `EN/learn-go-with-tests` | Git 仓库 | 通过测试驱动开发（TDD）系统学习 Go 核心语法、接口、并发原语、Select、Sync 与 HTTP 服务 |
| `EN/olric` | Git 仓库 | 生产级 Go 分布式内存 KV 存储与缓存引擎，适合研读集群成员管理、分片路由与一致性协议 |

### 2. 英文线学习与实操顺序
- **预计总耗时**：25 ~ 35 小时
- **环境依赖**：Go 1.22+、Protocol Buffers (`protoc`)
- **推荐学习路径**：
  1. **TDD 掌握 Go 核心与并发（14h）**：按 `EN/learn-go-with-tests` 章节顺序手写代码并运行竞态检测：
     ```bash
     cd EN/learn-go-with-tests
     go test -race ./...
     ```
  2. **工业级分布式缓存源码参考（12h）**：研读 `EN/olric` 的 `internal/dmap/` 与集群节点发现模块，理解分布式内存存储在 Go 中的工程组织。

### 3. 英文线阶段通关自检标准
- [ ] 熟练使用 `context.WithTimeout` / `WithCancel` 控制 Goroutine 生命周期，杜绝协程泄漏。
- [ ] 能使用 `go test -race` 定位并消除并发读写竞争（Data Race）。
- [ ] 理解 Go Interface 隐式实现与 `sync.Mutex`/`sync.RWMutex`/`sync.WaitGroup` 的最佳实践。

---

## 第二部分：中文独立学习线（Chinese Track）

### 1. `ZH/` 已落盘资源清单
| 文件 / 仓库名 | 类型 | 核心价值 |
| :--- | :--- | :--- |
| `ZH/7days-golang` | Git 仓库 | Geektutu 开源《7天用Go从零实现系列》，包含分布式缓存 `GeeCache`、RPC 框架 `GeeRPC`、Web 框架 `Gee` 与 ORM `GeeORM` |

### 2. 中文线学习与实操顺序
- **预计总耗时**：20 ~ 30 小时
- **推荐学习路径**：
  1. **从零实现分布式缓存 GeeCache（12h）**：重点攻克 `ZH/7days-golang/gee-cache/`，7 天依次实现 LRU 淘汰、单机并发缓存、HTTP 服务端、一致性哈希节点选择、分布式节点通信与 `singleflight` 防缓存击穿。
     ```bash
     cd ZH/7days-golang/gee-cache/day7-proto-buf
     go test -v ./...
     ```
  2. **从零实现 RPC 框架 GeeRPC（10h）**：进入 `ZH/7days-golang/gee-rpc/`，完成编解码协议、超时处理、负载均衡与注册中心服务发现。

### 3. 中文线阶段通关自检标准
- [ ] 能不看源码独立复现“LRU + 一致性哈希 + `singleflight` + HTTP/gRPC 节点通信”的迷你分布式缓存系统。
- [ ] 能讲清 `singleflight` 如何合并同一时刻的并发回源请求。

---

## 第三部分：进阶源码推荐与外部扩展链接（Kernel Source & External Links）

### 核心框架内核源码推荐（建议按模块切入）
- **Go 官方标准库与运行时源码**：<https://github.com/golang/go>
  - **切入点**：`src/runtime/proc.go`（GMP 调度模型）、`src/runtime/chan.go`（Channel 底层环形队列与锁机制）、`src/sync/mutex.go`。
- **Groupcache（GeeCache 原型）**：<https://github.com/golang/groupcache>

### 外部扩展资源与网盘索引
- **Go 官方中文教程与 Effective Go**：<https://go.dev/doc/effective_go>
- **7天用 Go 从零实现系列在线博客**：<https://geektutu.com/post/gee.html>
