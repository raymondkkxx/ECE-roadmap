import json
import os
import subprocess
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed

ROADMAP_DIR = r"C:\Users\raymond\Desktop\ECE-roadmap\roadmap"
PROXY = "http://127.0.0.1:7890"

BANNED_KERNEL_REPOS = [
    "torvalds/linux",
    "kubernetes/kubernetes",
    "spring-projects/spring-boot",
    "facebook/react",
    "golang/go",
    "apache/dubbo",
]

MANIFEST = [
    # ================= 1.1-OS =================
    {
        "folder": "1.1-OS",
        "lang": "EN",
        "title": "ostep-projects",
        "type": "git_repo",
        "url": "https://github.com/remzi-arpacidusseau/ostep-projects",
        "est_size_mb": 20,
        "description": "Official OSTEP OS & concurrency projects (xv6 kernel & user-space C labs).",
    },
    {
        "folder": "1.1-OS",
        "lang": "EN",
        "title": "xv6-riscv-book",
        "type": "git_repo",
        "url": "https://github.com/mit-pdos/xv6-riscv-book",
        "est_size_mb": 10,
        "description": "MIT PDOS official xv6 RISC-V textbook LaTeX source & chapters.",
    },
    {
        "folder": "1.1-OS",
        "lang": "EN",
        "title": "xv6-book-riscv-rev2.pdf",
        "type": "direct_file",
        "url": "https://pdos.csail.mit.edu/6.828/2021/xv6/book-riscv-rev2.pdf",
        "est_size_mb": 5,
        "description": "MIT PDOS official xv6 RISC-V teaching OS textbook PDF.",
    },
    {
        "folder": "1.1-OS",
        "lang": "ZH",
        "title": "CS-Notes",
        "type": "git_repo",
        "url": "https://github.com/CyC2018/CS-Notes",
        "est_size_mb": 120,
        "description": "CyC2018 经典技术面试笔记，涵盖操作系统、并发、Linux 与计算机网络。",
    },
    {
        "folder": "1.1-OS",
        "lang": "ZH",
        "title": "CS-Books",
        "type": "git_repo",
        "url": "https://github.com/forthespada/CS-Books",
        "est_size_mb": 30,
        "description": "计算机经典书籍与操作系统/并发学习资料索引（含外部扩展链接）。",
    },
    {
        "folder": "1.1-OS",
        "lang": "EN",
        "title": "OSTEP Official Free Chapters & Book",
        "type": "external_link",
        "url": "https://pages.cs.wisc.edu/~remzi/OSTEP/",
        "est_size_mb": 0,
        "description": "Operating Systems: Three Easy Pieces official free online chapters.",
    },

    # ================= 1.2-Data-Structure =================
    {
        "folder": "1.2-Data-Structure",
        "lang": "EN",
        "title": "TheAlgorithms-Python",
        "type": "git_repo",
        "url": "https://github.com/TheAlgorithms/Python",
        "est_size_mb": 45,
        "description": "Clean educational data structures and algorithms implemented in Python.",
    },
    {
        "folder": "1.2-Data-Structure",
        "lang": "EN",
        "title": "TheAlgorithms-Java",
        "type": "git_repo",
        "url": "https://github.com/TheAlgorithms/Java",
        "est_size_mb": 40,
        "description": "Clean Maven-based data structures and algorithms implemented in Java.",
    },
    {
        "folder": "1.2-Data-Structure",
        "lang": "EN",
        "title": "javascript-algorithms",
        "type": "git_repo",
        "url": "https://github.com/trekhleb/javascript-algorithms",
        "est_size_mb": 25,
        "description": "Data structures and algorithms in JS with complexity cheat sheets & Jest tests.",
    },
    {
        "folder": "1.2-Data-Structure",
        "lang": "ZH",
        "title": "LeetCode-Book",
        "type": "git_repo",
        "url": "https://github.com/krahets/LeetCode-Book",
        "est_size_mb": 60,
        "description": "Krahets 图解算法与数据结构（Python/Java/C++ 多语言实战实现）。",
    },
    {
        "folder": "1.2-Data-Structure",
        "lang": "ZH",
        "title": "leetcode-notes",
        "type": "git_repo",
        "url": "https://github.com/datawhalechina/leetcode-notes",
        "est_size_mb": 50,
        "description": "Datawhale 开源数据结构与算法基础教程及图解笔记。",
    },

    # ================= 1.3-LeetCode =================
    {
        "folder": "1.3-LeetCode",
        "lang": "EN",
        "title": "Algorithm_Templates",
        "type": "git_repo",
        "url": "https://github.com/recnac-itna/Algorithm_Templates",
        "est_size_mb": 10,
        "description": "Reusable LeetCode pattern templates (sliding window, two pointers, BFS/DFS, DP).",
    },
    {
        "folder": "1.3-LeetCode",
        "lang": "EN",
        "title": "neetcode-leetcode",
        "type": "git_repo",
        "url": "https://github.com/neetcode-gh/leetcode",
        "est_size_mb": 30,
        "description": "NeetCode 150 / Blind 75 LeetCode solutions in Python, Java, C++, and JS.",
    },
    {
        "folder": "1.3-LeetCode",
        "lang": "EN",
        "title": "leetcode-solutions",
        "type": "git_repo",
        "url": "https://github.com/Favo02/leetcode",
        "est_size_mb": 20,
        "description": "Categorized LeetCode DSA solutions in Python, C++, and Java.",
    },
    {
        "folder": "1.3-LeetCode",
        "lang": "ZH",
        "title": "leetcode-master",
        "type": "git_repo",
        "url": "https://github.com/youngyangyang04/leetcode-master",
        "est_size_mb": 90,
        "description": "代码随想录：LeetCode 刷题顺序、分类总结与多语言题解。",
    },
    {
        "folder": "1.3-LeetCode",
        "lang": "ZH",
        "title": "fucking-algorithm",
        "type": "git_repo",
        "url": "https://github.com/labuladong/fucking-algorithm",
        "est_size_mb": 80,
        "description": "labuladong 的算法小抄：高频面试题套路与通用解题框架。",
    },

    # ================= 1.4-Deep-Dive =================
    {
        "folder": "1.4-Deep-Dive",
        "lang": "EN",
        "title": "system-design-primer",
        "type": "git_repo",
        "url": "https://github.com/donnemartin/system-design-primer",
        "est_size_mb": 60,
        "description": "Learn how to design large-scale systems (caching, sharding, CAP, queues).",
    },
    {
        "folder": "1.4-Deep-Dive",
        "lang": "EN",
        "title": "java-design-patterns",
        "type": "git_repo",
        "url": "https://github.com/iluwatar/java-design-patterns",
        "est_size_mb": 150,
        "description": "Production-grade Java design patterns & concurrency/architecture idioms.",
    },
    {
        "folder": "1.4-Deep-Dive",
        "lang": "ZH",
        "title": "JavaGuide",
        "type": "git_repo",
        "url": "https://github.com/Snailclimb/JavaGuide",
        "est_size_mb": 120,
        "description": "Java 学习与面试指南：JVM、并发、MySQL、Redis、高并发与系统设计深挖。",
    },
    {
        "folder": "1.4-Deep-Dive",
        "lang": "ZH",
        "title": "advanced-java",
        "type": "git_repo",
        "url": "https://github.com/doocs/advanced-java",
        "est_size_mb": 70,
        "description": "互联网 Java 工程师进阶知识：高并发、分布式、高可用与海量数据处理。",
    },

    # ================= 2.1-Java =================
    {
        "folder": "2.1-Java",
        "lang": "EN",
        "title": "java8-tutorial",
        "type": "git_repo",
        "url": "https://github.com/winterbe/java8-tutorial",
        "est_size_mb": 10,
        "description": "Modern Java tutorial covering Streams, Lambdas, CompletableFuture, and Concurrency.",
    },
    {
        "folder": "2.1-Java",
        "lang": "EN",
        "title": "JavaTutorialForBeginners",
        "type": "git_repo",
        "url": "https://github.com/in28minutes/JavaTutorialForBeginners",
        "est_size_mb": 20,
        "description": "Hands-on Java core programming tutorial with OOP, collections, and threads.",
    },
    {
        "folder": "2.1-Java",
        "lang": "ZH",
        "title": "java-books",
        "type": "git_repo",
        "url": "https://github.com/Tyson0314/java-books",
        "est_size_mb": 15,
        "description": "Java 后端程序员必读书单与核心知识整理（基础、JVM、并发、网络）。",
    },
    {
        "folder": "2.1-Java",
        "lang": "ZH",
        "title": "cs-books-pan",
        "type": "git_repo",
        "url": "https://github.com/984282569/cs-books",
        "est_size_mb": 20,
        "description": "Java/Spring/多线程/分布式电子书清单与网盘链接汇总。",
    },

    # ================= 2.2-Spring-Boot =================
    {
        "folder": "2.2-Spring-Boot",
        "lang": "EN",
        "title": "full-stack-with-react-and-spring-boot",
        "type": "git_repo",
        "url": "https://github.com/in28minutes/full-stack-with-react-and-spring-boot",
        "est_size_mb": 30,
        "description": "Step-by-step Spring Boot + React full-stack REST API & JWT examples.",
    },
    {
        "folder": "2.2-Spring-Boot",
        "lang": "EN",
        "title": "ToDo-Full-Stack-App",
        "type": "git_repo",
        "url": "https://github.com/Shubhamghude808/ToDo-Full-Stack-App",
        "est_size_mb": 15,
        "description": "Spring Boot + Spring Security JWT + JPA + Swagger full-stack starter.",
    },
    {
        "folder": "2.2-Spring-Boot",
        "lang": "EN",
        "title": "spring-boot-fullstack",
        "type": "git_repo",
        "url": "https://github.com/jcorderop/spring-boot-fullstack",
        "est_size_mb": 25,
        "description": "Production-ready Spring Boot + React + Docker + GitHub Actions template.",
    },
    {
        "folder": "2.2-Spring-Boot",
        "lang": "ZH",
        "title": "mall-learning",
        "type": "git_repo",
        "url": "https://github.com/macrozheng/mall-learning",
        "est_size_mb": 90,
        "description": "mall 企业级电商项目全套 Spring Boot 实战教程（安全、缓存、搜索、部署）。",
    },

    # ================= 2.3-React =================
    {
        "folder": "2.3-React",
        "lang": "EN",
        "title": "bulletproof-react",
        "type": "git_repo",
        "url": "https://github.com/alan2207/bulletproof-react",
        "est_size_mb": 30,
        "description": "Simple, scalable, and powerful architecture for building production React apps.",
    },
    {
        "folder": "2.3-React",
        "lang": "EN",
        "title": "react-typescript-cheatsheet",
        "type": "git_repo",
        "url": "https://github.com/typescript-cheatsheets/react",
        "est_size_mb": 20,
        "description": "Cheatsheets for experienced React developers getting started with TypeScript.",
    },
    {
        "folder": "2.3-React",
        "lang": "ZH",
        "title": "zh-hans.react.dev",
        "type": "git_repo",
        "url": "https://github.com/reactjs/zh-hans.react.dev",
        "est_size_mb": 80,
        "description": "React 官方新版文档简体中文翻译仓库（Hooks、并发特性、最佳实践）。",
    },

    # ================= 3.1-RAG =================
    {
        "folder": "3.1-RAG",
        "lang": "EN",
        "title": "RAG_Techniques",
        "type": "git_repo",
        "url": "https://github.com/NirDiamant/RAG_Techniques",
        "est_size_mb": 80,
        "description": "Advanced RAG implementations in notebooks: GraphRAG, RAPTOR, Self-RAG, CRAG.",
    },
    {
        "folder": "3.1-RAG",
        "lang": "EN",
        "title": "complex-RAG-guide",
        "type": "git_repo",
        "url": "https://github.com/FareedKhan-dev/complex-RAG-guide",
        "est_size_mb": 30,
        "description": "Production RAG pipeline guide with data cleaning, reranking, and RAGAS eval.",
    },
    {
        "folder": "3.1-RAG",
        "lang": "EN",
        "title": "Awesome-RAG",
        "type": "git_repo",
        "url": "https://github.com/noworneverev/Awesome-RAG",
        "est_size_mb": 10,
        "description": "Curated list of RAG frameworks, evaluation metrics, and key papers.",
    },
    {
        "folder": "3.1-RAG",
        "lang": "ZH",
        "title": "llm-universe",
        "type": "git_repo",
        "url": "https://github.com/datawhalechina/llm-universe",
        "est_size_mb": 90,
        "description": "Datawhale 动手学大模型应用开发：从零搭建 RAG 个人知识库助手。",
    },

    # ================= 3.2-LangChain =================
    {
        "folder": "3.2-LangChain",
        "lang": "EN",
        "title": "langchain-langgraph-tutorial",
        "type": "git_repo",
        "url": "https://github.com/DoomL/langchain-langgraph-tutorial",
        "est_size_mb": 20,
        "description": "Modular step-by-step tutorials from LangChain basics to production workflows.",
    },
    {
        "folder": "3.2-LangChain",
        "lang": "EN",
        "title": "langchain-llms.txt",
        "type": "direct_file",
        "url": "https://python.langchain.com/llms.txt",
        "est_size_mb": 2,
        "description": "Official LangChain documentation index in llms.txt format.",
    },
    {
        "folder": "3.2-LangChain",
        "lang": "ZH",
        "title": "happy-llm",
        "type": "git_repo",
        "url": "https://github.com/datawhalechina/happy-llm",
        "est_size_mb": 120,
        "description": "Datawhale 大模型原理与实战教程（含 Transformer、RAG 与应用框架实践）。",
    },

    # ================= 3.3-LangGraph =================
    {
        "folder": "3.3-LangGraph",
        "lang": "EN",
        "title": "awesome-LangGraph",
        "type": "git_repo",
        "url": "https://github.com/vonzosten/awesome-LangGraph",
        "est_size_mb": 15,
        "description": "Curated LangGraph multi-agent workflows, templates, and RAG patterns.",
    },
    {
        "folder": "3.3-LangGraph",
        "lang": "EN",
        "title": "langgraph-llms.txt",
        "type": "direct_file",
        "url": "https://langchain-ai.github.io/langgraph/llms.txt",
        "est_size_mb": 2,
        "description": "Official LangGraph documentation index in llms.txt format.",
    },
    {
        "folder": "3.3-LangGraph",
        "lang": "ZH",
        "title": "hello-agents",
        "type": "git_repo",
        "url": "https://github.com/datawhalechina/hello-agents",
        "est_size_mb": 90,
        "description": "Datawhale《从零开始构建智能体》，涵盖 ReAct、Plan-and-Solve 与 LangGraph 实战。",
    },

    # ================= 4.1-Docker =================
    {
        "folder": "4.1-Docker",
        "lang": "EN",
        "title": "example-voting-app",
        "type": "git_repo",
        "url": "https://github.com/dockersamples/example-voting-app",
        "est_size_mb": 20,
        "description": "Official Docker multi-container distributed application (Compose, Swarm, K8s).",
    },
    {
        "folder": "4.1-Docker",
        "lang": "EN",
        "title": "dockprom",
        "type": "git_repo",
        "url": "https://github.com/stefanprodan/dockprom",
        "est_size_mb": 15,
        "description": "Docker Compose monitoring stack with Prometheus, Grafana, cAdvisor, Alertmanager.",
    },
    {
        "folder": "4.1-Docker",
        "lang": "ZH",
        "title": "docker_practice",
        "type": "git_repo",
        "url": "https://github.com/yeasy/docker_practice",
        "est_size_mb": 80,
        "description": "Docker — 从入门到实践（最经典的中文 Docker 开源教程）。",
    },

    # ================= 4.2-Kubernetes_(K8s) =================
    {
        "folder": "4.2-Kubernetes_(K8s)",
        "lang": "EN",
        "title": "kubernetes-the-hard-way",
        "type": "git_repo",
        "url": "https://github.com/kelseyhightower/kubernetes-the-hard-way",
        "est_size_mb": 15,
        "description": "Bootstrap Kubernetes from scratch without kubeadm for deep architecture mastery.",
    },
    {
        "folder": "4.2-Kubernetes_(K8s)",
        "lang": "EN",
        "title": "alibabacloud-microservice-demo",
        "type": "git_repo",
        "url": "https://github.com/aliyun/alibabacloud-microservice-demo",
        "est_size_mb": 25,
        "description": "Cloud-native microservice demo with Docker Compose and Kubernetes YAML manifests.",
    },
    {
        "folder": "4.2-Kubernetes_(K8s)",
        "lang": "ZH",
        "title": "kubernetes-handbook",
        "type": "git_repo",
        "url": "https://github.com/rootsongjc/kubernetes-handbook",
        "est_size_mb": 150,
        "description": "Kubernetes Handbook 云原生架构与运维实战指南。",
    },

    # ================= 4.3-Spring-Cloud =================
    {
        "folder": "4.3-Spring-Cloud",
        "lang": "EN",
        "title": "alibabacloud-microservice-demo",
        "type": "git_repo",
        "url": "https://github.com/aliyun/alibabacloud-microservice-demo",
        "est_size_mb": 25,
        "description": "Spring Cloud Alibaba + Dubbo + Nacos cloud-native microservice demo.",
    },
    {
        "folder": "4.3-Spring-Cloud",
        "lang": "EN",
        "title": "Spring-Cloud-Alibaba-Practice",
        "type": "git_repo",
        "url": "https://github.com/scottxing/Spring-Cloud-Alibaba-Practice",
        "est_size_mb": 20,
        "description": "Spring Cloud Alibaba integrated microservices practice with Docker & K8s.",
    },
    {
        "folder": "4.3-Spring-Cloud",
        "lang": "ZH",
        "title": "mall-learning",
        "type": "git_repo",
        "url": "https://github.com/macrozheng/mall-learning",
        "est_size_mb": 90,
        "description": "mall 微服务架构演进与 Spring Cloud 实战文档。",
    },

    # ================= 5.1-Golang =================
    {
        "folder": "5.1-Golang",
        "lang": "EN",
        "title": "learn-go-with-tests",
        "type": "git_repo",
        "url": "https://github.com/quii/learn-go-with-tests",
        "est_size_mb": 30,
        "description": "Learn Go with Test-Driven Development: concurrency, HTTP, sync, reflection.",
    },
    {
        "folder": "5.1-Golang",
        "lang": "EN",
        "title": "olric",
        "type": "git_repo",
        "url": "https://github.com/olric-data/olric",
        "est_size_mb": 30,
        "description": "Distributed, in-memory key-value store & cache in Go for architecture study.",
    },
    {
        "folder": "5.1-Golang",
        "lang": "ZH",
        "title": "7days-golang",
        "type": "git_repo",
        "url": "https://github.com/geektutu/7days-golang",
        "est_size_mb": 25,
        "description": "7天用Go从零实现分布式缓存 GeeCache、RPC 框架 GeeRPC、Web 框架 Gee。",
    },

    # ================= 5.2-DevOps =================
    {
        "folder": "5.2-DevOps",
        "lang": "EN",
        "title": "devops-exercises",
        "type": "git_repo",
        "url": "https://github.com/bregman-arie/devops-exercises",
        "est_size_mb": 40,
        "description": "Comprehensive DevOps exercises & interview questions (Linux, Docker, K8s, AWS).",
    },
    {
        "folder": "5.2-DevOps",
        "lang": "EN",
        "title": "DevOps-Guide",
        "type": "git_repo",
        "url": "https://github.com/Tikam02/DevOps-Guide",
        "est_size_mb": 30,
        "description": "Development to Production DevOps configurations, CI/CD, Terraform, Prometheus notes.",
    },
    {
        "folder": "5.2-DevOps",
        "lang": "ZH",
        "title": "kubernetes-handbook-devops",
        "type": "git_repo",
        "url": "https://github.com/rootsongjc/kubernetes-handbook",
        "est_size_mb": 150,
        "description": "云原生 DevOps 工程化与集群运维实践指南。",
    },

    # ================= 5.3-CI-CD =================
    {
        "folder": "5.3-CI-CD",
        "lang": "EN",
        "title": "awesome-actions",
        "type": "git_repo",
        "url": "https://github.com/sdras/awesome-actions",
        "est_size_mb": 10,
        "description": "Curated list of GitHub Actions & CI/CD automation workflow templates.",
    },
    {
        "folder": "5.3-CI-CD",
        "lang": "EN",
        "title": "spring-boot-fullstack-cicd",
        "type": "git_repo",
        "url": "https://github.com/jcorderop/spring-boot-fullstack",
        "est_size_mb": 25,
        "description": "Full-stack CI/CD pipeline example with GitHub Actions, Docker, and cloud deploy.",
    },
    {
        "folder": "5.3-CI-CD",
        "lang": "EN",
        "title": "GitHub Actions Official Chinese Docs",
        "type": "external_link",
        "url": "https://docs.github.com/zh/actions",
        "est_size_mb": 0,
        "description": "GitHub Actions 官方简体中文文档与多语言 CI/CD 模板。",
    },

    # ================= 5.4-Scrum =================
    {
        "folder": "5.4-Scrum",
        "lang": "EN",
        "title": "2020-Scrum-Guide-US.pdf",
        "type": "direct_file",
        "url": "https://scrumguides.org/docs/scrumguide/v2020/2020-Scrum-Guide-US.pdf",
        "est_size_mb": 2,
        "description": "Official 2020 Scrum Guide PDF by Ken Schwaber & Jeff Sutherland (English).",
    },
    {
        "folder": "5.4-Scrum",
        "lang": "EN",
        "title": "Scrum.org Official Scrum Resources",
        "type": "external_link",
        "url": "https://www.scrum.org/resources/what-is-scrum",
        "est_size_mb": 0,
        "description": "Official Scrum.org agile ceremonies, Sprint planning, and artifact templates.",
    },
    {
        "folder": "5.4-Scrum",
        "lang": "ZH",
        "title": "2020-Scrum-Guide-Chinese-Simplified.pdf",
        "type": "direct_file",
        "url": "https://scrumguides.org/docs/scrumguide/v2020/2020-Scrum-Guide-Chinese-Simplified.pdf",
        "est_size_mb": 2,
        "description": "官方 2020 版 Scrum 指南简体中文 PDF。",
    },

    # ================= 6.1-CrewAI =================
    {
        "folder": "6.1-CrewAI",
        "lang": "EN",
        "title": "awesome-crewai",
        "type": "git_repo",
        "url": "https://github.com/crewAIInc/awesome-crewai",
        "est_size_mb": 10,
        "description": "Official curated list of CrewAI multi-agent projects, tools, and boilerplates.",
    },
    {
        "folder": "6.1-CrewAI",
        "lang": "EN",
        "title": "crewAI-examples",
        "type": "git_repo",
        "url": "https://github.com/crewAIInc/crewAI-examples",
        "est_size_mb": 40,
        "description": "Official CrewAI end-to-end multi-agent orchestration examples.",
    },
    {
        "folder": "6.1-CrewAI",
        "lang": "EN",
        "title": "crewai-llms.txt",
        "type": "direct_file",
        "url": "https://docs.crewai.com/llms.txt",
        "est_size_mb": 2,
        "description": "Official CrewAI documentation index in llms.txt format.",
    },
    {
        "folder": "6.1-CrewAI",
        "lang": "ZH",
        "title": "hello-agents-crewai",
        "type": "git_repo",
        "url": "https://github.com/datawhalechina/hello-agents",
        "est_size_mb": 90,
        "description": "Datawhale 多智能体协同开发与主流框架实践指南。",
    },

    # ================= 6.2-GenAI =================
    {
        "folder": "6.2-GenAI",
        "lang": "EN",
        "title": "awesome-llm-apps",
        "type": "git_repo",
        "url": "https://github.com/Shubhamsaboo/awesome-llm-apps",
        "est_size_mb": 60,
        "description": "100+ production-ready GenAI & LLM app templates (OpenAI, Gemini, Llama, MCP).",
    },
    {
        "folder": "6.2-GenAI",
        "lang": "EN",
        "title": "GenAI_Agents",
        "type": "git_repo",
        "url": "https://github.com/NirDiamant/GenAI_Agents",
        "est_size_mb": 50,
        "description": "Comprehensive tutorials & implementations for Generative AI Agents.",
    },
    {
        "folder": "6.2-GenAI",
        "lang": "ZH",
        "title": "happy-llm",
        "type": "git_repo",
        "url": "https://github.com/datawhalechina/happy-llm",
        "est_size_mb": 120,
        "description": "Datawhale 从零手写与微调大模型（LLM 原理与工程实战）。",
    },

    # ================= 6.3-Agent =================
    {
        "folder": "6.3-Agent",
        "lang": "EN",
        "title": "GenAI_Agents",
        "type": "git_repo",
        "url": "https://github.com/NirDiamant/GenAI_Agents",
        "est_size_mb": 50,
        "description": "Production-grade AI Agent architectures (LangGraph, AutoGen, PydanticAI).",
    },
    {
        "folder": "6.3-Agent",
        "lang": "EN",
        "title": "write_a_book_with_flows_otel",
        "type": "git_repo",
        "url": "https://github.com/GSSJacky/write_a_book_with_flows_otel",
        "est_size_mb": 15,
        "description": "CrewAI Flows multi-agent workflow instrumented with OpenTelemetry tracing.",
    },
    {
        "folder": "6.3-Agent",
        "lang": "ZH",
        "title": "hello-agents",
        "type": "git_repo",
        "url": "https://github.com/datawhalechina/hello-agents",
        "est_size_mb": 90,
        "description": "Datawhale《从零开始构建智能体》：ReAct、Reflection、MCP 与 DeepResearch 复现。",
    },

    # ================= 6.4-Grafana =================
    {
        "folder": "6.4-Grafana",
        "lang": "EN",
        "title": "openlit",
        "type": "git_repo",
        "url": "https://github.com/openlit/openlit",
        "est_size_mb": 40,
        "description": "OpenTelemetry-native auto-instrumentation for AI Agents -> Prometheus/Grafana.",
    },
    {
        "folder": "6.4-Grafana",
        "lang": "EN",
        "title": "dockprom",
        "type": "git_repo",
        "url": "https://github.com/stefanprodan/dockprom",
        "est_size_mb": 15,
        "description": "Prometheus + Grafana + Alertmanager + cAdvisor Docker observability stack.",
    },
    {
        "folder": "6.4-Grafana",
        "lang": "EN",
        "title": "grafana-llms.txt",
        "type": "direct_file",
        "url": "https://grafana.com/llms.txt",
        "est_size_mb": 2,
        "description": "Official Grafana observability documentation index in llms.txt format.",
    },
    {
        "folder": "6.4-Grafana",
        "lang": "ZH",
        "title": "prometheus-book",
        "type": "git_repo",
        "url": "https://github.com/yunlzheng/prometheus-book",
        "est_size_mb": 40,
        "description": "Prometheus + Grafana 监控告警与 PromQL 中文实战操作指南。",
    },
]


def check_item(item):
    url = item["url"]
    itype = item["type"]
    # 1. Ban check
    for banned in BANNED_KERNEL_REPOS:
        if banned.lower() in url.lower():
            return (item, False, f"BANNED kernel repo: {banned}")
    if item["est_size_mb"] > 800:
        return (item, False, f"Exceeds 800MB: {item['est_size_mb']}")

    if itype == "external_link":
        return (item, True, "external_link skipped probe")

    env = os.environ.copy()
    env["HTTP_PROXY"] = PROXY
    env["HTTPS_PROXY"] = PROXY

    if itype == "git_repo":
        try:
            res = subprocess.run(
                ["git", "ls-remote", "--heads", url],
                capture_output=True,
                text=True,
                timeout=20,
                env=env,
            )
            if res.returncode == 0:
                return (item, True, "git ls-remote OK")
            return (item, False, f"git ls-remote failed: {res.stderr.strip()[:120]}")
        except Exception as e:
            return (item, False, f"git error: {e}")

    if itype == "direct_file":
        try:
            proxy_handler = urllib.request.ProxyHandler({"http": PROXY, "https": PROXY})
            opener = urllib.request.build_opener(proxy_handler)
            req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "Mozilla/5.0"})
            with opener.open(req, timeout=15) as resp:
                return (item, 200 <= resp.status < 400, f"HTTP {resp.status}")
        except Exception:
            # Try GET with range or small read
            try:
                req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
                with opener.open(req, timeout=15) as resp:
                    return (item, 200 <= resp.status < 400, f"HTTP GET {resp.status}")
            except Exception as e2:
                return (item, False, f"HTTP error: {e2}")

    return (item, False, "unknown type")


def main():
    manifest_path = os.path.join(ROADMAP_DIR, "manifest.json")
    with open(manifest_path, "w", encoding="utf-8") as f:
        json.dump(MANIFEST, f, indent=2, ensure_ascii=False)

    total_mb = sum(x["est_size_mb"] for x in MANIFEST)
    print(f"Total items: {len(MANIFEST)}, Total est size: {total_mb} MB ({total_mb/1024:.2f} GB)")

    failures = []
    with ThreadPoolExecutor(max_workers=10) as ex:
        futures = [ex.submit(check_item, item) for item in MANIFEST]
        for fut in as_completed(futures):
            item, ok, msg = fut.result()
            status = "OK" if ok else "FAIL"
            print(f"[{status}] {item['folder']} ({item['lang']}) {item['title']} -> {msg}")
            if not ok:
                failures.append((item, msg))

    print(f"\nAudit complete. Failures: {len(failures)}")
    if failures:
        for item, msg in failures:
            print(f"  FAILED: {item['folder']} | {item['title']} | {item['url']} | {msg}")


if __name__ == "__main__":
    main()
