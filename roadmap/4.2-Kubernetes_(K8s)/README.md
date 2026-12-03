# 4.2 Kubernetes (K8s) Orchestration（K8s 容器编排与云原生实战）

本目录聚焦云原生核心编排引擎 Kubernetes，涵盖从零手动搭建集群（理解控制面组件协作）以及微服务应用的 K8s YAML 编排与发布。

---

## 第一部分：英文完整学习线（English Track）

### 1. `EN/` 已落盘资源清单
| 文件 / 仓库名 | 类型 | 核心价值 |
| :--- | :--- | :--- |
| `EN/kubernetes-the-hard-way` | Git 仓库 | Kelsey Hightower 殿堂级教程：不用 `kubeadm`，从零生成 TLS 证书、部署 etcd、API Server、Controller Manager、Scheduler 与 Worker 节点 |
| `EN/alibabacloud-microservice-demo` | Git 仓库 | 云原生微服务示例，包含完整的 `kubernetes-manifests/` 原生 Deployment/Service YAML 编排文件 |

### 2. 英文线学习与实操顺序
- **预计总耗时**：25 ~ 35 小时
- **环境依赖**：`kubectl`、本地集群（`kind` / `minikube` / Docker Desktop K8s）或 3 台云主机/虚拟机（用于 The Hard Way）
- **推荐学习路径**：
  1. **本地 YAML 编排实战（10h）**：使用 `kind` 或 `minikube` 启动本地 K8s 集群，部署 `EN/alibabacloud-microservice-demo` 中的 manifest，调试 Pod、Deployment、Service（ClusterIP/NodePort）与 ConfigMap。
     ```bash
     kubectl apply -f "EN/alibabacloud-microservice-demo/"
     kubectl get pods -A
     ```
  2. **从零剖析集群架构（15h）**：通读并演练 `EN/kubernetes-the-hard-way/docs/`，彻底打通 kube-apiserver、etcd、kubelet、CNI 网络与 RBAC 鉴权机制。

### 3. 英文线阶段通关自检标准
- [ ] 能不查阅文档独立编写包含 `livenessProbe`/`readinessProbe`、资源 `requests/limits`、ConfigMap/Secret 挂载的 Deployment + Service YAML。
- [ ] 能清晰画出一条 `kubectl apply` 请求从 API Server、etcd 到 Scheduler 调度再到 kubelet 拉起 Pod 的完整数据流。

---

## 第二部分：中文独立学习线（Chinese Track）

### 1. `ZH/` 已落盘资源清单
| 文件 / 仓库名 | 类型 | 核心价值 |
| :--- | :--- | :--- |
| `ZH/kubernetes-handbook` | Git 仓库 | Jimmy Song（rootsongjc）维护的《Kubernetes Handbook》，国内最系统的 K8s 架构、运维、Service Mesh 与云原生生态指南 |

### 2. 中文线学习与实操顺序
- **预计总耗时**：18 ~ 25 小时
- **推荐学习路径**：
  1. **架构与核心对象（10h）**：精读 `ZH/kubernetes-handbook` 的核心概念、Pod 生命周期、网络模型（CNI / Ingress）与存储（PV/PVC/StorageClass）。
  2. **运维排障与云原生生态（8h）**：学习 Helm Chart 包管理、HPA 自动扩缩容及 Pod `CrashLoopBackOff`/`Pending` 排障流程。

### 3. 中文线阶段通关自检标准
- [ ] 熟练运用 `kubectl describe`、`kubectl logs`、`kubectl exec` 定位常见 Pod 调度失败、镜像拉取失败与探针超时问题。
- [ ] 理解 K8s Service（ClusterIP/NodePort/LoadBalancer）与 Ingress 的流量转发路径（iptables / IPVS）。

---

## 第三部分：进阶源码推荐与外部扩展链接（Kernel Source & External Links）

### 核心框架内核源码推荐（建议按模块切入）
- **Kubernetes 官方主仓**：<https://github.com/kubernetes/kubernetes>
  - **切入点**：`pkg/scheduler/`（调度器预选与优选算法）、`pkg/controller/deployment/`（控制器 Reconcile 调谐循环）、`pkg/kubelet/`（节点代理）。

### 外部扩展资源与网盘索引
- **Kubernetes 官方中文文档**：<https://kubernetes.io/zh-cn/docs/home/>
- **Kubernetes Handbook 在线阅读与 Release PDF**：<https://github.com/rootsongjc/kubernetes-handbook/releases>
