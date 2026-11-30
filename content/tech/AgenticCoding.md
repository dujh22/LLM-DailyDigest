+++
title = 'Agentic Coding'
date = 2026-11-30T00:00:00+08:00
draft = true
toc = true
+++

# Agentic Coding

> 一句话概述：让大模型以 Agent 的方式自主完成编程任务：读代码、调工具、执行、看反馈、再修正，循环直到任务完成。人的角色从"写代码"变成"定目标、给约束、做验收"。

## 概念与定义

1. Agent 任务的特点是：
   1. **路径多样：** 完成同一个编程任务可能有无数种合理的步骤组合
   2. **结果导向：** 我们真正关心的是最终结果，而不是中间每一步是否「标准」
   3. **需要探索：** 有时候必须尝试几种方法才能找到可行的路径
2. 软件开发是 **「长链路、强约束、强验证」** 的任务。
3. Coding Agent 普遍存在的问题：
   1. 局部最优：一步一步「续写」，不等于全局规划。后面发现不对再补丁式修修补补（历史债务快速累积）。
   2. 一旦走偏，会沿着偏差继续滚雪球
   3. 输出是流式的，无法回头修改之前输出的内容
   4. 满足约束的能力有限，而代码是强语法/强语义约束的
   5. 天然单线程思考，难并行探索
4. 上下文窗口的限制是影响 Coding Agent 设计最核心的约束条件。Coding Agent 需要精心设计上下文管理策略，而不是简单地把所有信息塞进窗口。

## 主流工具

| 工具             | 定位                                                             | 链接                                                                            | 备注                                                                                                                        |
| ---------------- | ---------------------------------------------------------------- | ------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------- |
| Codex            | OpenAI 的编程 Agent，CLI / IDE 插件 / 云端三种形态               | [openai/codex](https://github.com/openai/codex)                                    | CLI 开源；项目配置文件为 `AGENTS.md`；支持云端沙箱并行跑任务                                                              |
| Claude Code      | Anthropic 的终端原生编程 Agent，另有 IDE / 桌面 / Web 版         | [anthropics/claude-code](https://github.com/anthropics/claude-code)                | 项目配置文件为 `CLAUDE.md`；Hooks、Subagents、Skills、MCP 扩展性强                                                        |
| ZCode            | 智谱的 Agentic Development Environment（ADE），桌面 / Web / 终端 | [zcode.z.ai](https://zcode.z.ai) · [zai-org/ZCode](https://github.com/zai-org/ZCode) | 开源（Apache 2.0）、应用免费，需自备 GLM Coding Plan 或 API；`/goal` 模式持续执行到目标达成；可远程 / 微信 / 飞书下发任务 |
| DeepSeek Harness | DeepSeek 的开源 Agent Harness（`dsh`），模型无关               | [deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness)    | MIT 协议，仍是开发者预览版；基于 Cordis「一切皆插件」；Standard / Code / Minimal / Creator 四种模式                         |
| Trae             | 字节跳动的 AI IDE                                                | [trae.ai](https://www.trae.ai)                                                     | 有国内版与国际版；内置 Builder / SOLO 等 Agent 模式                                                                         |
| WorkBuddy        | 腾讯的 AI Agent 工作台，办公 + 编程双模式                        | [workbuddy.cn](https://www.workbuddy.cn)                                           | 偏通用办公，编程是其中一个模式；可多任务并行、云端任务 7×24 运行；对接腾讯文档 / 会议等                                    |
| OpenClaw         | 开源个人 AI Agent，本地运行并接入各类聊天软件                    | [openclaw/openclaw](https://github.com/openclaw/openclaw)                          | 前身为 Clawdbot / Moltbot；通用 Agent，非编程专用                                                                           |

## 核心机制

1. Coding Agent构成
   1. Messages
   2. Tool Calling 机制：Coding Agent 的核心能力来自工具调用，具体工具包括：文件操作、代码执行、代码搜索、项目导航
   3. Reasoning Content
   4. Prompt Caching 通过缓存上下文前缀的计算结果来解决多次处理整个上下文大量的重复计算和延迟。关键在于： 缓存基于前缀匹配 。把稳定内容放在前面、动态内容放在后面、避免在稳定前缀中插入可变内容。
   5. Agent Loop：模型基于对任务不断演进的理解**自主做出决策**
   6. 循环的终止条件
2. Coding Agent常见问题与解决办法
   1. 在会话之间没有持久记忆：结构化任务追踪、会话总结、记忆落盘
   2. 上下文窗口耗尽：观察遮蔽、LLM摘要、任务拆解
   3. 有效上下文远小于标称值
   4. 长上下文的中间区域性能退化
   5. 新发现的任务被丢弃（LLM 在工作过程中会注意到各种问题，但在上下文空间紧张时，会选择忽略这些发现，不采取任何行动）：结构化任务追踪、外部工具代为记录
   6. 过早宣告完成：定期参考计划检查进度
   7. 工具选择不当
3. 强化学习用一个简单的循环来解决“预训练教会了模型「说」，但没有教会它「做」。"：尝试 → 反馈 → 调整。1. RL 训练的效果高度依赖奖励信号的设计。如果只奖励「任务完成」，模型可能学会走捷径（Reward Hacking）；如果奖励信号太复杂，训练可能不稳定。

## 实践经验

1. 保持对话简短、专注，每个对话只做一件事。
2. 如果把对话视为任务的基本单位，那么一个功能或 bug 修复就自然变成了一组相互关联的对话。关键是：不要试图在一个对话里完成所有事情。每当你发现当前任务已经完成，或者对话开始变得混乱，就应该开始一个新对话。
3. 编写有效的项目配置文件。
4. 当对话超过 80K-100K token 时，考虑开始新对话。
5. Compounding Engineering：让系统自我改进。将经验沉淀到项目文档，让 bug 修复产生长期价值，从代码审查中提取模式，建立可复用的工作流程。
6. 对人难的事，对 AI 也难。
7. 刻意练习：像学乐器一样学习 AI。

## 踩坑记录

## 参考资料

- 用第一性原理拆解 Agentic Coding：从理论到实操 https://mp.weixin.qq.com/s/Zlwn42KyfjgwfX6lp-JthQ
