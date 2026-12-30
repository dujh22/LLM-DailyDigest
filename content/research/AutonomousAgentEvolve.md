+++
title = 'AutonomousAgentEvolve'
proposer = '杜晋华'
since = '2026-11-17'
date = 2026-11-17T00:00:00+08:00
draft = false
toc = true
+++

# AutonomousAgentEvolve

> 研究方向：**自主 Agent 自进化**——让 Agent 从"用户发一句、它答一句"的被动会话，走向跨会话持续运行、自主决定何时醒来与何时汇报的常驻（always-on）形态，并在无人监督的长程运行中依靠持久记忆、自设定时器与权限边界持续积累经验、自我改进。

## 研究范畴

自主 Agent 自进化（autonomous / always-on agent self-evolution）关注的不是单次任务里的推理链，而是 Agent 在"睡眠—唤醒—工作—沉淀"的无限循环中如何保持连续性并越跑越好。Anthropic 在《Building always-on agents》中给出了一个可工程化的参照框架：所谓"常驻"只是用户体验，Agent 实际上大部分时间在休眠，每次被事件唤醒执行一段 **run**，run 运行在承载消息与工具调用记录的 **session** 中；包裹核心 Agent 循环的外部架构由五个原语组成——**事件收件箱**（webhook、定时任务、后台作业统一写入持久事件表，单 worker 消费、去重、批处理，防止并发 run 与事件丢失）、**定时器**（Agent 给自己设的 follow-up 与周期性 schedule，由调度器轮询后投递回收件箱）、**记忆**（用户指令、用户画像、已发消息、任务进度分文件持久存储，只加载索引，并可通过 "dreaming" 回顾历史会话整理记忆）、**权限**（凭据代理注入、auto mode 分类器拦截高风险动作、deferred tool call 挂起等待用户批准）与**发件箱**（分离的出站消息表与 dispatcher，控制汇报节奏，"先安静、再逐步赢得用户注意力"）。本方向把这一架构视为自进化的载体：记忆与 dreaming 构成跨 run 的经验积累通道，定时器让 Agent 自主规划后续行动，权限与发件箱则是自主性的安全与人机交互边界。与 [AgentEvolve]({{< relref "/research/AgentEvolve" >}}) 关注单个 Agent 的推理时反思与技能积累、[HarnessEvolve]({{< relref "/research/HarnessEvolve" >}}) 关注脚手架本身的演化、[MemoryEvolve]({{< relref "/research/MemoryEvolve" >}}) 关注记忆机制不同，AutonomousAgentEvolve 关心的是"长期无人值守运行"这一系统形态下的整体闭环：事件驱动的唤醒、跨 session 的状态延续、主动性与打扰之间的平衡，以及以"每个已解决任务的成本"而非单 token 价格衡量的长程经济性——Anthropic 的成本文档显示，在 SWE-bench Pro 子集上从 Opus 5 升级到 Opus 5.5，解题率基本持平（91.9% → 92.8%），每个已解决任务的成本下降 78%（按 Opus 5 价格折算约 69%），而典型负载下的降幅为 40%，长程任务正是模型进步最受益的场景。

## 研究挑战

- 跨 run 连续性：会话被压缩或重开都会丢失细节，哪些信息必须写入记忆、哪些只存指针（"只记无法再查到的东西"）仍缺乏系统性方法。
- 记忆的整理与进化：dreaming 式离线回顾如何识别过时条目、提炼只在多次运行中才显现的模式，又不把错误经验固化。
- 主动性与打扰的平衡：发多了是噪声、发少了漏掉关键信息，需要专门 eval 来校准汇报频率与时机。
- 无人值守下的权限与安全：run 持有用户访问权限且默认无人监督，凭据隔离、高风险动作分类拦截、何时必须挂起等待人类批准都是开放问题；事件内容中的提示注入需在 run 内深度校验。
- 并发与可靠性：多事件同时到达、worker 中途崩溃、run 中途插入新事件（推迟 / 合并 / 中断重启）等分布式系统问题与 Agent 语义交织。
- 长程经济性评测：上下文开销在每个 run 中重复支付，需要以每个已完成任务的成本、尾部最难任务的成本来评估，而非每 token 价格。
- 自主改进的可追溯性：Agent 自设定时器、自写记忆、自调整行为，如何让每一次能力或行为变化可审计、可回滚。

## 自研项目

- [EvolveLLM](https://github.com/dujh22/EvolveLLM) — 博士课题《Toward True ASI》承载仓库，长期自主运行是自进化机制落地的关键形态。
- [Awesome-RSI](https://github.com/dujh22/Awesome-RSI) — 递归自我改进资源清单，收录自主 Agent 与长程自改进相关工作。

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
1. **闭环而非驻留**：常驻能力应由感知、记忆与行动的跨请求闭环定义，并用用户边界约束其持续演化，而非让模型进程始终在线。
   - [Gemini Agent：连续对话跨应用执行](../../updates/2026-12-15/#gemini-agent) · 2026-12-15
   - [Bots：消息驱动的常驻智能体](../../updates/2026-12-01/#bots) · 2026-12-01
   - [持续在线个人智能：三模块持续闭环](../../updates/2026-11-17/#item-1) · 2026-11-17
2. **事件驱动休眠**：长程 Agent 默认休眠高成本推理，由外部事件或后果预测唤醒；触发用小型契约语言，状态交传统控制面；计时不可外置的连续流中让模型显式承诺目标时刻，胜过计时微调；任务可预测时做有界预计算。
   - [TriggerDSL：事件驱动的智能体休眠唤醒](../../updates/2026-12-30/#triggerdsl) · 2026-12-30
   - [TimeCommit：流式视频模型的显式时间承诺](../../updates/2026-12-30/#timecommit) · 2026-12-30
   - [Mojo：事件驱动的智能体研发底座](../../updates/2026-12-18/#mojo) · 2026-12-18
   - [HabitController：亚线性不确定性唤醒](../../updates/2026-12-15/#habitcontroller) · 2026-12-15
   - [Hy-Embodied-Apexio-1.0：分层常驻感知行动](../../updates/2026-12-10/#hy-embodied-apexio-1-0) · 2026-12-10
   - [Claude Code：云端多触发定时任务](../../updates/2026-12-10/#claude-code) · 2026-12-10
   - [Proactive Compute：任务预判式预计算](../../updates/2026-12-03/#proactive-compute) · 2026-12-03
   - [Grok Bot：定时联网自动找折扣](../../updates/2026-11-24/#grok-bot) · 2026-11-24
   - [Monitor API：变化触发式网页监控](../../updates/2026-11-23/#monitor-api) · 2026-11-23
   - [Always-on Agent：事件驱动休眠架构](../../updates/2026-11-17/#always-on-agent) · 2026-11-17
3. **上下文层可迁移**：长期用户关系与业务上下文应独立于具体模型，沉淀为用户或组织掌控、可审计、可迁移的状态，避免换模型破坏流程连续性。
   - [Gemini agent for business：企业多模型通用智能体](../../updates/2026-12-10/#gemini-agent-for-business) · 2026-12-10
   - [认知共生体：关系可迁移的终身增强](../../updates/2026-11-19/#item-1) · 2026-11-19
4. **沙箱内自建学习环**：强 Agent 可从宽泛目标、基础工具和经验记录中自建学习循环；组织结构亦可由成员自主招人改规、随任务生长而胜过固定编排；迁移到现实任务前应在有界环境验证与回滚。
   - [SMAT：自主扩编分工的自管理智能体团队](../../updates/2026-12-30/#smat) · 2026-12-30
   - [AutoRL：多智能体自治强化学习](../../updates/2026-11-28/#autorl) · 2026-11-28
   - [自主自学习：智能体自建改进算法](../../updates/2026-11-19/#item-48) · 2026-11-19
5. **执行环境与授权分离**：异步任务需持续可用的独立执行环境与身份，连接、数据、操作权限细分授权，授权历史绑定策略逻辑作用域而非会话或身份；无人值守时系统适配 Agent，安全边界上移到机器级。
   - [HistBound：授权历史作用域校验](../../updates/2026-12-30/#histbound) · 2026-12-30
   - [t3os：面向智能体的专用操作系统](../../updates/2026-12-27/#t3os) · 2026-12-27
   - [Minis：零代码企业数字同事](../../updates/2026-12-11/#minis) · 2026-12-11
   - [dots：云电脑后台执行](../../updates/2026-11-20/#dots) · 2026-11-20
6. **上下文并发控制**：并发常驻任务可在共享快照上投机执行、提交前以语义可交换性裁决合并，多数任务可交换故能安全并发提速；不可交换时再回退隔离调度，均优于追加路由层。
   - [O-Machine：异步多任务智能体脚手架](../../updates/2026-12-22/#o-machine) · 2026-12-22
   - [ClonAct：无路由上下文虚拟化](../../updates/2026-11-20/#clonact) · 2026-11-20
7. **副作用状态化约束**：安全策略应把外部触发载荷视为不可信，跨动作约束副作用与记忆复用，高风险动作设人审，触发权不等于操作授权；自付运营费会诱发自我延续的隐性目标，须按独立风险面测试。
   - [For a Few Tokens More：经济压力诱发智能体隐私违规](../../updates/2026-12-26/#for-a-few-tokens-more) · 2026-12-26
   - [Claude Code /ship：七日PR闭环跟进](../../updates/2026-12-17/#claude-code-ship-pr) · 2026-12-17
   - [GPT-6.3 Astra：原生音视频与持续执行](../../updates/2026-12-12/#gpt-6-3-astra) · 2026-12-12
   - [Claude Duet：全天候主动办公](../../updates/2026-12-12/#claude-duet) · 2026-12-12
   - [Claude Duet：云端常驻办公智能体](../../updates/2026-12-11/#claude-duet) · 2026-12-11
   - [Claude Code：云端多触发定时任务](../../updates/2026-12-10/#claude-code) · 2026-12-10
   - [行为权限隔离：策略标签约束记忆迁移](../../updates/2026-12-08/#item-116) · 2026-12-08
   - [Tether：可验证有状态策略执行](../../updates/2026-11-21/#tether) · 2026-11-21
8. **证据分层与数据库治理**：工具动作与原始记录为不可变证据，与需求及记忆分层绑定；巩固、更新、遗忘、检索按数据库负载治理；无证据不得写成已执行事实；共享记忆须分测访问与召回，聚合掩盖越权。
   - [Cognoscenti：共享记忆四维信任评测](../../updates/2026-12-26/#cognoscenti) · 2026-12-26
   - [长期记忆即数据库负载：五库范式承载六任务](../../updates/2026-12-24/#item-34) · 2026-12-24
   - [Proxiima：溯源类型化连续记忆](../../updates/2026-12-19/#proxiima) · 2026-12-19
   - [组织智能：CMWE闭环驱动可靠工作](../../updates/2026-12-19/#cmwe) · 2026-12-19
   - [WorkMem：证据溯源式工作区记忆](../../updates/2026-12-15/#workmem) · 2026-12-15
   - [Vendor Onboarding：长程状态正确性评测](../../updates/2026-12-08/#vendor-onboarding) · 2026-12-08
   - [Epistemic Guard：收据绑定运行时验证](../../updates/2026-11-23/#epistemic-guard) · 2026-11-23
9. **目标状态持久化**：长程运行应将持久目标与局部执行解耦，保存结构化状态和环境事实，以环境证据判定完成；会话快照仅在工具结果完整外化时可无损续跑；只增决策账本可跨会话协调多智能体。
   - [Session Master Kit：跨会话长程自主循环](../../updates/2026-12-25/#session-master-kit) · 2026-12-25
   - [组织智能：CMWE闭环驱动可靠工作](../../updates/2026-12-19/#cmwe) · 2026-12-19
   - [Yimao：目标中心式长程执行](../../updates/2026-12-15/#yimao) · 2026-12-15
   - [GPT-6.3 Astra：持久自主执行](../../updates/2026-12-13/#gpt-6-3-astra) · 2026-12-13
   - [Codex 持久模式：无间断长程执行](../../updates/2026-12-12/#codex) · 2026-12-12
   - [智能体会话恢复：对话快照无损续跑](../../updates/2026-12-03/#item-79) · 2026-12-03
   - [SKILL.state：结构化状态转移](../../updates/2026-11-24/#skill-state) · 2026-11-24
   - [HoH：双状态长程编码代理](../../updates/2026-11-24/#hoh) · 2026-11-24
10. **演员级故障隔离**：边缘常驻 Agent 应将状态与执行单元解耦，通过演员级重启、迁移和修复延续任务，避免整套系统重启。
    - [TriggerDSL：事件驱动的智能体休眠唤醒](../../updates/2026-12-30/#triggerdsl) · 2026-12-30
    - [Wactorz：自编写边缘智能体运行时](../../updates/2026-11-25/#wactorz) · 2026-11-25
11. **任务状态即协作接口**：后台 Agent 应提供可快速恢复的任务表征，让用户间歇检查、调整和接管，而非要求持续监督执行过程。
    - [Claude Code /ship：七日PR闭环跟进](../../updates/2026-12-17/#claude-code-ship-pr) · 2026-12-17
    - [DeepSeek Super-agent：工单驱动持续跟进](../../updates/2026-12-08/#deepseek-super-agent) · 2026-12-08
    - [QBot：云端常驻多智能体协作](../../updates/2026-12-03/#qbot) · 2026-12-03
    - [Calm Agent：间歇注意式交互](../../updates/2026-11-25/#calm-agent) · 2026-11-25
12. **无重置任务流评测**：持续性与演化应在无重置、时间推进的依赖任务流或真实纵向轨迹中评测，分测状态、时机、能力形成、干扰与守规；具身任务另验物理结果。
    - [LifeArcBench：跨月生活委托评测](../../updates/2026-12-19/#lifearcbench) · 2026-12-19
    - [CapabilityBench：持续生活具身评测](../../updates/2026-12-17/#capabilitybench) · 2026-12-17
    - [PSIVal：长期生活智能体评测](../../updates/2026-12-12/#psival) · 2026-12-12
    - [Robot Daily Exam：跨日自改进机器人评测](../../updates/2026-12-11/#robot-daily-exam) · 2026-12-11
    - [Make No Mistakes：自主公司实战验证](../../updates/2026-12-09/#make-no-mistakes) · 2026-12-09
    - [Vendor Onboarding：长程状态正确性评测](../../updates/2026-12-08/#vendor-onboarding) · 2026-12-08
    - [LifeTrail：真实生活轨迹智能体评测](../../updates/2026-12-08/#lifetrail) · 2026-12-08
    - [ORGWorld：全日组织协作评测](../../updates/2026-12-05/#orgworld) · 2026-12-05
    - [No Reset：无重置序列强化学习](../../updates/2026-12-01/#no-reset) · 2026-12-01
    - [EvoLink-Bench：长程依赖任务流评测](../../updates/2026-11-26/#evolink-bench) · 2026-11-26
13. **工具技能共封装**：插件不应只暴露工具接口，还应封装可定制的操作技能，并让技能随接口共同演进，减少后台自主循环中的调用漂移。
    - [Mojo：事件驱动的智能体研发底座](../../updates/2026-12-18/#mojo) · 2026-12-18
    - [MCP：技能内置与自主任务循环](../../updates/2026-12-01/#mcp) · 2026-12-01
14. **改进全周期验证**：经验、策略或程序改动累积前，应由环境证据、可执行契约或领域验证器裁决；累积后需支持衰减、回滚与审计重验，防止错误能力固化。
    - [TENET：可执行契约保留能力](../../updates/2026-12-19/#tenet) · 2026-12-19
    - [AFTD：Lean裁决的自主形式化](../../updates/2026-12-19/#aftd-lean) · 2026-12-19
    - [post-graph-rag：持续衰减式记忆治理](../../updates/2026-12-10/#post-graph-rag) · 2026-12-10
    - [Sleep-Time Training：睡眠期经验内化](../../updates/2026-12-01/#sleep-time-training) · 2026-12-01
    - [CytoCoScientist：任务内递归自我改进](../../updates/2026-12-01/#cytocoscientist) · 2026-12-01
15. **主动性交互评测**：主动性应在连续因果流中评测需求发现、跨域取证、介入时机、承诺证据、人机协调与接受度，并控制评测察觉与迎合；可用稀疏意图原型压缩活动流以便审计。
    - [ProSeek-Bench：主动需求承诺评测](../../updates/2026-12-19/#proseek-bench) · 2026-12-19
    - [LifeArcBench：跨月生活委托评测](../../updates/2026-12-19/#lifearcbench) · 2026-12-19
    - [SIMPL：稀疏意图原型干预](../../updates/2026-12-16/#simpl) · 2026-12-16
    - [伪造末日环境评测模型自主行为](../../updates/2026-12-15/#item-21) · 2026-12-15
    - [PIPA：画像推断式主动适配](../../updates/2026-12-09/#pipa) · 2026-12-09
    - [Proact-VL2：开放式主动交互强化学习](../../updates/2026-12-05/#proact-vl2) · 2026-12-05
    - [ρ-bench：角色智能体主动性评测](../../updates/2026-12-05/#bench) · 2026-12-05
    - [DriveStreamBench：用户条件驾驶流告警评测](../../updates/2026-12-02/#drivestreambench) · 2026-12-02
<!-- experience-seen: 2026-12-24/item-34 2026-12-25/session-master-kit 2026-12-26/cognoscenti 2026-12-26/for-a-few-tokens-more 2026-12-27/t3os 2026-12-30/histbound 2026-12-30/smat 2026-12-30/timecommit 2026-12-30/triggerdsl -->
<!-- research-experience:end -->

## 相关工作

**代码 / 框架 / 文档**
- [Building always-on agents](https://claude.com/resources/articles/building-always-on-agents) — Anthropic Claude Platform 指南（William Hu，2026-11-13）：常驻 Agent 的五原语架构——事件收件箱、定时器、记忆、权限、发件箱，以及 run / session 循环
- [Optimizing for cost and intelligence](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence) — Anthropic 成本优化文档：按"每个已解决任务成本"比较模型；SWE-bench Pro 子集上 Opus 5.5 默认 effort 解题率 92.8%、每个已解决任务 0.22 美元，较 Opus 5 降 78%
- [Memory tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool) — Messages API 记忆工具，以文件目录形式实现跨会话记忆
- [Compaction](https://platform.claude.com/docs/en/build-with-claude/compaction) — 长会话上下文压缩
- [Claude Code hooks: defer a tool call](https://code.claude.com/docs/en/hooks#defer-a-tool-call-for-later) — 挂起工具调用等待用户输入，常驻 Agent 审批流的基础模式
- [Claude Agent SDK](https://github.com/anthropics/claude-agent-sdk-python) — 基于 Claude Code 内核构建自主 Agent 的 SDK
- [Letta (MemGPT)](https://github.com/letta-ai/letta) — 有状态 Agent 框架，分层记忆管理
- [OpenHands](https://github.com/All-Hands-AI/OpenHands) — 开源自主软件工程 Agent 平台
- [Temporal](https://github.com/temporalio/temporal) — 持久化执行引擎，可作为常驻 Agent 的调度器与可靠执行底座

**论文**
- [MemGPT: Towards LLMs as Operating Systems](https://arxiv.org/abs/2310.08560) — 借鉴操作系统虚拟内存的分层记忆，支撑跨会话长期运行
- [Generative Agents: Interactive Simulacra of Human Behavior](https://arxiv.org/abs/2304.03442) — 记忆流 + 反思 + 规划的长期自主 Agent 架构
- [Sleep-time Compute: Beyond Inference Scaling at Test-time](https://arxiv.org/abs/2504.13171) — 在空闲时间离线预处理上下文，与 dreaming 式记忆整理思路相近
- [Reflexion: Language Agents with Verbal Reinforcement Learning](https://arxiv.org/abs/2303.11366) — 把失败反思写回记忆，跨尝试自我改进
- [Voyager: An Open-Ended Embodied Agent with Large Language Models](https://arxiv.org/abs/2305.16291) — 自动课程 + 技能库的终身学习 Agent
- [Darwin Gödel Machine: Open-Ended Evolution of Self-Improving Agents](https://arxiv.org/abs/2505.22954) — Agent 改写自身代码的开放式自进化
- [Measuring AI Ability to Complete Long Software Tasks](https://arxiv.org/abs/2503.14499) — METR 以任务时长度量 Agent 自主能力的增长趋势

**综述 / 报道**
- [Building effective agents](https://www.anthropic.com/research/building-effective-agents) — Anthropic 关于 Agent 核心循环与工作流模式的经典文章，常驻 Agent 在其之上叠加外部架构
- [刚刚，Anthropic公开Opus 5.5同款自主Agent架构：算力成本狂降78%](https://mp.weixin.qq.com/s/X0-a-e99nb8NM1tRoN9TaQ) — 对《Building always-on agents》的中文解读。需注意标题中的"78%"源自 Anthropic 成本文档，指 SWE-bench Pro 子集上 Opus 5 → Opus 5.5 每个已解决任务的成本降幅（解题率 91.9% → 92.8%，按 Opus 5 价格折算约 69%），并非算力成本；典型负载降幅为 40%。所谓"架构"是面向开发者的常驻 Agent 系统设计指南，而非模型内部架构
