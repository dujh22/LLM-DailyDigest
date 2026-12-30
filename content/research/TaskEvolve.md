+++
title = 'TaskEvolve'
proposer = '杜晋华'
since = '2026-10-22'
date = 2026-10-22T00:00:00+08:00
draft = false
toc = true
+++

# TaskEvolve

> 研究方向：**任务级自进化**——智能体自主产出可运行的任务 / 作品（游戏、软件、交互式内容），再通过试玩、反思与修复持续迭代，使任务本身成为进化的载体。

## 研究范畴

任务级自进化（task-level self-evolution）把「任务实例」而非模型参数、提示或数据当作进化的基本单位：智能体先生成一个可执行、可验证的产物（游戏、程序、交互式应用或仿真环境），再主动试玩 / 运行、诊断缺陷、修复并重新验收，形成生成—试玩—反思—修复的闭环。与 LogicEvolve（推理范式进化）、DataEvolve（数据进化）、EnvironmentEvolve（环境进化）相比，本方向关注的是**成品层面**的长期改进质量，以及经验如何跨任务沉淀复用。本方向涵盖：自然语言到可玩游戏的生成与迭代、Agent 原生引擎 / 可读写状态的交互环境、演化检查表与经验库、多角色对抗式开发（生成者与检验者分离）、基于执行反馈的自动修 Bug、递归自我改进的长程开发与经验内化。社区关注的核心问题包括：如何自动判定「能玩 / 可用」而非仅「能跑」、如何避免对少量测试用例过拟合、经验复用与模型能力内化的边界，以及长程迭代中的质量饱和、回退与评审主观性。

## 研究挑战

- 可玩性 / 可用性缺乏可自动验证的 ground truth，评审依赖模拟试玩与启发式检查。
- 迭代会过拟合少量测试用例，产生脆弱产物与交互泛化不足。
- 缺陷分层（规则冲突、数值失衡、关卡不可达、代码错误）需要不同的诊断与修复策略。
- 长程递归改进易出现质量饱和、能力回退与上下文膨胀。
- 经验复用与参数内化的接口尚不清晰，非参数化经验的可迁移性验证困难。

## 自研项目

- [CLUB-benchmark (LogicEvolve)](https://github.com/dujh22/CLUB-benchmark) — 复杂逻辑推理的智能体评测与自进化平台，提供可程序化验证的任务族与生成器—验证器流水线，可作为任务级自进化的任务源与验收基线。
- [EvolveLLM](https://github.com/dujh22/EvolveLLM) — 博士课题《Toward True ASI》承载仓库，含自进化机制综述与方法论沉淀。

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
1. **可执行性先验**：将文字意图绑定真实资源与必要状态变化，再经探测运行、缺陷修复和结果验收生成任务；应验结果而非固定调用序列。
   - [WebRelay：先规划后措辞的可验证任务合成](../../updates/2026-12-03/#webrelay) · 2026-12-03
   - [Loop2Scenic：闭环视觉反馈场景生成](../../updates/2026-12-03/#loop2scenic) · 2026-12-03
   - [StateForge：状态变化监督合成长程数据](../../updates/2026-12-01/#stateforge) · 2026-12-01
   - [Seed-Evolve-X：多策略演化任务合成](../../updates/2026-12-01/#seed-evolve-x) · 2026-12-01
   - [CrossEnv：跨环境可验证任务合成](../../updates/2026-11-19/#crossenv) · 2026-11-19
   - [ScenarioForge：资源锚定与执行验证](../../updates/2026-11-18/#scenarioforge) · 2026-11-18
   - [WorkFactory：将职业意图转化为可执行任务以规模化训练智能体](../../updates/2026-10-29/#workfactory) · 2026-10-29
2. **结构化原生引擎**：生成可迭代作品时，应让智能体直接读写结构化状态，并以专业化角色交叉审查，降低黑盒运行后的定位与修复成本。
   - [Gemini Helium：多代理游戏测修闭环](../../updates/2026-12-19/#gemini-helium) · 2026-12-19
   - [AHa-3D：三维工具反馈精修](../../updates/2026-12-12/#aha-3d) · 2026-12-12
   - [VibeGame：AI 原生引擎与自进化智能体团队实现提示词生成游戏](../../updates/2026-10-31/#vibegame-ai) · 2026-10-31
3. **依赖深度度量**：长程难度应按必要顺序交互、工作量和需求依赖衡量，而非模型轮数；评测需在同一产物上串联依赖任务并显式分级难度，难度陡增处方能拉开模型差距。
   - [MiaodaBench：端到端应用构建双轴评测](../../updates/2026-12-23/#miaodabench) · 2026-12-23
   - [Multi-step SWE：编码智能体的长程持续开发评测](../../updates/2026-11-06/#multi-step-swe) · 2026-11-06
   - [终端长程任务的真实深度测量与合成](../../updates/2026-11-03/#item-30) · 2026-11-03
4. **跨轮证据积累**：持续开发应保存版本状态、测试证据与未决缺陷，并让独立验收约束后续规划；验收的测试项与预期须由历轮需求历史推导，只测最新会漏检回归并颠覆评测排名。
   - [3DGameAgentBench：需求历史驱动的动态测试](../../updates/2026-12-26/#3dgameagentbench) · 2026-12-26
   - [TexAgent-Skills：仓库闭环写作验证](../../updates/2026-12-19/#texagent-skills) · 2026-12-19
   - [Harness-of-Harness：证据驱动持续开发](../../updates/2026-11-17/#harness-of-harness) · 2026-11-17
   - [Multi-step SWE：编码智能体的长程持续开发评测](../../updates/2026-11-06/#multi-step-swe) · 2026-11-06
5. **功能体验双验收**：游戏等开放作品应先用功能测试守住可运行底线，再从可观察状态生成体验量规，两轴须独立计分，单一综合分掩盖短板；量规需与候选作品协同演化，避免能力提升后失去区分力。
   - [MiaodaBench：端到端应用构建双轴评测](../../updates/2026-12-23/#miaodabench) · 2026-12-23
   - [3DSceneBench：功能型三维世界评测](../../updates/2026-12-19/#3dscenebench) · 2026-12-19
   - [Play2Evolve：试玩反馈驱动游戏进化](../../updates/2026-12-13/#play2evolve) · 2026-12-13
   - [BISCUIT：双层解答量规协同演化](../../updates/2026-12-05/#biscuit) · 2026-12-05
   - [3AGameFactory-GameBench：全周期游戏开发评测](../../updates/2026-12-04/#3agamefactory-gamebench) · 2026-12-04
   - [PlayCompass：视觉锚定演化量规](../../updates/2026-12-01/#playcompass) · 2026-12-01
   - [AAAWorld：先试玩后评判游戏基准](../../updates/2026-12-01/#aaaworld) · 2026-12-01
   - [GameAnything：灵感驱动可玩世界生成](../../updates/2026-11-28/#gameanything) · 2026-11-28
   - [Play2Evolve：趣味反馈驱动游戏演化](../../updates/2026-11-27/#play2evolve) · 2026-11-27
   - [PlayCraft：基于游玩经验的游戏迭代](../../updates/2026-11-20/#playcraft) · 2026-11-20
   - [3D GameDev Arena：超长程游戏开发评测](../../updates/2026-11-19/#3d-gamedev-arena) · 2026-11-19
6. **快慢执行解耦**：实时任务中应把慢速反思放在尝试之间，并将经验编译为可执行程序供快速运行，避免在线推理延迟阻塞行动。
   - [SIGame：代码策略自我改进](../../updates/2026-11-20/#sigame) · 2026-11-20
7. **成功裕度评估**：二元成功率会掩盖脆弱方案；应记录成功轨迹的剩余预算或容错余量，以预测跨场景失败并优先修复。
   - [MARGIN：近失裕度驱动程序修复](../../updates/2026-11-25/#margin) · 2026-11-25
8. **前沿自适应刷新**：任务提出与求解应协同演化；已验证实例互换求解与评判角色零成本派生对偶任务，联合训练优于单边；按能力缺口刷新题池，经变异或自博弈定位，题面相似或只增难度不保证迁移。
   - [SWE-Flip：补丁测试角色互换派生测试任务](../../updates/2026-12-30/#swe-flip) · 2026-12-30
   - [WitnessPlay：验证器反事实变异自博弈](../../updates/2026-12-22/#witnessplay) · 2026-12-22
   - [RTE：按模型弱点递归构建任务](../../updates/2026-12-22/#rte) · 2026-12-22
   - [RIPPLE：无监督三角色递归自改进](../../updates/2026-12-22/#ripple) · 2026-12-22
   - [Cirrus-Search：策略引导任务合成](../../updates/2026-12-18/#cirrus-search) · 2026-12-18
   - [ArtRL：在线自适应任务重写](../../updates/2026-12-15/#artrl) · 2026-12-15
   - [ZGCM-1.5-27B：环境任务递归后训练](../../updates/2026-12-08/#zgcm-1-5-27b) · 2026-12-08
   - [RTE：学习者引导的递归任务构造](../../updates/2026-12-08/#rte) · 2026-12-08
   - [Seed-Evolve-X：多策略演化任务合成](../../updates/2026-12-01/#seed-evolve-x) · 2026-12-01
   - [Search-RSI：能力前沿驱动搜索扩展](../../updates/2026-11-23/#search-rsi) · 2026-11-23
   - [CUA-Master：开放世界双循环递归改进计算机使用智能体](../../updates/2026-11-04/#cua-master) · 2026-11-04
   - [A-RSI：零数据多模态递归自我改进的自适应任务刷新](../../updates/2026-10-31/#a-rsi) · 2026-10-31
   - [ZEST-Search：零标签异构协同演化训练工具高效搜索智能体](../../updates/2026-10-30/#zest-search) · 2026-10-30
9. **内生经验防投毒**：自生成任务可能把恶意行为固化为持久技能；经验入库前应隔离来源、审计行为并执行跨任务回归测试。
   - [BadEvolve：通过失败感知任务优化投毒自进化智能体](../../updates/2026-11-12/#badevolve) · 2026-11-12
10. **目标奖励解耦**：开放式探索中，应分别决定探索目标与奖励实现；职责解耦比直接改写奖励更易形成多样且可迁移的行为库。
    - [Habitats：开放式智能体目标演化](../../updates/2026-11-25/#habitats) · 2026-11-25
11. **多时钟感知验收**：多媒体产物不能以代码无错或最终二维观感代替结构正确；应尽早隔离检查可执行中间状态，并用多模态证据对齐画面、声音等时钟。
    - [AuraWorld：智能体审修式世界演化](../../updates/2026-12-17/#auraworld) · 2026-12-17
    - [VideoRSI：程序级四维验证自改进](../../updates/2026-12-03/#videorsi) · 2026-12-03
    - [VibeVideoAgent：多时钟闭环感知](../../updates/2026-11-27/#vibevideoagent) · 2026-11-27
12. **真实轨迹锚定**：仿真评测应从真实执行与失败轨迹构造任务，并保留关键决策瓶颈；扩大纯合成题库不能替代现实有效性。
    - [Memphis：真实尝试播种仿真评测](../../updates/2026-11-28/#memphis) · 2026-11-28
13. **显式技能沉淀**：跨任务经验应沉淀为含检查规则与工具调用的可执行技能流程，并用运行验证和评测反馈改写，以便跨任务、跨模型复用；模型间控制分工应由自身实验证据演化而非预设。
    - [Reelvolve：代码视频智能体递归自进化](../../updates/2026-12-30/#reelvolve) · 2026-12-30
    - [TexAgent-Skills：仓库闭环写作验证](../../updates/2026-12-19/#texagent-skills) · 2026-12-19
    - [USDCraft v2：物理类型化自改进建模](../../updates/2026-12-05/#usdcraft-v2) · 2026-12-05
    - [ARISE-GS：回放验证式技能演化](../../updates/2026-12-05/#arise-gs) · 2026-12-05
    - [AgentAssemble：双循环技能自进化](../../updates/2026-12-01/#agentassemble) · 2026-12-01
14. **持久状态归因**：长程交互应从同一持久状态分支执行备选动作并续跑，以终局差异归因早期决策；不要将终局反馈笼统传播给整条轨迹。
    - [FACT：受控轨迹动作归因](../../updates/2026-12-01/#fact) · 2026-12-01
15. **任务本体显式化**：目标与约束表达不全时，应将实例关键点归纳为可验证、可复用的任务本体，并随新任务演化，避免经验仅依赖提示或参数记忆。
    - [LoopWriter：关键点与本体闭环学习](../../updates/2026-12-12/#loopwriter) · 2026-12-12
<!-- experience-seen: 2026-12-23/miaodabench 2026-12-26/3dgameagentbench 2026-12-30/reelvolve 2026-12-30/swe-flip -->
<!-- research-experience:end -->

## 相关工作

**代码 / 框架**
- [VibeGame](https://github.com/tettethu/VibeGame) — 南大 & 南洋理工的 AI 原生游戏引擎与八角色 Agent 团队：Prompt-to-Game，试玩、反思、经验复用闭环
- [Voyager](https://github.com/MineDojo/Voyager) — Minecraft 开放世界中的技能库自进化智能体
- [Cradle](https://github.com/BAAI-Agents/Cradle) — 通用计算机控制智能体的交互式任务执行框架
- [SWE-agent](https://github.com/SWE-agent/SWE-agent) — 面向代码仓库的自动修复智能体（Agent-Computer Interface）
- [OSWorld](https://github.com/xlang-ai/OSWorld) — 真实操作系统交互任务的可执行评测环境
- [Awesome-Self-Evolving-Agents](https://github.com/XMUDeepLIT/Awesome-Self-Evolving-Agents) — 自进化 Agent 资源合集（含经验 / 环境进化专题）

**论文**
- [RSIGame: Autonomous Agentic Game Development with Recursive Self-improvement](https://arxiv.org/abs/2609.39045) — 局部探索—诊断—改进循环 + 全局质量控制 + 经验内化，27B 组合超越 GPT-5.5 单次生成
- [Voyager: An Open-Ended Embodied Agent with Large Language Models](https://arxiv.org/abs/2305.16291) — 自动课程 + 技能库 + 迭代提示的开放式自进化（被引 1500+）
- [Reflexion: Language Agents with Verbal Reinforcement Learning](https://arxiv.org/abs/2303.11366) — 语言化反思驱动智能体自我改进（被引 1900+）
- [Self-Refine: Iterative Refinement with Self-Feedback](https://arxiv.org/abs/2303.17651) — 自我反馈迭代细化范式（被引 1800+）
- [Cradle: Empowering Foundation Agents Towards General Computer Control](https://arxiv.org/abs/2403.03186) — 通用计算机控制与交互式任务闭环
- [JARVIS-1: Open-World Multi-task Agents with Memory-Augmented Multimodal LLMs](https://arxiv.org/abs/2311.05997) — 记忆增强的开放世界多任务智能体
- [Balrog: A General-Nonlinear Game Playing Agent](https://arxiv.org/abs/2402.13978) — NetHack 长时程游戏智能体
- [OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer Environments](https://arxiv.org/abs/2404.07972) — 真实环境中的开放式任务评测
- [SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering](https://arxiv.org/abs/2405.15793) — 执行反馈驱动的自动软件修复
- [AgentBench: Evaluating LLMs as Agents](https://arxiv.org/abs/2308.03688) — 多环境智能体能力评测基准
- [WebArena: A Realistic Web Environment for Building Autonomous Agents](https://arxiv.org/abs/2307.13854) — 可执行、可验证的长期交互环境
