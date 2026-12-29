+++
title = 'NewHarness'
proposer = '杜晋华'
since = '2026-12-04'
date = 2026-12-04T00:00:00+08:00
draft = false
toc = true
+++

# NewHarness

> 研究方向：**新 Harness 产品与平台**——跟踪模型厂商与 Agent 产品方推出的 Agent Harness（执行框架 / 工作环境）的发布、开源与平台化，关注"Harness 如何从模型的工程外壳演变为争夺开发者生态与落地入口的新战场"，而非单项 Harness 优化算法或评测方法。

## 研究范畴

NewHarness（new harness product watch）是本站的横向跟踪方向。与 [HarnessEvolve]({{< relref "/research/HarnessEvolve" >}}) 关心评测 / Agent harness 的工程化、自进化与 harness 效应度量不同，本方向只跟踪"作为产品与平台的 Harness"；与 [NewAgent]({{< relref "/research/NewAgent" >}}) 跟踪面向终端用户的 Agent 产品形态、[NewModel]({{< relref "/research/NewModel" >}}) 跟踪模型本身相比，本方向聚焦夹在两者之间、"Model + Harness = Agent"公式中的那一层。本方向涵盖：厂商官方 Harness 的发布与迭代（DeepSeek Harness、Qoder Better Harness、MiniMax Design 等）；Harness 作为平台开源与嵌入（OpenAI 开源 Codex Harness 的 CLI / SDK / app-server，把 Agent 循环装进业务软件而非聊天框）；Harness 之间的互相调度（Claude Code、Codex 作为子代理被装进 DeepSeek Harness）；零配置、云端虚拟机、多 Bot 原生协同的"有主见" Harness（Grok Bot）与高度可定制的本地 Harness（OpenClaw、Hermes）的路线之争；以及基于 skill 文件的 Agent-to-Agent 接入入口（让自己的 Agent 接待别人的 Agent）。社区关注的核心问题包括：Harness 是否正在取代模型成为上游入口；开放 Harness 与封闭一体化体验谁能胜出；Harness 效果如何公允评估、防止"一套 Harness 超越顶尖模型"类不可复现宣传；以及长程多 Agent 运行的 Token 成本与配额能否被用户承受。

## 研究挑战

- 效果归因与评估：同一模型换 Harness 表现差异巨大（ARC-AGI-3 上仅调整保留推理与上下文压缩即从 13.3% 升至 38.3%），但缺少公认的评估口径，夸大与不可复现的宣传难以甄别。
- 产品成熟度：开发者普遍反馈运行不稳定、配置繁琐、"毛边随处可见"，不少 Harness 仍像项目制工具，需要大量调试适配才能复用。
- 开放与主见的权衡：零配置、强制云端 VM 的一体化 Harness 上手体验好但无法更换模型与本地深度定制，可定制 Harness 则陷入"配置地狱"。
- 互操作与版本兼容：Harness 之间互相作为子代理调度、MCP / skill 接入日益普遍，但会话存储结构、协议与权限模式频繁不兼容变更。
- 成本与配额：多 Agent 后台互相通信、持续调用工具会燃烧巨量 Token，配额限制与算力账单直接决定"一人公司"式用法能否普及。
- 安全与人类把关：Harness 嵌入业务系统后可读写核心数据，需在宿主应用中保留审批、权限边界与运行隔离，避免 Agent 间传递时关键反馈被摘要丢失。

## 自研项目

- [LLM-DailyDigest](https://github.com/dujh22/LLM-DailyDigest) — 本站日报系统，持续采集各家 Harness 的发布、开源与生态动态并按本研究方向聚合条目。
- [EvolveLLM](https://github.com/dujh22/EvolveLLM) — 博士课题《Toward True ASI》承载仓库，Harness 平台的演进为其自进化研究提供执行底座参照。

## 自研洞察

<!-- human-only:start 自研洞察｜仅限人类手动编辑：AI 与自动化流程不得修改，确需修改必须先询问人类并获得同意 -->
*（待人工补充）*
<!-- human-only:end 自研洞察 -->

## 自研经验

<!-- human-only:start 自研经验｜仅限人类手动编辑：AI 与自动化流程不得修改，确需修改必须先询问人类并获得同意 -->
*（待人工补充）*
<!-- human-only:end 自研经验 -->

## 研究经验

<!-- research-experience:start｜随日报整备自动更新：每条经验是面向整个研究社区的洞察或方法论，后附支撑它的具体工作。可人工修订，下次自动更新会在此基础上增量合并 -->
1. **运行时可控性**：开发者型 Harness 应提供运行中介入、子智能体干预与失败原因展示，避免自主执行成为不可控黑箱；把关键决策固化为需人工审批放行的契约，可直接决定产出能否商用。
   - [UniVA-Skill：审批绑定的全栈视频生产](../../updates/2026-12-29/#univa-skill) · 2026-12-29
   - [AGENTBOX：状态保持式智能体协作](../../updates/2026-12-19/#agentbox) · 2026-12-19
   - [Claude Code：本地配置起草与子智能体干预](../../updates/2026-12-05/#claude-code) · 2026-12-05
2. **结构化工具边界**：Harness 宜先以封装工具和有状态环境收窄行动空间，再保留代码扩展；输入侧同理，锚定字节级可验证的封闭数据形态而非逐模态枚举，免训练即可泛化开放模态。
   - [Omni-Agent：以封闭数据形态驾驭开放模态](../../updates/2026-12-26/#omni-agent) · 2026-12-26
   - [KEEL：脚手架替代模型容量](../../updates/2026-12-19/#keel) · 2026-12-19
   - [ATHENA：任务无关具身导航脚手架](../../updates/2026-12-18/#athena) · 2026-12-18
   - [DeciderGraph：程序图约束的低成本执行](../../updates/2026-12-09/#decidergraph) · 2026-12-09
   - [VideoPkg：代码即行动视频工具包](../../updates/2026-12-08/#videopkg) · 2026-12-08
3. **技能渐进披露**：大规模技能库应先将任务诊断转成结构化查询，按任务与流水线阶段动态检索；路由描述须具体，否则上下文节省会转化为技能误选。
   - [PRISM-DS：任务画像驱动技能检索](../../updates/2026-12-18/#prism-ds) · 2026-12-18
   - [Claude Skills：三级按需加载省Token](../../updates/2026-12-09/#claude-skills-token) · 2026-12-09
4. **多智能体编排约束**：多智能体 Harness 应明确任务边界、状态通信与独立验收；扩容前先强化环境与状态管理，再将智能体数量作为测试时扩展轴权衡成本与性能。
   - [AGENTBOX：状态保持式智能体协作](../../updates/2026-12-19/#agentbox) · 2026-12-19
   - [Agensh 1.5：多智能体成本性能扩展](../../updates/2026-12-17/#agensh-1-5) · 2026-12-17
   - [CAMEL：可演化多智能体框架](../../updates/2026-12-16/#camel) · 2026-12-16
   - [TRAE Agent Team：职能智能体协作](../../updates/2026-12-15/#trae-agent-team) · 2026-12-15
   - [Swarm：五层原生多智能体编排](../../updates/2026-12-10/#swarm) · 2026-12-10
5. **上下文生命周期管理**：Harness 应结合上下文冻结、历史压缩与程序化工具调用优化交互拓扑；压缩后监控工具调用新颖性，防止关键上下文缺失引发活锁。
   - [Self-Induced Livelock：上下文压缩活锁诊断](../../updates/2026-12-19/#self-induced-livelock) · 2026-12-19
   - [MiniMax Code：上下文拓扑优化](../../updates/2026-12-10/#minimax-code) · 2026-12-10
6. **触发载荷隔离**：事件驱动型 Harness 应将外部载荷视为不可信数据，并仅允许预存流程显式授权其用途，降低自动执行中的提示注入风险。
   - [Claude Code：云端多触发定时任务](../../updates/2026-12-10/#claude-code) · 2026-12-10
7. **模型与治理解耦**：企业 Harness 应将沙盒、网络中继与审计存储置于模型和智能体之外的不可篡改控制面，以支持灵活选模、规模化运行与追责。
   - [Claude Managed Agents：自托管会话与沙箱](../../updates/2026-12-19/#claude-managed-agents) · 2026-12-19
   - [Agent 365：四层外部控制架构](../../updates/2026-12-19/#agent-365) · 2026-12-19
   - [火山MA：一站式智能体托管](../../updates/2026-12-17/#item-15) · 2026-12-17
   - [Gemini agent for business：企业多模型通用智能体](../../updates/2026-12-10/#gemini-agent-for-business) · 2026-12-10
8. **组件外置演进**：Harness 平台可将执行组件文件化并接入评测反馈，使能力调优脱离模型权重更新；自演化须把成本摆上计分板、按性能-成本帕累托择优，锁定评测集只评不训。
   - [智谱Loop+RSI：循环换深度，自演化算成本](../../updates/2026-12-24/#loop-rsi) · 2026-12-24
   - [PenguinHarness：Harness组件持续自进化](../../updates/2026-12-12/#penguinharness-harness) · 2026-12-12
9. **持久执行模式**：长程任务 Harness 应将持久目标与局部执行解耦，保持跨时段状态，并用环境证据验收完成，抑制目标漂移与虚假完成。
   - [Yimao：目标中心式长程执行](../../updates/2026-12-15/#yimao) · 2026-12-15
   - [Codex 持久模式：无间断长程执行](../../updates/2026-12-12/#codex) · 2026-12-12
10. **模型框架协同设计**：编程 Harness 不应只做模型外壳；协同设计编排模型与执行框架，可更稳地平衡成功率、容错性与成本。
    - [Sakana Code 与 Fugu Max v2：模型框架协同编排](../../updates/2026-12-15/#sakana-code-fugu-max-v2) · 2026-12-15
11. **连续视觉反馈**：电脑操作型 Harness 宜用实时视频流替代离散截屏，降低观察延迟并缩短交互任务耗时。
    - [Skydive：实时视频流电脑操作](../../updates/2026-12-16/#skydive) · 2026-12-16
12. **跨环境统一接口**：多 Harness 平台应统一执行、轨迹采集、环境评分与数据导出接口，并记录决策时可见上下文，以减少重复适配并保证复现。
    - [Roller：跨Harness轨迹采评一体化](../../updates/2026-12-17/#roller-harness) · 2026-12-17
13. **单智能体乐观并发**：并发任务可移植数据库乐观并发控制：多数任务语义可交换，单常驻智能体在共享快照上投机执行，提交前检查可交换性、效果不可撤销前合并即可，无需多智能体编排。
    - [O-Machine：异步多任务智能体脚手架](../../updates/2026-12-22/#o-machine) · 2026-12-22
14. **双速率实时运行时**：实时场景的 Harness 宜把深思与交互分置速率层，等不及模型回复的纠错与难撤销动作预检交程序层，可省输入词元；显式不变量约束下，不换更强模型也能长期稳定应对变化环境。
    - [Robo-Pi：程序层实时纠错的机器人脚手架](../../updates/2026-12-26/#robo-pi) · 2026-12-26
    - [AstraBrain-Agent：双速率容错实时机器人架构](../../updates/2026-12-24/#astrabrain-agent) · 2026-12-24
15. **整机级安全边界**：无人值守运行的中断多来自面向人的系统默认而非模型能力；把安全边界从单条命令上移到整台机器、让系统适配 Agent，可消除大部分自主运行中断点。
    - [t3os：面向智能体的专用操作系统](../../updates/2026-12-27/#t3os) · 2026-12-27
<!-- experience-seen: 2026-12-22/o-machine 2026-12-24/astrabrain-agent 2026-12-24/loop-rsi 2026-12-26/omni-agent 2026-12-26/robo-pi 2026-12-27/t3os 2026-12-29/univa-skill -->
<!-- research-experience:end -->

## 相关工作

**代码 / 产品**
- [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness) — DeepSeek 8 月 13 日开源的 Agent 框架，定位"Model + Harness = Agent"中的工程外壳；v0.1.0-rc.8 起模型适配器支持原生图片输入，Claude Code 与 Codex 可作为 Profile Bundle 子代理按需安装（Codex 支持非交互权限模式与多命名实例），web_search 支持并发，Windows 增加持久 PowerShell 会话，SQLite 存储结构有不兼容变更
- [Codex](https://github.com/openai/codex) — OpenAI 以 Apache-2.0 开源的 Codex Harness，提供 `codex exec`（有边界的自动化流水线）、TypeScript / Python SDK（编程式控制线程与任务生命周期）与 app-server（JSON-RPC 协议，支持持久会话、事件流、中途打断、暴露宿主工具与人类审批）三件套
- [OpenClaw](https://github.com/openclaw/openclaw) — 高度可定制、可跑本地开源模型的个人 Agent Harness，与 Hermes 同为 Grok Bot 一体化路线的对照组

**报道 / 案例**
- [刚刚，DeepSeek Harness 重磅更新，多模态能力增强](https://mp.weixin.qq.com/s/GZU1GSnCiGIPKwpnuvWigA) — APPSO：解读 v0.1.0-rc.8 更新，判断 DeepSeek Harness 正从"给 DeepSeek 配一套 Agent 工具"变成调度模型、组织 Agent、管理任务与工具的通用工作环境，未来开发者面对的问题将是"用哪套 Harness 把 Claude Code、Codex、DeepSeek 一起用起来"
- [震撼！OpenAI全面开源Codex Harness](https://mp.weixin.qq.com/s/fbKi7IrAvmv49IfJbI9w7Q) — 新智元：OpenAI 主张把 Agent 带进围绕实际工作设计的软件而非通用聊天框；ARC-AGI-3 上 GPT-5.6 Sol 仅改两项 Harness 设计即从 13.3% 升至 38.3%、输出 Token 减少六倍；Thrive Holdings 与 Crete 税务试点处理 7000 份申报表、准备时间缩短约三分之一，Cisco 用 Codex SDK 构建 App Builder，官方物流看板模板 Relay 演示上下文自动注入、MCP 调用与写操作前的人类审批（[官方博客](https://developers.openai.com/blog/codex-as-a-platform)）
- [硅谷CEO: Grok Bot诞生，震撼程度堪比Claude Code时刻！](https://mp.weixin.qq.com/s/Suq0Z4bseQHEzL42s18Nbw) — 新智元：Grok Bot 走"极度主见"路线——零配置、所有 Bot 强制运行在独立云端 VM 以实现安全隔离、iMessage 式界面下多 Bot 自动互发消息接力；Alex Finn 的"CEO Bot + 五员工 Bot"一人公司配置与 Agent Mail、Tailscale 等插件；反方观点指出聊天式界面不够严肃、底层模型尚非独孤求败、配额限制让重度用法成为"富人游戏"，与 OpenClaw / Hermes 应是共存而非取代
- [AI忙落地，Harness能否成为"终极武器"？](https://mp.weixin.qq.com/s/I25cSv_ObkXEYstWz24C6A) — 钛媒体：梳理 8 月 Harness 产品化热潮（Qoder Better Harness 开源、DeepSeek Harness 发布并获超算互联网 / QQ / 企微 / 阿里云等接入、MiniMax 发布 Agent 工作台 MiniMax Design）与 DeepSeek 组建 Harness 专项团队对标 Claude Code 的背景；指出国内 Harness 仍不稳定、像项目制工具，且效果评估缺乏共识（J-Space Cognition Suite 宣称让 V4-Pro 超越 Fable 5 后被质疑无法复现）
- [我们把硅星人变成了Agent！各位Founder请让你们的Agent放马过来吧！](https://mp.weixin.qq.com/s/fCVD5_M99IsCTewWG4hCmQ) — 硅星人Pro：以一份公开 SKILL.md 作为"硅基入口"，让创业者的 Agent 来自荐项目的 Demo Agent；用"人格.md"写入"反馈先行""给了数字就验算""记账静音"等行为规则，开发由 Claude Code 完成、对话侧选用 DeepSeek，判断权保留给真人，并计划开源"让自己的 Agent 接待别人的 Agent"的通用能力、把 A2A 表现纳入 Agent 评测
- [DeepSeek Harness：可演化插件工作台](../../updates/2026-11-15/#deepseek-harness) — 本站日报条目
- [DeepSeek提出下一代 Super-agent Harness 架构](../../updates/2026-11-02/#deepseek-super-agent-harness) — 本站日报条目：把调度、缓存、存算分离、看门狗等计算机系统思想引入 Agent 底层
- [Grok Bot：约束验证驱动开发](../../updates/2026-11-23/#grok-bot) — 本站日报条目：Grok Bot 团队用可执行约束与自动验证替代自然语言规则，单月 1.1 万个 PR、撤回率约 0.5%
- [Freehand：最小预设智能体框架](../../updates/2026-12-03/#freehand) — 本站日报条目：仅给模型 Shell、记忆与资源计量器，在前沿模型上超过 Codex、Claude Code、Gemini CLI 与 DeepSeek Harness 等原生框架
