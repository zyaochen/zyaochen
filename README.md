<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&amp;color=0:1E3A8A,50:2563EB,100:06B6D4&amp;height=150&amp;section=header&amp;text=zyaochen&amp;fontSize=46&amp;fontColor=ffffff&amp;animation=fadeIn&amp;fontAlignY=36" width="100%" alt="zyaochen" />

<p>做全球高可用机房架构、数据面可靠性与度量的 SRE。<br />业余整理 34 套工程电子书（861 章）、17 个纯浏览器交互实验场，以及日常配合 Claude Code / Codex 使用的 5 个开源工具。</p>

<p>
  <a href="https://zyaochen.github.io/"><img src="https://img.shields.io/badge/%E9%A1%B9%E7%9B%AE%E4%B8%BB%E9%A1%B5-zyaochen.github.io-2563EB?style=flat-square&amp;labelColor=1F2937" alt="项目主页" /></a>
  <a href="https://zyaochen.github.io/sre.html"><img src="https://img.shields.io/badge/SRE_%E4%BD%93%E7%B3%BB-17_%E6%9C%AC%E4%B9%A6-0891B2?style=flat-square&amp;labelColor=1F2937" alt="SRE 体系" /></a>
  <a href="https://zyaochen.github.io/labs.html"><img src="https://img.shields.io/badge/SRE_%E5%AE%9E%E9%AA%8C%E5%9C%BA-17_%E4%B8%AA%E6%B8%B8%E4%B9%90%E5%9C%BA-10B981?style=flat-square&amp;labelColor=1F2937" alt="SRE 实验场" /></a>
  <a href="https://zyaochen.github.io/llm.html"><img src="https://img.shields.io/badge/LLM_%E7%B3%BB%E5%88%97-8_%E5%A5%97%E4%B9%A6%E7%A8%BF-6366F1?style=flat-square&amp;labelColor=1F2937" alt="LLM 系列" /></a>
  <a href="https://zyaochen.github.io/lang.html"><img src="https://img.shields.io/badge/%E8%AF%AD%E8%A8%80%E6%BA%90%E7%A0%81-8_%E5%8D%B7%E6%BA%90%E7%A0%81%E9%95%BF%E5%8D%B7-F59E0B?style=flat-square&amp;labelColor=1F2937" alt="语言源码" /></a>
  <a href="https://zyaochen.github.io/weft/"><img src="https://img.shields.io/badge/Weft-%E5%9C%A8%E7%BA%BF%E6%BC%94%E7%A4%BA-2563EB?style=flat-square&amp;labelColor=1F2937" alt="Weft 在线演示" /></a>
</p>

</div>

## 项目总览

| 板块 | 规模 | 核心内容 | 入口 |
|---|---|---|---|
| **SRE 全栈体系** | 12 正传 + 5 编外（394 篇） | RunBook 到 Edge 全栈、分布式算法演进、22 起跨层事故解剖、50 道架构推演、10 套 TLA+/DES 验证、18 案现场取证与 10 套可运行沙箱 | [专题页](https://zyaochen.github.io/sre.html) · [17 个交互游乐场](https://zyaochen.github.io/labs.html) |
| **LLM 与推理引擎** | 8 套 · 259 章 · 185 Colab | 原理长文、大模型四笔账、vLLM / SGLang / llama.cpp、GPU 优化、后训练与 RL 系统、Agent 运行时（CPU 可跑，配跨 8 书实时检索） | [专题页](https://zyaochen.github.io/llm.html) · [跨 8 书搜索](https://zyaochen.github.io/llm.html#llm-search) |
| **语言源码与 nginx** | 9 套 · 208 篇 + 2 老项目 | Go 1.26.1 / Rust 1.91.1 / CPython 3.15.3 / Erlang/OTP 29.2 / OpenJDK 27 / LuaJIT 2.1 / V8 14.6 & Node.js v26 / LLVM 23 & GCC 16（C++）一手源码手绘长卷与单命令探针、nginx 1.31.10 源码与云原生实验、[stream 健康检查](https://github.com/zyaochen/ngx_stream_upstream_check_module)、[onssh](https://github.com/zyaochen/onssh) | [专题页](https://zyaochen.github.io/lang.html) · [跨 9 书搜索](https://zyaochen.github.io/lang.html#lang-search) · [运行时对比实验台](https://zyaochen.github.io/lang-lab.html) |
| **Agent 工具** | 5 个个人工具 | [Weft](https://github.com/zyaochen/weft)（上下文画布）· [weaverbird](https://github.com/zyaochen/weaverbird)（飞书驱动本机 Agent）· [llm-relay](https://github.com/zyaochen/llm-relay)（多网关中继）· [Jarvis](https://github.com/zyaochen/jarvis)（任务总管）· [skills](https://github.com/zyaochen/skills)（9 个 skill） | [工具总览](https://zyaochen.github.io/#agent) |

<details>
<summary>展开全部 34 套电子书直达索引（每套均有在线阅读版）</summary>

- **SRE 正传（12 本）**：[SRE-RunBook](https://zyaochen.github.io/sre-runbook/) · [SRE-Network](https://zyaochen.github.io/sre-network/) · [SRE-System](https://zyaochen.github.io/sre-system/) · [SRE-Data](https://zyaochen.github.io/sre-data/) · [SRE-Security](https://zyaochen.github.io/sre-security/) · [SRE-Observability](https://zyaochen.github.io/sre-observability/) · [SRE-Control](https://zyaochen.github.io/sre-control/) · [SRE-Facility](https://zyaochen.github.io/sre-facility/) · [SRE-AI Infra](https://zyaochen.github.io/sre-ai-infra/) · [SRE-Runtime](https://zyaochen.github.io/sre-runtime/) · [SRE-Platform](https://zyaochen.github.io/sre-platform/) · [SRE-Edge](https://zyaochen.github.io/sre-edge/)
- **SRE 编外（5 卷）**：[分布式算法演进录](https://zyaochen.github.io/distributed-algorithms/) · [世界级生产事故解剖录](https://zyaochen.github.io/outage-anatomy/) · [SRE 架构评审与故障推演](https://zyaochen.github.io/sre-review-drills/) · [可靠性形式化验证与故障仿真](https://zyaochen.github.io/reliability-verification/) · [生产故障现场取证与排障实录](https://zyaochen.github.io/sre-debugging-labs/)
- **LLM 系列（8 套）**：[LLM 长文](https://zyaochen.github.io/llm-atlas/) · [从零掌握大模型](https://zyaochen.github.io/zero-to-llm/) · [从 0 开始 vLLM](https://zyaochen.github.io/zero-to-vllm/) · [从 0 开始 SGLang](https://zyaochen.github.io/zero-to-sglang/) · [从 0 开始 llama.cpp](https://zyaochen.github.io/zero-to-llama/) · [从 0 开始 GPU 优化](https://zyaochen.github.io/zero-to-gpu/) · [从 0 开始后训练与 RL](https://zyaochen.github.io/zero-to-rl/) · [从 0 开始 Agent 运行时](https://zyaochen.github.io/zero-to-agent/)
- **语言源码与 nginx（9 套）**：[Go 源码长卷](https://zyaochen.github.io/go-source-scroll/) · [Rust 源码长卷](https://zyaochen.github.io/rust-source-scroll/) · [Python 源码长卷](https://zyaochen.github.io/python-source-scroll/) · [Erlang 源码长卷](https://zyaochen.github.io/erlang-source-scroll/) · [Java 源码长卷](https://zyaochen.github.io/java-source-scroll/) · [LuaJIT 源码长卷](https://zyaochen.github.io/luajit-source-scroll/) · [JavaScript 源码长卷](https://zyaochen.github.io/js-source-scroll/) · [C++ 源码长卷](https://zyaochen.github.io/cpp-source-scroll/) · [nginx 运维、开发与云原生](https://zyaochen.github.io/nginx-devops/)

</details>

## 30 秒试一下

```bash
# 1) 纯 CPU 算一张 H100 上 vLLM 能分到多少 KV 缓存
git clone https://github.com/zyaochen/zero-to-vllm.git && python3 zero-to-vllm/02-ledger/sim_ledger.py --model qwen3-8b --gpu h100-sxm

# 2) 启动 Weft 上下文画布（http://localhost:3001）
npm install -g weft-canvas && weft serve
```

## 边界与限制

- **全部电子书与配套代码只采用公开资料与教学建模**：`zero-to-*` 是学习模拟器而非库，SRE 算例与 TLA+/DES 仿真用于验证机理与不变量，不替代真实硬件压测与生产变更评审；示意参数均已在正文明标。
- **个人工具边界**：Weft 数据仅存本地浏览器 IndexedDB（桌面安装包未签名）；weaverbird / llm-relay / Jarvis / skills 为个人工具，不保证跨版本兼容。完整 11 条限制见 [zyaochen.github.io/#limits](https://zyaochen.github.io/#limits)。
- 2016–2017 年旧博客已归档至 [archive/hexo-blog-2017](https://github.com/zyaochen/zyaochen.github.io/tree/archive/hexo-blog-2017)。对哪个仓库有问题，直接在对应仓库开 issue。
