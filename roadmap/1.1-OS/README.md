# 1.1 Operating Systems & Concurrency（操作系统原理与并发实战）

本目录聚焦第一阶段计算机核心基础，重点覆盖进程/线程调度、虚拟内存、文件系统持久化以及并发同步原语（锁、条件变量、信号量）的底层原理与实战编程。

---

## 第一部分：英文完整学习线（English Track）

### 1. `EN/` 已落盘资源清单
| 文件 / 仓库名 | 类型 | 核心价值 |
| :--- | :--- | :--- |
| `EN/xv6-book-riscv-rev2.pdf` | PDF 教材 | MIT 6.828/6.1810 官方 xv6 RISC-V 教学操作系统教材，系统讲解内核启动、页表、中断、锁与文件系统 |
| `EN/xv6-riscv-book` | Git 仓库 | MIT PDOS 官方 xv6 RISC-V 教材源码仓库，可配合章节结构对照源码研读 |
| `EN/ostep-projects` | Git 仓库 | OSTEP（Operating Systems: Three Easy Pieces）官方实验项目集，涵盖用户态 C/Linux 编程、Shell、并发与 xv6 内核实验 |

### 2. 英文线学习与实操顺序
- **预计总耗时**：35 ~ 45 小时
- **环境依赖**：GCC / Clang、Make、WSL2 (Ubuntu) 或 Linux 虚拟机、`qemu-system-riscv64`（用于编译运行 xv6 实验）
- **推荐学习路径**：
  1. **理论打底（15h）**：结合在线 OSTEP 免费章节与 `EN/xv6-book-riscv-rev2.pdf` 第 1~4 章，理解虚拟化（进程、地址空间、页表）与系统调用流程。
  2. **用户态与并发实战（15h）**：进入 `EN/ostep-projects`，依次完成 `initial-utilities`、`processes-shell`、`concurrency-pzip` 与 `concurrency-mapreduce`。
     ```bash
     cd EN/ostep-projects/initial-utilities/wcat
     gcc -Wall -Werror -O2 wcat.c -o wcat
     ./wcat wcat.c
     ```
  3. **内核机制对照（10h）**：通读 `EN/xv6-book-riscv-rev2.pdf` 第 5~8 章（中断、锁、调度、文件系统），对照 `EN/ostep-projects` 中的 xv6 调度器与虚拟内存实验进行改造。

### 3. 英文线阶段通关自检标准
- [ ] 能够不依赖现成库手写一个支持重定向与管道的简易 Unix Shell（`processes-shell`）。
- [ ] 理解并能用 `pthread_mutex_t`、`pthread_cond_t` 实现多线程并发任务（如并发文件压缩 `pzip`），无数据竞争与死锁。
- [ ] 能清晰阐述 RISC-V / x86 页表转换过程、Trap 陷入内核机制及自旋锁（Spinlock）与睡眠锁（Sleeplock）的本质区别。

---

## 第二部分：中文独立学习线（Chinese Track）

### 1. `ZH/` 已落盘资源清单
| 文件 / 仓库名 | 类型 | 核心价值 |
| :--- | :--- | :--- |
| `ZH/CS-Notes` | Git 仓库 | CyC2018 经典计算机基础笔记，包含《操作系统》与《Linux》专题，适合快速建立知识体系与面试梳理 |
| `ZH/CS-Books` | Git 仓库 | 计算机经典电子书与操作系统参考书目索引（含外部网盘与社区资源指引） |

### 2. 中文线学习与实操顺序
- **预计总耗时**：12 ~ 18 小时
- **推荐学习路径**：
  1. **体系速览（6h）**：优先阅读 `ZH/CS-Notes/notes/计算机操作系统.md` 与 `ZH/CS-Notes/notes/Linux.md`，掌握进程/线程区别、死锁四大条件、页面置换算法及 I/O 多路复用（`select`/`poll`/`epoll`）。
  2. **书单拓展（6~12h）**：查阅 `ZH/CS-Books/README.md`，定位《深入理解计算机系统（CSAPP）》《现代操作系统》等经典教材的对应章节进行精读。

### 3. 中文线阶段通关自检标准
- [ ] 能对比说明进程与线程的调度开销、内存隔离方式及常见 IPC 通信机制。
- [ ] 能准确解释 `epoll` 的水平触发（LT）与边缘触发（ET）及其在高并发网络服务中的应用。
- [ ] 能写出银行家算法或生产者-消费者模型的完整同步逻辑。

---

## 第三部分：进阶源码推荐与外部扩展链接（Kernel Source & External Links）

### 核心框架内核源码推荐（建议按模块切入）
- **Linux Kernel 官方主仓**：<https://github.com/torvalds/linux>
  - **切入点**：`kernel/sched/`（CFS 调度器实现）、`mm/`（物理与虚拟内存管理）、`fs/ext4/`（文件系统）。
- **MIT xv6-public / xv6-riscv 内核源码**：<https://github.com/mit-pdos/xv6-public> / <https://github.com/mit-pdos/xv6-riscv>
  - **切入点**：`kernel/proc.c`（进程调度）、`kernel/vm.c`（页表映射）、`kernel/trap.c`（中断与系统调用分发）。

### 外部扩展资源与网盘索引
- **OSTEP 官方免费在线章节与 PDF**：<https://pages.cs.wisc.edu/~remzi/OSTEP/>
- **中文经典计算机电子书网盘合集索引**：详见本地 `ZH/CS-Books/README.md` 与 `2.1-Java/ZH/cs-books-pan/README.md` 内收录的百度网盘/社区分享链接及提取码（转存前请核对仓库最新说明）。
