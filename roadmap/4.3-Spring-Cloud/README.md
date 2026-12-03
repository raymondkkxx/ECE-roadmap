# 4.3 Spring Cloud & Microservices（Spring Cloud 分布式微服务架构实战）

本目录聚焦企业级 Java 微服务分布式架构，涵盖 Spring Cloud Alibaba 生态（Nacos 注册/配置中心、OpenFeign/Dubbo RPC、Sentinel 限流熔断、Seata 分布式事务与 Gateway 网关）。

---

## 第一部分：英文完整学习线（English Track）

### 1. `EN/` 已落盘资源清单
| 文件 / 仓库名 | 类型 | 核心价值 |
| :--- | :--- | :--- |
| `EN/alibabacloud-microservice-demo` | Git 仓库 | 阿里云官方云原生微服务 Demo，演示 Spring Cloud Alibaba + Apache Dubbo + Nacos + Docker/K8s 部署 |
| `EN/Spring-Cloud-Alibaba-Practice` | Git 仓库 | Spring Cloud Alibaba 综合实战项目，覆盖多模块微服务拆分、Dockerfile 构建与 K8s 集成 |

### 2. 英文线学习与实操顺序
- **预计总耗时**：20 ~ 28 小时
- **环境依赖**：JDK 17+、Maven 3.8+、Docker Desktop（用于启动 Nacos / MySQL / Redis / Seata 中间件）
- **推荐学习路径**：
  1. **基础设施拉起（4h）**：使用 Docker 启动 Nacos Server（单机模式）与 MySQL。
  2. **微服务拆解与通信（12h）**：导入 `EN/alibabacloud-microservice-demo` 与 `EN/Spring-Cloud-Alibaba-Practice`，依次调试服务注册发现、OpenFeign/Dubbo 远程调用与动态配置刷新。
     ```bash
     cd EN/alibabacloud-microservice-demo
     mvn clean package -DskipTests
     ```

### 3. 英文线阶段通关自检标准
- [ ] 能独立搭建包含 API Gateway、注册中心（Nacos）、两个业务微服务与负载均衡调用的最小微服务集群。
- [ ] 能配置 Sentinel 规则实现接口 QPS 限流与慢调用/异常比例熔断降级。

---

## 第二部分：中文独立学习线（Chinese Track）

### 1. `ZH/` 已落盘资源清单
| 文件 / 仓库名 | 类型 | 核心价值 |
| :--- | :--- | :--- |
| `ZH/mall-learning` | Git 仓库 | `mall` 电商项目微服务架构演进教程，详解 Spring Cloud Gateway、Nacos、Sentinel、Seata 与分布式链路追踪 |

### 2. 中文线学习与实操顺序
- **预计总耗时**：20 ~ 28 小时
- **推荐学习路径**：
  1. **单体到微服务演进（10h）**：精读 `ZH/mall-learning` 中 `architect/` 与 `cloud/` 相关章节，理解服务边界划分原则与配置中心统一管理。
  2. **分布式事务与高可用（10h）**：学习 Seata AT/TCC 模式解决跨库下单扣库存一致性的工程落地与补偿机制。

### 3. 中文线阶段通关自检标准
- [ ] 能清晰阐述 Nacos 与 Eureka/Consul 在 CAP 模型下的差异（AP/CP 切换）。
- [ ] 能结合电商下单场景说明 Seata AT 模式两阶段提交与全局锁回滚原理。

---

## 第三部分：进阶源码推荐与外部扩展链接（Kernel Source & External Links）

### 核心框架内核源码推荐（建议按模块切入）
- **Spring Cloud Alibaba 官方主仓**：<https://github.com/alibaba/spring-cloud-alibaba>
  - **切入点**：`spring-cloud-alibaba-starters/spring-cloud-starter-alibaba-nacos-discovery/`、`spring-cloud-starter-alibaba-sentinel/`。
- **Apache Dubbo 官方主仓**：<https://github.com/apache/dubbo>
  - **切入点**：`dubbo-rpc/`（协议与代理）、`dubbo-cluster/`（负载均衡与容错）。

### 外部扩展资源与网盘索引
- **Spring Cloud Alibaba 官方文档**：<https://sca.aliyun.com/docs/2023/overview/what-is-sca/>
- **Seata 分布式事务官方文档**：<https://seata.apache.org/zh-cn/docs/overview/what-is-seata/>
