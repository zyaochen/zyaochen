<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&amp;color=0:1E3A8A,50:2563EB,100:06B6D4&amp;height=160&amp;section=header&amp;text=zyaochen&amp;fontSize=48&amp;fontColor=ffffff&amp;animation=fadeIn&amp;fontAlignY=36" width="100%" alt="zyaochen" />

<p>我是一名 SRE，主要做全球高可用机房架构、数据面可靠性和度量。<br />这里放业余时间做的几块事：8 套 LLM 与推理引擎书稿（配能在 CPU 上跑的代码）、12 本覆盖全栈的 SRE 电子书、5 卷手绘插画版 SRE 编外体系（分布式算法演进录、世界级生产事故解剖录、架构评审与故障推演、形式化验证与故障仿真、生产故障现场取证与排障实录，连同正传共配齐 17 个手绘交互游乐场）、2 本语言运行时读本（Go 源码长卷、Rust 源码长卷）、nginx 1.31.10 源码教程，以及几个给 Claude Code / Codex 用的日常工具（Weft、weaverbird、llm-relay、Jarvis 和一组 skill）。</p>

<p>
  <a href="https://zyaochen.github.io/"><img src="https://img.shields.io/badge/%E9%A1%B9%E7%9B%AE%E4%B8%BB%E9%A1%B5-zyaochen.github.io-2563EB?style=flat-square&amp;labelColor=1F2937" alt="项目主页" /></a>
  <a href="https://zyaochen.github.io/#read"><img src="https://img.shields.io/badge/%E5%9C%A8%E7%BA%BF%E9%98%85%E8%AF%BB-28_%E5%A5%97%E4%B9%A6%E7%A8%BF-0891B2?style=flat-square&amp;labelColor=1F2937" alt="在线阅读" /></a>
  <a href="https://zyaochen.github.io/labs.html"><img src="https://img.shields.io/badge/SRE_%E5%AE%9E%E9%AA%8C%E5%9C%BA-17_%E4%B8%AA%E6%B8%B8%E4%B9%90%E5%9C%BA-10B981?style=flat-square&amp;labelColor=1F2937" alt="SRE 实验场" /></a>
  <a href="https://zyaochen.github.io/weft/"><img src="https://img.shields.io/badge/Weft-%E5%9C%A8%E7%BA%BF%E6%BC%94%E7%A4%BA-2563EB?style=flat-square&amp;labelColor=1F2937" alt="Weft 在线演示" /></a>
  <a href="https://colab.research.google.com/github/zyaochen/zero-to-vllm/blob/main/colab/02-ledger.ipynb"><img src="https://img.shields.io/badge/Colab-vLLM_%E7%AC%AC_2_%E7%AB%A0-F9AB00?style=flat-square&amp;logo=googlecolab&amp;logoColor=white&amp;labelColor=1F2937" alt="在 Colab 打开 zero-to-vllm 第 2 章" /></a>
</p>

</div>

## 书稿

每套都有在线阅读版（侧边目录、全文搜索、深浅色），Markdown 原稿在仓库的 `book/` 下。

### LLM 系列

从原理长文讲到能跑的代码。LLM 长文不配代码，讲清一个方向的原理、取舍和数字出处；从零掌握大模型是从数学到交付的基础课；另外六套覆盖推理引擎、GPU 优化、后训练与 RL 系统以及 Agent 运行时，每章一个代码目录。

| 系列 | 讲什么 | 篇幅 | 配套 |
|---|---|---|---|
| [LLM 长文](https://zyaochen.github.io/llm-atlas/) | 地基、系统、工程、场景四层长文，讲清原理、取舍和数字出处 | 71 篇 + 总览 | 不配代码，[737 张配图](https://github.com/zyaochen/llm-atlas) |
| [从零掌握大模型](https://zyaochen.github.io/zero-to-llm/) | 从矩阵乘法讲到推理服务、RAG、Agent 和工程交付，每个技术决策都落到效果、显存、时延、成本四笔账上 | 30 篇 + 总览 | [81 段代码](https://github.com/zyaochen/zero-to-llm)，每章一个 Colab，`tools/verify.py` 和正文输出逐字核对 |
| [从 0 开始 vLLM](https://zyaochen.github.io/zero-to-vllm/) | 显存账本、调度与抢占、Paged KV、前缀缓存、PD 分离、LoRA、部署实战 | 29 章 | [29 个代码目录](https://github.com/zyaochen/zero-to-vllm)，每章一个 Colab |
| [从 0 开始 SGLang](https://zyaochen.github.io/zero-to-sglang/) | 内存池与页表、RadixAttention、overlap 调度、HiCache、PD 分离 | 28 章 | [28 个代码目录](https://github.com/zyaochen/zero-to-sglang)，每章一个 Colab |
| [从 0 开始 llama.cpp](https://zyaochen.github.io/zero-to-llama/) | GGUF / GGML 结构、内存与带宽预测器、量化对照、CPU 调优、投机解码 | 24 章 | [24 个代码目录](https://github.com/zyaochen/zero-to-llama)，每章一个 Colab |
| [从 0 开始 GPU 优化](https://zyaochen.github.io/zero-to-gpu/) | 性能账本、访存与 GEMM、Tensor Core、互联、NCCL、K8s 调度、可靠性、功耗墙与 SSD KV | 34 章 | [34 个代码目录](https://github.com/zyaochen/zero-to-gpu)，每章一个 Colab |
| [从 0 开始后训练与 RL 系统](https://zyaochen.github.io/zero-to-rl/) | SFT 打包、LoRA/QLoRA、DPO、PPO、GRPO/DAPO、verl/OpenRLHF 异构分离、权重同步、长尾气泡与 Agentic RL | 18 章 | [18 个代码目录](https://github.com/zyaochen/zero-to-rl)，每章一个 Colab，110 张配图 |
| [从 0 开始 Agent 运行时](https://zyaochen.github.io/zero-to-agent/) | 上下文四区预算、前缀缓存经济、历史压缩、MCP 按需加载、幂等恢复、记忆分层、沙箱审批门与 Eval 治理 | 16 章 | [16 个代码目录](https://github.com/zyaochen/zero-to-agent)，每章一个 Colab，98 张配图 |

### SRE 系列

| 系列 | 讲什么 | 篇幅 | 配套 |
|---|---|---|---|
| [SRE-RunBook](https://zyaochen.github.io/sre-runbook/) | 先定目标，再按对的口径量现状，用闭环收回差距；从运维、SRE、云原生讲到 AI 时代、多 Agent 故障仲裁、大促峰值保障与大规模组织演进 | 30 篇 + 2 篇索引卷 + 总览 | 不配代码，[339 张配图](https://github.com/zyaochen/sre-runbook)，每篇以一份清单结尾；算例可用 `tools/arith.py` 与 `calc/NN.py` 复算 |
| [SRE-Network](https://zyaochen.github.io/sre-network/) | 围绕连通、容量、收敛、护栏四维，从单机协议栈、单机房 Clos、跨洋骨干与多活、云原生 eBPF 与 DNS/xDS 风暴讲到万卡 AI 集群无损网络 | 22 篇 + 2 篇索引卷 + 总览 | 不配代码，[216 张配图](https://github.com/zyaochen/sre-network)，每篇附排障清单；算例可用 `tools/arith.py` 与 `calc/NN.py` 复算 |
| [SRE-System](https://zyaochen.github.io/sre-system/) | 围绕调度、容量、吞吐、隔离四维，从单机 Linux 内核、NUMA/KVM 虚拟化、机群内核原地升级、容器运行时、K8s 混部调度与存储讲到万卡 AI 异构节点 | 21 篇 + 2 篇索引卷 + 总览 | 不配代码，[208 张配图](https://github.com/zyaochen/sre-system)，每篇附排障清单；算例可用 `tools/arith.py` 与 `calc/NN.py` 复算 |
| [SRE-Data](https://zyaochen.github.io/sre-data/) | 围绕持久与事务、复制与共识、吞吐与放大、分片与恢复四维，从存储引擎、共识协调、数据库多活、缓存与流存储讲到并行文件系统元数据、AI 数据底座与数据密集型系统设计 | 24 篇 + 2 篇索引卷 + 总览 | 不配代码，[234 张配图](https://github.com/zyaochen/sre-data)，每篇附排障清单；算例可用 `tools/arith.py` 与 `calc/NN.py` 复算 |
| [SRE-Security](https://zyaochen.github.io/sre-security/) | 围绕信任根与身份、最小权限与隔离、供应链与变更可信、检测响应与防自锁四维，从密码证书、零信任身份、内核隔离、云原生供应链与破坏性攻击洁净室恢复讲到 AI 安全、多 Agent 零信任证据链与抗欺骗 | 22 篇 + 2 篇索引卷 + 总览 | 不配代码，[217 张配图](https://github.com/zyaochen/sre-security)，每篇附排障清单；算例可用 `tools/arith.py` 与 `calc/NN.py` 复算 |
| [SRE-Observability](https://zyaochen.github.io/sre-observability/) | 围绕信号保真与口径、采集背压与隔离、高基数与存储引擎、信噪比与单位成本四维，从信号采集、高基数时序、列存日志与采样追踪、持续剖析讲到 AI 遥测与成本治理 | 21 篇 + 2 篇索引卷 + 总览 | 不配代码，[208 张配图](https://github.com/zyaochen/sre-observability)，每篇附排障清单；算例可用 `tools/arith.py` 与 `calc/NN.py` 复算 |
| [SRE-Control](https://zyaochen.github.io/sre-control/) | 把限流、弃载、重试、熔断、扩缩、发布、切流与概率型 Agent Simplex 安全壳统一放进「传感、控制器、执行器」反馈回路，围绕信号与时延、增益与稳定、执行与爆炸半径、保护与回退四维讲清控制环设计 | 21 篇 + 2 篇索引卷 + 总览 | 不配代码，[206 张配图](https://github.com/zyaochen/sre-control)，每篇附 Runbook 清单；算例可用 `tools/arith.py` 与 `calc/NN.py` 复算 |
| [SRE-Facility](https://zyaochen.github.io/sre-facility/) | 围绕电力连续性、热余量、物理故障域、硬件可靠性四维，从供电链、制冷、灾害与故障域、硬件机群讲到 AI 设施，讲软件层默认独立的物理故障域在哪里被打破 | 21 篇 + 2 篇索引卷 + 总览 | 不配代码，[208 张配图](https://github.com/zyaochen/sre-facility)，每篇附 Runbook 清单；算例可用 `tools/arith.py` 与 `calc/NN.py` 复算 |
| [SRE-AI Infra](https://zyaochen.github.io/sre-ai-infra/) | 围绕算力与拓扑、时延与显存、正确性与韧性、效能与经济性四维，从 GPU 池化调度、万卡训练容错、MoE EP 路由、RL 训推一体、在线推理显存与投机解码、模型网关讲到 Agent 防失控、统一观测与默认配置陷阱 | 27 篇 + 2 篇索引卷 + 总览 | 不配代码，[261 张配图](https://github.com/zyaochen/sre-ai-infra)，每篇附 Runbook 清单；算例可用 `tools/arith.py` 与 `calc/NN.py` 复算 |
| [SRE-Runtime](https://zyaochen.github.io/sre-runtime/) | 围绕线上服务进程本身，从 JVM/Go/Python/Node 内存与 GC、并发过载与舱壁、HTTP/gRPC 客户端陷阱、消息与工作流幂等讲到优雅启停、低开销取证与服务自愈 | 21 篇 + 2 篇索引卷 + 总览 | 不配代码，[208 张配图](https://github.com/zyaochen/sre-runtime)，每篇附 Runbook 清单；算例可用 `tools/arith.py` 与 `calc/NN.py` 复算 |
| [SRE-Platform](https://zyaochen.github.io/sre-platform/) | 围绕状态与漂移、交付与自依赖、容量与经济性、验证与冷启动四维，从 IaC 状态切分与漂移、CI/CD 自依赖与 Break-Glass、多集群多租户、容量压测与 FinOps 讲到混沌工程、区域级冷启动与计划内大规模迁移退服 | 21 篇 + 2 篇索引卷 + 总览 | 不配代码，[209 张配图](https://github.com/zyaochen/sre-platform)，每篇附 Runbook 清单；算例可用 `tools/arith.py` 与 `calc/NN.py` 复算 |
| [SRE-Edge](https://zyaochen.github.io/sre-edge/) | 围绕路由与收敛、命中与护源、端网与体验、经济与韧性四维，从 Anycast/DNS/多 CDN 调度、多级缓存护源、V8/Wasm 边缘计算、移动端弱网与离线韧性讲到 RUM/NEL 观测、95 计费 FinOps 与整网逃逸演练 | 20 篇 + 2 篇索引卷 + 总览 | 不配代码，[200 张配图](https://github.com/zyaochen/sre-edge)，每篇附 Runbook 清单；算例可用 `tools/arith.py` 与 `calc/NN.py` 复算 |

### SRE 编外体系

十二卷 SRE 正传之外的五本独立手绘插画专著，从协议机理、跨层事故、架构推演、形式化仿真与一线终端取证五个维度与正传双向互链。

| 系列 | 讲什么 | 篇幅 | 配套 |
|---|---|---|---|
| [分布式算法演进录](https://zyaochen.github.io/distributed-algorithms/) | 按「旧方案撞墙 → 新算法破局 → 企业源码级魔改 → 选型与仿真」讲清 1978–2026 主流分布式算法的历史起源与工业分叉（含 Raft 八大工业实现专章与 5 篇 2024–2026 前沿番外） | 18 篇 + 5 篇前沿番外 + 1 篇全景速查 + 总览 | [168 张手绘 SVG 配图](https://github.com/zyaochen/distributed-algorithms)，配套 23 个纯标准库 Python 仿真 `tools/sim.py`、Mini-DST 混沌猎雷 `labs/mini-dst/` 与 TLA+/TLC 验钞 `labs/tla/`，另有 [24 模块交互游乐场](https://zyaochen.github.io/distributed-algorithms/playground/) |
| [世界级生产事故解剖录](https://zyaochen.github.io/outage-anatomy/) | 逐分钟跨层解剖 2012–2025 年间 22 起影响全球的公开生产事故，还原潜伏脆弱点、全栈时间线、级联放大与反事实推演，提炼 12 类系统性放大器与 12 本正传双向反查表 | 22 篇 + 1 篇索引卷 + 总览 | [138 张配图](https://github.com/zyaochen/outage-anatomy)（确定性手绘 SVG），22 份 `calc/NN.py` 与 `tools/arith.py`，另有 [22 起全量反事实交互游乐场](https://zyaochen.github.io/outage-anatomy/playground/) |
| [SRE 架构评审与故障推演](https://zyaochen.github.io/sre-review-drills/) | 50 道覆盖全部 12 层基础设施的生产级开放推演题，每题含三轮递进追问、信封背面算术、Pass / Strong / Staff 三档标尺与致命反模式 | 10 篇 + 1 篇索引卷 + 总览 | [66 张配图](https://github.com/zyaochen/sre-review-drills)（手绘白板 SVG），10 份 `calc/NN.py` 覆盖 50 题算术、`tools/arith.py`，另有 [50 题全量抽题交互游乐场](https://zyaochen.github.io/sre-review-drills/playground/) |
| [可靠性形式化验证与故障仿真](https://zyaochen.github.io/reliability-verification/) | 用 10 套双配置 TLA+ 规约（Buggy 反例 Trace vs Fixed 穷举 0 违背）证明并发切换与拜占庭多 Agent 仲裁不变量，用 11 个纯标准库 DES 仿真与手绘 `series_plot` 相变曲线复现亚稳态、AI 集群与防欺骗拐点 | 17 篇 + 1 篇索引卷 + 总览 | [108 张配图](https://github.com/zyaochen/reliability-verification)（含 `series_plot` 曲线），`labs/tla/run_tlc.py --verify`（20 配置 CI 真跑）与 `tools/sim.py`，另有 [12 模块交互游乐场](https://zyaochen.github.io/reliability-verification/playground/) |
| [生产故障现场取证与排障实录](https://zyaochen.github.io/sre-debugging-labs/) | 围绕 Linux 内核、网络边界、语言运行时、存储数据面、云原生控制面与 AI/GPU 六大故障域，还原 18 起带残缺告警与干扰假线索的现场破案实录与跨层命令速查矩阵 | 18 篇 + 1 篇索引卷 + 总览 | [114 张配图](https://github.com/zyaochen/sre-debugging-labs)（`sketch-figure v0.2.0` + `series_plot` 异常波形），`tools/forensics.py --verify-all`（18 案可复现），另有 [8 模块交互游乐场](https://zyaochen.github.io/sre-debugging-labs/playground/) |

### 语言运行时

SRE-Runtime 系列覆盖「进程怎么跑」之后，这个系列往语言内部再走一层：把语言机制对齐到该语言当前稳定版的一手源码和 release note，讲清每个机制在源码里怎么落地、历史上为什么变成今天这样。

| 系列 | 讲什么 | 篇幅 | 配套 |
|---|---|---|---|
| [Go 源码长卷](https://zyaochen.github.io/go-source-scroll/) | 从 .go 文件一路讲到工具链：编译前端 SSA、调用约定、逃逸、slice/Map/interface、GMP 调度与抢占、channel、Mutex、timer、分配器、写屏障、Green Tea GC、栈、runtime metrics/pprof/trace、go modules、race/fuzz/synctest；每篇以「机制 → 源码 → 演进」三步对齐 Go 1.26 一手源码 | 22 篇 + 总览 | 不配代码，[198 张手绘 SVG](https://github.com/zyaochen/go-source-scroll)（sketch-figure 引擎按 spec 确定性生成），78 起工程界公开事故、22 份 `calc/NN.py` 可复算算例 |
| [Rust 源码长卷](https://zyaochen.github.io/rust-source-scroll/) | 从 .rs 源文件一路讲到 MIR、借用检查与编译后机器码：所有权与 NLL、生命周期与 variance、Drop、Edition 2015–2024、Vec/String/HashMap/hashbrown、trait 一致性与单态化、闭包与迭代器、async/await/Pin/Executor、Send/Sync/Mutex/channel、原子内存序、Cell/TLS/GlobalAlloc、Box/Rc/Arc/Cow、裸指针布局、MIR/Polonius、Cargo/MVS 与宏；每篇以「机制 → 源码 → 演进」三步对齐 Rust 1.91.1 一手源码 | 22 篇 + 总览 | 不配代码，[199 张手绘 SVG](https://github.com/zyaochen/rust-source-scroll)（sketch-figure 引擎按 spec 确定性生成），68 起公开事故、22 份 `calc/NN.py` 可复算算例 |

### nginx

| 系列 | 讲什么 | 篇幅 | 配套 |
|---|---|---|---|
| [nginx 运维、开发与云原生](https://zyaochen.github.io/nginx-devops/) | 按 nginx 1.31.10 源码讲配置怎么生效，写一个自己的模块，再把 nginx 放进 Kubernetes | 31 章 | [32 个实验目录](https://github.com/zyaochen/nginx-devops)，和正文输出逐行比对 |

## Agent 工具

我每天用 Claude Code 和 Codex 干活时写的工具，只在自己的电脑上长期用过。

- **[Weft](https://github.com/zyaochen/weft)**：无限画布上的对话，节点之间的连线就是下一轮的上下文。剪断一根线，下一次回答就读不到那段历史；Claude Code / Codex 会话也能打开成画布来修剪和分支。fork 自 [ThoughtDAG](https://github.com/chenxiachan/thoughtdag)（MIT）。
- **[weaverbird](https://github.com/zyaochen/weaverbird)**：在飞书里 @ 机器人，让自己电脑上的 Claude Code、Codex 或其他 ACP agent 干活，过程以卡片实时回到飞书；往 main 推代码、删工作目录外的文件这类操作弹审批卡。`npm i -g @zyaochen/weaverbird`。
- **[llm-relay](https://github.com/zyaochen/llm-relay)**：一个本地地址接所有 LLM 网关，按请求里的模型选网关、换凭据；一个网关额度用完或出错时，同一请求换到下一个提供同一模型的网关。不做协议转换。
- **[Jarvis](https://github.com/zyaochen/jarvis)**：任务总管。它写验收契约、派 Claude Code / Codex 干活、跑验收命令，危险操作分级放行；夜里把当天的会话整理成长期记忆。
- **[skills](https://github.com/zyaochen/skills)**：我在用的 9 个 agent skill，包括飞书画板配图 lark-figure、带机械裁判的自主工程循环 evidence-loop、逐轮追问方案的 grilling。

## 老项目

- **[ngx_stream_upstream_check_module](https://github.com/zyaochen/ngx_stream_upstream_check_module)**：给 nginx 四层代理加主动健康检查，支持 TCP、UDP、HTTP 探测，补丁覆盖 nginx 1.24–1.31。
- **[onssh](https://github.com/zyaochen/onssh)**：在浏览器里登录 SSH 终端，Python 3 + xterm.js，带主机密钥校验和目标白名单。

这两个是 2017 年前后写的，2026 年 11 月按当前版本重新整理过。

## 日常工作

- **全球高可用机房架构**：架构优化、风险识别、演练攻防、混沌工程。
- **数据面高可用**：评估数据库、缓存和 KV 存储的冗余度与故障域分布，建设自动化运维。
- **可靠性度量**：以容灾标准为基线，度量现网的达成情况，找出差距，推动改进。
- **让 agent 接手重复的分析**：取数、对账、写复盘初稿做成 agent 能调用的工具，人只做判断。Weft 就是在这件事里做出来的。

更早几年做 DevOps：Docker、Kubernetes、Go、nginx。

## 30 秒试一下

不需要 GPU，算一张 H100 上跑 Qwen3-8B 时 vLLM 能分到多少 KV 缓存：

```bash
git clone https://github.com/zyaochen/zero-to-vllm.git
cd zero-to-vllm/02-ledger
python3 sim_ledger.py --model qwen3-8b --gpu h100-sxm
```

期望输出的开头：

```text
Qwen3-8B on 1 x H100 SXM  weight=bf16 kv=bf16 util=0.92
  requested          72.86 GiB  (总显存 x util)
  - 权重             15.26 GiB
  ...
  = KV 可用          55.43 GiB  ← 对照日志 Available KV cache memory
```

不想在本地装环境，点上面的 Colab 徽章，在浏览器里跑同一章的单元测试和 CPU 命令。想直接用 Weft：

```bash
npm install -g weft-canvas
weft serve       # 在 http://localhost:3001 提供画布并打开浏览器
```

## 限制

- **zero-to-\* 是学习用的配套代码，不是库**。模拟器复现的是引擎主干里的关键账本，结果要和真实日志对账才算数。各仓库 README 写了版本基线（具体到 commit），换了版本，数字可能对不上。
- **zero-to-llm 后半部分的业务场景输入为建模设定**。日均调用量、SLA 门槛与单价等前提为教学场景设定，核心对比由配套确定性仿真与算法脚本实算产出，其余局部示意案例均已在正文标明。
- **SRE 系列十二本书（RunBook / Network / System / Data / Security / Observability / Control / Facility / AI Infra / Runtime / Platform / Edge）只用公开资料**，没有工作中的案例；收录的公开事故是为说明机制挑的，不代表事故的总体分布；算例由标准库脚本复算，不替代硬件压测。
- **五卷 SRE 编外体系不替代十二卷正传的值班排障清单**。《分布式算法演进录》专注算法历史、机理反例与企业实现差异；《世界级生产事故解剖录》只采用公开一手复盘与监管报告；《SRE 架构评审与故障推演》的 50 题为开放评审场景；《可靠性形式化验证与故障仿真》的 TLA+ 模型与 `tools/sim.py` 离散仿真用于验证并发不变量与动力学拐点，不替代生产压测；《生产故障现场取证与排障实录》的 18 案为脱敏合成示意现场，底层系统原理以十二卷正传为准。
- **Colab notebook 只放 CPU 能跑的命令**。要 GPU、模型文件或运行中服务的命令没有放进去。
- **nginx-devops 的运维篇和开发篇实验只在 macOS arm64 上跑过**，云原生篇的实验要一台装了 Docker 和 kind 的 Linux 机器。
- **weaverbird、llm-relay、Jarvis 和 skills 是个人工具**，版本之间不保证配置和命令兼容。weaverbird 不设使用名单时，能给机器人发消息的人都能在你电脑上执行命令；Jarvis 的门禁是正则约定，不是沙箱，只在 macOS 上用过。
- **Weft 的画布数据存在浏览器 IndexedDB 里**，没有同步也没有账号，用「导出备份（.json）」备份；桌面安装包未签名。详见它的 [README](https://github.com/zyaochen/weft#limitations)。
- 2016–2017 年的旧博客已下线，源文件留在 [archive/hexo-blog-2017](https://github.com/zyaochen/zyaochen.github.io/tree/archive/hexo-blog-2017) 分支。

对哪个仓库有问题，直接在那个仓库开 issue。
