# 2.2 Spring Boot & Full-Stack Backend（Spring Boot 核心框架与全栈脚手架）

本目录聚焦 Spring Boot 后端开发实战，涵盖 RESTful API 设计、Spring Data JPA、Spring Security + JWT 无状态鉴权、容器化打包与前后端全栈联调。

---

## 第一部分：英文完整学习线（English Track）

### 1. `EN/` 已落盘资源清单
| 文件 / 仓库名 | 类型 | 核心价值 |
| :--- | :--- | :--- |
| `EN/full-stack-with-react-and-spring-boot` | Git 仓库 | in28Minutes 经典 Spring Boot + React 全栈实战仓库，逐步演进 REST API、CORS 与安全认证 |
| `EN/ToDo-Full-Stack-App` | Git 仓库 | 基于 Spring Boot + Spring Security JWT + JPA + Swagger 的轻量级全栈脚手架 |
| `EN/spring-boot-fullstack` | Git 仓库 | 生产级 Spring Boot 全栈工程模板，集成 Docker/Jib 镜像构建与 GitHub Actions 自动部署 |

### 2. 英文线学习与实操顺序
- **预计总耗时**：25 ~ 35 小时
- **环境依赖**：JDK 17+、Maven 3.8+、Node.js 18+、Docker Desktop
- **推荐学习路径**：
  1. **全栈入门与 REST 联调（10h）**：启动 `EN/full-stack-with-react-and-spring-boot`，理解 Controller/Service/Repository 分层与前后端跨域（CORS）配置。
  2. **JWT 无状态鉴权与 Swagger（10h）**：研读并运行 `EN/ToDo-Full-Stack-App`，调试 Spring Security 过滤器链与 JWT Token 签发/校验流程。
     ```bash
     cd EN/ToDo-Full-Stack-App
     mvn spring-boot:run
     ```
  3. **生产化打包与容器部署（8h）**：研究 `EN/spring-boot-fullstack` 的多阶段构建与配置文件分离（`application-prod.yml`）。

### 3. 英文线阶段通关自检标准
- [ ] 能独立搭建一个包含统一异常处理（`@RestControllerAdvice`）、参数校验（`@Valid`）与分页查询的 REST 服务。
- [ ] 能实现基于 Spring Security + JWT 的登录注册、角色权限控制与接口放行策略。
- [ ] 能将 Spring Boot 应用打包为轻量级 Docker 镜像并连接外部 MySQL/PostgreSQL 启动。

---

## 第二部分：中文独立学习线（Chinese Track）

### 1. `ZH/` 已落盘资源清单
| 文件 / 仓库名 | 类型 | 核心价值 |
| :--- | :--- | :--- |
| `ZH/mall-learning` | Git 仓库 | 知名开源电商项目 `mall` 的完整配套教程，涵盖 Spring Boot、MyBatis、Redis、Elasticsearch、RabbitMQ 与 Docker 部署 |

### 2. 中文线学习与实操顺序
- **预计总耗时**：25 ~ 35 小时
- **推荐学习路径**：
  1. **基础架构搭建（8h）**：阅读 `ZH/mall-learning` 的环境搭建与基础框架章节（Swagger、MyBatis Generator、统一返回体）。
  2. **核心中间件集成（12h）**：按教程依次完成 Redis 缓存、Spring Security + JWT、OSS 文件上传与 RabbitMQ 延迟队列取消订单实战。
  3. **搜索与部署（8h）**：学习 Elasticsearch 商品搜索与 Docker Compose 一键部署。

### 3. 中文线阶段通关自检标准
- [ ] 掌握 Spring Boot 自动装配（`@EnableAutoConfiguration` + `AutoConfiguration.imports`）与 Starter 封装原理。
- [ ] 能熟练整合 MyBatis/JPA、Redis 缓存与异步消息队列解决真实业务场景问题。

---

## 第三部分：进阶源码推荐与外部扩展链接（Kernel Source & External Links）

### 核心框架内核源码推荐（建议按模块切入）
- **Spring Boot 官方源码**：<https://github.com/spring-projects/spring-boot>
  - **切入点**：`spring-boot-project/spring-boot-autoconfigure/`（自动装配机制）、`SpringApplication.java`（启动生命周期）。
- **Spring Framework 官方源码**：<https://github.com/spring-projects/spring-framework>
  - **切入点**：`spring-context`（IoC 容器 `refresh()` 流程）、`spring-webmvc`（`DispatcherServlet` 请求分发）。

### 外部扩展资源与网盘索引
- **Spring Boot 官方文档**：<https://docs.spring.io/spring-boot/index.html>
- **mall-learning 在线文档站**：<https://www.macrozheng.com/>
