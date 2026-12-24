+++
title = 'AgentEvolve'
proposer = '杜晋华'
since = '2026-10-18'
date = 2026-10-18T00:00:00+08:00
draft = false
toc = true
+++

# AgentEvolve

> 研究方向：**Agent 推理时自进化**——不改参数，Agent 在部署后通过反思、技能库、工作流记忆与上下文演化持续变强。

## 研究范畴

Agent 推理时自进化（inference-time / deployment-time agent self-evolution）研究 Agent 在参数冻结的前提下如何随经验持续改进：把失败反思写回记忆（Reflexion）、把成功轨迹沉淀为可复用技能与工作流（Voyager 技能库、SkillWeaver、Agent Workflow Memory）、按需自造工具与 MCP 能力（Alita）、把经验以"演化中的上下文 / 作弊表"形式积累（Dynamic Cheatsheet、Agentic Context Engineering），乃至以免训练方式实现 GRPO 式的经验学习（Training-Free GRPO）。本方向涵盖：Agent 认知架构（CoALA）、经验记忆与检索、技能发现 / 验证 / 精炼闭环、自动工具构造、上下文与提示的在线演化、多 Agent 间的经验共享，以及推理时自进化与训练时自进化的互补与衔接。社区关注的核心问题包括：经验积累是否会带来"上下文坍缩"与噩梦式膨胀、自我反思信号的可靠性、技能库的泛化与过时淘汰机制、以及如何在不更新参数的情况下保证改进可持续并最终反哺训练。

## 研究挑战

- 经验记忆的膨胀、噪声与检索精度之间的张力（上下文坍缩）。
- 自我反思与自评信号不可靠，错误经验被固化。
- 技能 / 工作流的泛化与过时：何时复用、何时淘汰。
- 推理时自进化缺乏统一评测，难以与训练侧方法公平比较。
- 推理时改进如何回流到参数（经验 → 数据 → 训练）的衔接。

## 自研项目

- [EvolveLLM](https://github.com/dujh22/EvolveLLM) — 博士课题《Toward True ASI》承载仓库，推理时自进化（反思 / 记忆 / 技能）是自进化机制综述的重要分支。
- [Awesome-RSI](https://github.com/dujh22/Awesome-RSI) — 递归自我改进资源清单，收录自改进 Agent 相关工作。
- [CLUB-benchmark (LogicEvolve)](https://github.com/dujh22/CLUB-benchmark) — 复杂逻辑推理智能体评测与自进化平台，可用于检验 Agent 推理时自进化的效果。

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
1. **持续学习多维评测**：连续任务流应分开评估知识更新、能力形成与静默环境漂移，并测有效边界、可塑性、稳定性、遗忘、故障诊修及未见迁移；持久状态提效不等于可追溯泛化，统一评测下多数自改进方法分布外呈负迁移。
   - [FlashRSI：快照式统一RSI实验平台](../../updates/2026-12-23/#flashrsi-rsi) · 2026-12-23
   - [在岗学习评测：小模型工具学习潜力](../../updates/2026-12-18/#item-36) · 2026-12-18
   - [RSI-Drift：静默漂移下的演化评测](../../updates/2026-12-15/#rsi-drift) · 2026-12-15
   - [FDABench2：数据空间学习评测](../../updates/2026-12-12/#fdabench2) · 2026-12-12
   - [Robot Daily Exam：跨日自改进机器人评测](../../updates/2026-12-11/#robot-daily-exam) · 2026-12-11
   - [EmbRSI-Bench：预算化具身递归自改进](../../updates/2026-12-08/#embrsi-bench) · 2026-12-08
   - [DejaVuBench：超长程经验学习评测](../../updates/2026-12-08/#dejavubench) · 2026-12-08
   - [CounterPlay：反事实游戏适应评测](../../updates/2026-12-05/#counterplay) · 2026-12-05
   - [Context2Agent Bench：动态业务上下文适应评测](../../updates/2026-12-01/#context2agent-bench) · 2026-12-01
   - [软提示技能的组合兼容与保持](../../updates/2026-11-26/#item-39) · 2026-11-26
   - [IRTIQA：自进化跨语言迁移评测](../../updates/2026-11-26/#irtiqa) · 2026-11-26
   - [EvoLink-Bench：长程依赖任务流评测](../../updates/2026-11-26/#evolink-bench) · 2026-11-26
   - [AutoRLBench：真实RL故障诊修评测](../../updates/2026-11-26/#autorlbench-rl) · 2026-11-26
   - [Detection Gap：自改进智能体失效盲区](../../updates/2026-11-25/#detection-gap) · 2026-11-25
   - [CoEvoBench：模型与脚手架协同演化](../../updates/2026-11-23/#coevobench) · 2026-11-23
   - [AstronautBench：三视角自改进评测](../../updates/2026-11-23/#astronautbench) · 2026-11-23
   - [Singularity-Bench：智能体能否自主构建智能体？](../../updates/2026-11-14/#singularity-bench) · 2026-11-14
   - [NIBench：神经影像智能体执行、技能演化与科学判断基准](../../updates/2026-11-14/#nibench) · 2026-11-14
   - [RSI 持续进步评测：从 RSIBench-Data 到 S³Gym](../../updates/2026-11-13/#rsi-rsibench-data-s-gym) · 2026-11-13
   - [RSI-PDEbench：偏微分方程求解智能体递归自我改进基准](../../updates/2026-11-13/#rsi-pdebench) · 2026-11-13
   - [冻结权重智能体从失败轨迹中自我改进的价值与局限](../../updates/2026-11-12/#item-134) · 2026-11-12
   - [Flex-RSI：前沿智能体递归自我改进评测基准](../../updates/2026-11-12/#flex-rsi) · 2026-11-12
   - [Continual-ARC：衡量智能体终身技能习得](../../updates/2026-11-12/#continual-arc) · 2026-11-12
   - [表面之下：智能体演化中被忽视的可靠性、成本与迁移问题](../../updates/2026-11-08/#item-41) · 2026-11-08
   - [SelfImprove-Bench：自改进智能体泛化能力评测](../../updates/2026-11-06/#selfimprove-bench) · 2026-11-06
   - [ReScopeBench：演化环境中的智能体经验生命周期评测](../../updates/2026-11-06/#rescopebench) · 2026-11-06
   - [从产物到能力：诊断自演化智能体的能力形成断点](../../updates/2026-11-06/#item-61) · 2026-11-06
   - [Continual AutoResearch：智能体能否跨任务持续学习](../../updates/2026-11-06/#continual-autoresearch) · 2026-11-06
   - [DeepMind：自演化智能体能否持续学习？](../../updates/2026-10-29/#deepmind) · 2026-10-29
   - [CLE：LLM 智能体长时程持续学习与经验学习基准](../../updates/2026-10-29/#cle-llm) · 2026-10-29
2. **外部状态优先演化**：参数冻结时优先更新外部记忆与Harness，并限定编辑范围：统一评测下受限编辑常优于放开全harness改写，基础能力多已够用，多改反而覆盖其正确判断；在可验证任务上可比测试时训练更省算力且更易部署。有仿真环境时，可让智能体自主搭建脚手架并训练技能与感知组件；单次人类演示宜作缺失技能的可检索素材而非模仿轨迹，配仿真微练习与课程可超越演示；逐步撤除已验证脚手架亦可自生课程信号。
   - [R²Orch：技能撤除驱动的递归自我对弈](../../updates/2026-12-23/#r-orch) · 2026-12-23
   - [ICLR 2027 自进化趋势：296 篇论文六维拆解](../../updates/2026-12-23/#iclr-2027-296) · 2026-12-23
   - [FlashRSI：快照式统一RSI实验平台](../../updates/2026-12-23/#flashrsi-rsi) · 2026-12-23
   - [Reinforcement Learning for AI Agents with Frozen LLMs：不动权重的外围组件强化学习](../../updates/2026-12-22/#reinforcement-learning-for-ai-agents-wit) · 2026-12-22
   - [med-e1：递归自进化医疗插件库](../../updates/2026-12-22/#med-e1) · 2026-12-22
   - [Harness²：智能体自主搭建机器人操控脚手架](../../updates/2026-12-22/#harness) · 2026-12-22
   - [AALS-1T：单演示自主习得操作技能](../../updates/2026-12-22/#aals-1t) · 2026-12-22
   - [AlphaPoké：实战复盘式脚手架进化](../../updates/2026-12-19/#alphapok) · 2026-12-19
   - [WB-RSI：冻结权重的全身自进化](../../updates/2026-12-16/#wb-rsi) · 2026-12-16
   - [HarnessKG：知识超图记忆演化](../../updates/2026-12-15/#harnesskg) · 2026-12-15
   - [EnMem：显隐分离式直觉记忆](../../updates/2026-12-09/#enmem) · 2026-12-09
   - [SteeringRSI：可复用转向技能进化](../../updates/2026-12-08/#steeringrsi) · 2026-12-08
   - [Agentic Geometric Perception：按样本搜索推理程序](../../updates/2026-12-05/#agentic-geometric-perception) · 2026-12-05
   - [RecurNav：递归演化时空记忆](../../updates/2026-12-01/#recurnav) · 2026-12-01
   - [PREP：四轨迹反馈式控制](../../updates/2026-12-01/#prep) · 2026-12-01
   - [CytoCoScientist：任务内递归自我改进](../../updates/2026-12-01/#cytocoscientist) · 2026-12-01
   - [AgentAssemble：双循环技能自进化](../../updates/2026-12-01/#agentassemble) · 2026-12-01
   - [Motubrain 2.0：世界动作模型协同编排](../../updates/2026-11-28/#motubrain-2-0) · 2026-11-28
   - [SpatialCraft：经验技能双流自进化](../../updates/2026-11-25/#spatialcraft) · 2026-11-25
   - [Harness2：跨任务框架优化经验库](../../updates/2026-11-25/#harness2) · 2026-11-25
   - [Embodied-Harness：经验驱动脚手架自改进](../../updates/2026-11-23/#embodied-harness) · 2026-11-23
   - [自主自学习：智能体自建改进算法](../../updates/2026-11-19/#item-48) · 2026-11-19
   - [MIGRO：跨模型可移植的解耦长期记忆系统](../../updates/2026-11-13/#migro) · 2026-11-13
   - [WICL：面向智能体机器人操作的世界上下文学习](../../updates/2026-11-12/#wicl) · 2026-11-12
   - [SimplEvo：通过文本记忆演化提升具身智能体](../../updates/2026-11-12/#simplevo) · 2026-11-12
   - [GEAR：Scikit-learn 式模块化 RSI 框架推动 Agent 持续进化](../../updates/2026-11-12/#gear-scikit-learn-rsi-agent) · 2026-11-12
   - [VISTA：机器人通过自编程实现不动权重的具身自进化](../../updates/2026-11-08/#vista) · 2026-11-08
   - [具身双脑协同：让机器人跨任务复用经验](../../updates/2026-11-08/#item-19) · 2026-11-08
   - [Evolver：将智能体探索转化为持续演化能力](../../updates/2026-11-08/#evolver) · 2026-11-08
   - [Meta²：为长程智能体在线脚手架演化预计算可复用知识](../../updates/2026-11-06/#meta) · 2026-11-06
   - [VERSE：面向智能体 Harness 的可验证自进化优化器](../../updates/2026-11-05/#verse-harness) · 2026-11-05
   - [Reglos：递归自我改进的自演化个人记忆智能体](../../updates/2026-11-05/#reglos) · 2026-11-05
   - [CMU开源Hermit：统一Harness层RSI与持续学习框架](../../updates/2026-10-30/#cmu-hermit-harness-rsi) · 2026-10-30
   - [TTME：测试时记忆演化以更低成本助力科学发现](../../updates/2026-10-29/#ttme) · 2026-10-29
3. **经验验真再入库**：经验入库须经执行、溯源、留出证伪、对照与反复核验，且同验有效性、局部性与泛化性，均值提升不足为永久保留之据；失败轨迹可拆出已验证局部成功，用反事实区分假设缺陷与执行干扰。资产与假设分层存放，按后续效用分配信用并保留版本。
   - [EGM：证据门控式记忆更新](../../updates/2026-12-22/#egm) · 2026-12-22
   - [CLS-RSI：快慢双速自改进更新](../../updates/2026-12-22/#cls-rsi) · 2026-12-22
   - [EviMem：跨患者证据治理记忆](../../updates/2026-12-18/#evimem) · 2026-12-18
   - [EDL：证据驱动发现闭环](../../updates/2026-12-17/#edl) · 2026-12-17
   - [Self-Shot：自生示范式上下文学习](../../updates/2026-12-16/#self-shot) · 2026-12-16
   - [SARA：反事实假设修复](../../updates/2026-12-16/#sara) · 2026-12-16
   - [QwenPaw-Data 2.0：受审经验驱动企业分析](../../updates/2026-12-16/#qwenpaw-data-2-0) · 2026-12-16
   - [WorkMem：证据溯源式工作区记忆](../../updates/2026-12-15/#workmem) · 2026-12-15
   - [VEL：可验证经验学习](../../updates/2026-12-15/#vel) · 2026-12-15
   - [ExperienceCompiler：可验证实例驱动经验编译](../../updates/2026-12-15/#experiencecompiler) · 2026-12-15
   - [DxSkill：反馈驱动临床技能演化](../../updates/2026-12-15/#dxskill) · 2026-12-15
   - [ADMIT：证据门控记忆准入](../../updates/2026-12-15/#admit) · 2026-12-15
   - [RSIGames-Play：回执驱动跨局学习](../../updates/2026-12-12/#rsigames-play) · 2026-12-12
   - [CAAD-TCER：成本感知诊断与可信经验复用](../../updates/2026-12-12/#caad-tcer) · 2026-12-12
   - [Graph-grounded LLM Agent：图谱锚定测试台自进化](../../updates/2026-12-10/#graph-grounded-llm-agent) · 2026-12-10
   - [DEC-MEM：反事实去混淆记忆](../../updates/2026-12-10/#dec-mem) · 2026-12-10
   - [SkillOpt-GDP：无参考技能自进化](../../updates/2026-12-09/#skillopt-gdp) · 2026-12-09
   - [Forth-and-Back：反向失败归因](../../updates/2026-12-09/#forth-and-back) · 2026-12-09
   - [EvoSkillQA：回归门控技能演化](../../updates/2026-12-09/#evoskillqa) · 2026-12-09
   - [Stencil：认证式冲突跨题迁移](../../updates/2026-12-08/#stencil) · 2026-12-08
   - [S-Code：验证经验与共享技能](../../updates/2026-12-08/#s-code) · 2026-12-08
   - [EvoRepair：跨漏洞经验复用](../../updates/2026-12-08/#evorepair) · 2026-12-08
   - [EBM：证据驱动的信念演化](../../updates/2026-12-08/#ebm) · 2026-12-08
   - [StageGate-RSI：阶段解耦归因与统计门控](../../updates/2026-12-05/#stagegate-rsi) · 2026-12-05
   - [PandaProbe：验证式规则自修订](../../updates/2026-12-05/#pandaprobe) · 2026-12-05
   - [NoteTaker：后效奖励驱动记忆更新](../../updates/2026-12-05/#notetaker) · 2026-12-05
   - [ESTA-Mem：轨迹编译式可审计记忆](../../updates/2026-12-05/#esta-mem) · 2026-12-05
   - [ARISE-GS：回放验证式技能演化](../../updates/2026-12-05/#arise-gs) · 2026-12-05
   - [ReBranch：回溯分支式自进化](../../updates/2026-12-03/#rebranch) · 2026-12-03
   - [MOV-Evol：成熟编排式程序记忆演化](../../updates/2026-12-03/#mov-evol) · 2026-12-03
   - [GigaEvo-Robotics：失败轨迹炼成可复用技能](../../updates/2026-12-03/#gigaevo-robotics) · 2026-12-03
   - [RecurNav：递归演化时空记忆](../../updates/2026-12-01/#recurnav) · 2026-12-01
   - [记忆演化循环：三类增益流失诊断](../../updates/2026-12-01/#item-88) · 2026-12-01
   - [技能注册认证：抗重投可验证准入](../../updates/2026-12-01/#item-80) · 2026-12-01
   - [CytoCoScientist：任务内递归自我改进](../../updates/2026-12-01/#cytocoscientist) · 2026-12-01
   - [BECOS：溯源式会话证据记忆](../../updates/2026-12-01/#becos) · 2026-12-01
   - [FINDER：分阶段诊断修复经验](../../updates/2026-11-30/#finder) · 2026-11-30
   - [SIM：经验记忆驱动持续改进](../../updates/2026-11-26/#sim) · 2026-11-26
   - [SED：单次注入毒化安全策略](../../updates/2026-11-26/#sed) · 2026-11-26
   - [Leto：效用导向智能体记忆](../../updates/2026-11-26/#leto) · 2026-11-26
   - [EGSE：证据溯源式技能演化](../../updates/2026-11-26/#egse) · 2026-11-26
   - [ReHarness：结果驱动的经验反向修正](../../updates/2026-11-25/#reharness) · 2026-11-25
   - [Notary门控回顾环：规则准入效用验证](../../updates/2026-11-25/#notary) · 2026-11-25
   - [ExpGuard：经验风险预测与在线修复](../../updates/2026-11-25/#expguard) · 2026-11-25
   - [DoppelVet：对照式更新安全验证](../../updates/2026-11-25/#doppelvet) · 2026-11-25
   - [ZhuLong-SE：执行轨迹驱动自进化](../../updates/2026-11-23/#zhulong-se) · 2026-11-23
   - [DriftGuard：因果归因式记忆漂移检测](../../updates/2026-11-20/#driftguard) · 2026-11-20
   - [SCAFFOLD：担保保持式证据迁移](../../updates/2026-11-19/#scaffold) · 2026-11-19
   - [ARISE：留出验证式记忆演化](../../updates/2026-11-19/#arise) · 2026-11-19
   - [StaleBench：隔离陈旧检索并量化修复成本](../../updates/2026-11-17/#stalebench) · 2026-11-17
   - [ReHarness：反向修订式持续学习](../../updates/2026-11-17/#reharness) · 2026-11-17
   - [Matrix with Steps：外部验真式双层记忆](../../updates/2026-11-17/#matrix-with-steps) · 2026-11-17
   - [AdMem：期望对齐的程序记忆](../../updates/2026-11-17/#admem) · 2026-11-17
   - [RSI综述：四组件七步自进化框架](../../updates/2026-11-16/#rsi) · 2026-11-16
   - [自主智能体自生成更新的证据治理采纳框架 EGE](../../updates/2026-11-14/#ege) · 2026-11-14
   - [WikiTrace：证据关联记忆减少智能体性能退化](../../updates/2026-11-12/#wikitrace) · 2026-11-12
   - [TRUST：具备统计保证的可信递归自我改进](../../updates/2026-11-12/#trust) · 2026-11-12
   - [SoMem：LLM 智能体自主组织持久记忆](../../updates/2026-11-12/#somem-llm) · 2026-11-12
   - [openJiuwen发布TTSE双轨经验学习框架](../../updates/2026-11-12/#openjiuwen-ttse) · 2026-11-12
   - [LiveAsset：从纠正性交互学习意图资产以控制智能体运行](../../updates/2026-11-12/#liveasset) · 2026-11-12
   - [反馈投毒如何形成文本技能后门](../../updates/2026-11-12/#item-195) · 2026-11-12
   - [何时应让智能体记忆？基于证伪门控的自进化框架 FGSE](../../updates/2026-11-12/#fgse) · 2026-11-12
   - [BadEvolve：通过失败感知任务优化投毒自进化智能体](../../updates/2026-11-12/#badevolve) · 2026-11-12
   - [WASP-Mem：智能体自主组织过程记忆，人类专注失败诊断](../../updates/2026-11-06/#wasp-mem) · 2026-11-06
   - [EvoML：验证门控的自进化机器学习流水线合成](../../updates/2026-11-06/#evoml) · 2026-11-06
   - [CARE：面向生产客服智能体的证据驱动递归自我改进](../../updates/2026-11-06/#care) · 2026-11-06
   - [EvoGuard：缓解在线技能演化中的性能退化](../../updates/2026-11-05/#evoguard) · 2026-11-05
   - [ProactMem：面向事件驱动 LLM 智能体的主动记忆](../../updates/2026-10-29/#proactmem-llm) · 2026-10-29
   - [GEPA-Curator：面向自改进智能体的经验策展学习](../../updates/2026-10-29/#gepa-curator) · 2026-10-29
4. **经验需要结构化**：将经验表示为带来源与权威标签的明示规则、任务状态、动作前置条件与效果及失败约束，比案例或自由文本更利于稳定采纳、跨任务复用和组合。
   - [ICSL：原始轨迹提炼技能库](../../updates/2026-12-17/#icsl) · 2026-12-17
   - [DiME：原则蒸馏式记忆演化](../../updates/2026-12-17/#dime) · 2026-12-17
   - [BoRSI：类脑记忆巩固式递归改进](../../updates/2026-12-17/#borsi) · 2026-12-17
   - [AutoKT：组合优化知识迁移](../../updates/2026-12-16/#autokt) · 2026-12-16
   - [HarnessKG：知识超图记忆演化](../../updates/2026-12-15/#harnesskg) · 2026-12-15
   - [RoMem：角色归属式协作记忆](../../updates/2026-12-12/#romem) · 2026-12-12
   - [LoopWriter：关键点与本体闭环学习](../../updates/2026-12-12/#loopwriter) · 2026-12-12
   - [ExperienceReaderBench：经验规则应用诊断](../../updates/2026-12-11/#experiencereaderbench) · 2026-12-11
   - [Graph-grounded LLM Agent：图谱锚定测试台自进化](../../updates/2026-12-10/#graph-grounded-llm-agent) · 2026-12-10
   - [PAIRS：配对动作因果适应](../../updates/2026-12-09/#pairs) · 2026-12-09
   - [EDGAR：经验图引导执行恢复](../../updates/2026-12-09/#edgar) · 2026-12-09
   - [Stencil：认证式冲突跨题迁移](../../updates/2026-12-08/#stencil) · 2026-12-08
   - [SnowBall：执行经验递归复用](../../updates/2026-12-08/#snowball) · 2026-12-08
   - [NoGo：冲突驱动式失败约束](../../updates/2026-12-08/#nogo) · 2026-12-08
   - [STRING：物理图式经验学习](../../updates/2026-12-01/#string) · 2026-12-01
   - [SoPivot：分支未来驱动社交策略发现](../../updates/2026-12-01/#sopivot) · 2026-12-01
   - [SkillACE：自适应错误分类技能演化](../../updates/2026-12-01/#skillace) · 2026-12-01
   - [G-Skill：图驱动技能演化](../../updates/2026-12-01/#g-skill) · 2026-12-01
   - [MetaSkill：可复用方法驱动技能编排](../../updates/2026-11-28/#metaskill) · 2026-11-28
   - [MXI-MemICL：自检索交互记忆](../../updates/2026-11-25/#mxi-memicl) · 2026-11-25
   - [MMMem：任务感知多模态经验固化](../../updates/2026-11-25/#mmmem) · 2026-11-25
   - [LCE：失败模式多样性诊断](../../updates/2026-11-25/#lce) · 2026-11-25
   - [AutoSECO：可迁移求解技能演化](../../updates/2026-11-25/#autoseco) · 2026-11-25
   - [Engram：异构调优的多阶段记忆](../../updates/2026-11-24/#engram) · 2026-11-24
   - [BRIDGE：极简检索记忆](../../updates/2026-11-18/#bridge) · 2026-11-18
   - [SIM：自改进记忆支持持续递归优化](../../updates/2026-11-17/#sim) · 2026-11-17
   - [Matrix with Steps：外部验真式双层记忆](../../updates/2026-11-17/#matrix-with-steps) · 2026-11-17
   - [HyperSkill：基于超图技能库演化的免训练全模态 GRPO](../../updates/2026-11-13/#hyperskill-grpo) · 2026-11-13
   - [SMO：将自然语言技能编译为可复用状态-操作-结果图](../../updates/2026-11-12/#smo) · 2026-11-12
   - [Sage-Taiyi：面向科学发现的元认知架构](../../updates/2026-11-12/#sage-taiyi) · 2026-11-12
   - [openJiuwen发布TTSE双轨经验学习框架](../../updates/2026-11-12/#openjiuwen-ttse) · 2026-11-12
   - [Evolver：将智能体探索转化为持续演化能力](../../updates/2026-11-08/#evolver) · 2026-11-08
   - [MDSKILL：多视图蒸馏实现技能记忆内化与智能体自进化](../../updates/2026-11-06/#mdskill) · 2026-11-06
   - [HTCE：受同胚启发的跨场景导航经验规范化与复用](../../updates/2026-11-06/#htce) · 2026-11-06
   - [EvoMemState：面向个人智能体的演化记忆状态](../../updates/2026-11-06/#evomemstate) · 2026-11-06
   - [SwarmRSI：共享失败经验驱动科研智能体群递归自我改进](../../updates/2026-11-05/#swarmrsi) · 2026-11-05
   - [SPAR：多轮 B2B 销售智能体的经验驱动策略演化](../../updates/2026-11-03/#spar-b2b) · 2026-11-03
   - [MEMIG：面向抗体优化的自演化结构化记忆](../../updates/2026-11-02/#memig) · 2026-11-02
   - [CausGround：基于因果交互定位的自适应具身规划](../../updates/2026-10-30/#causground) · 2026-10-30
   - [TAM：以任务推进状态与监督增强 GUI 智能体能力](../../updates/2026-10-29/#tam-gui) · 2026-10-29
5. **按状态路由资源**：按任务、进度、环境信念、收益、伤害及接管边界路由记忆、模型与规划，允许拒用高相关高风险记忆；经验施加方式与强度须随执行状态自适应，变化稀疏时仅沿失败方向恢复不确定性。
   - [记忆改写致可见规则违反与防护](../../updates/2026-12-22/#item-56) · 2026-12-22
   - [AEB：自适应经验绑定](../../updates/2026-12-22/#aeb) · 2026-12-22
   - [VAM：决策价值式记忆筛选](../../updates/2026-12-19/#vam) · 2026-12-19
   - [MemDirector：实例条件记忆策略路由](../../updates/2026-12-19/#memdirector) · 2026-12-19
   - [VERGE-Mem：动作条件式记忆干预](../../updates/2026-12-18/#verge-mem) · 2026-12-18
   - [PRISM-DS：任务画像驱动技能检索](../../updates/2026-12-18/#prism-ds) · 2026-12-18
   - [T²-Cache：风险感知记忆干预](../../updates/2026-12-17/#t-cache) · 2026-12-17
   - [MSFC：效用感知上下文选择](../../updates/2026-12-16/#msfc) · 2026-12-16
   - [HabitController：亚线性不确定性唤醒](../../updates/2026-12-15/#habitcontroller) · 2026-12-15
   - [Endless-Harness：并行记忆与技能路由](../../updates/2026-12-15/#endless-harness) · 2026-12-15
   - [MoA：经验驱动的按需编排](../../updates/2026-12-12/#moa) · 2026-12-12
   - [HarnessWeaver：脚手架组合与模型路由](../../updates/2026-12-12/#harnessweaver) · 2026-12-12
   - [B-MEM：信念驱动技能适配](../../updates/2026-12-12/#b-mem) · 2026-12-12
   - [Trace Triage：失败轨迹恢复路由](../../updates/2026-12-09/#trace-triage) · 2026-12-09
   - [PIPA：画像推断式主动适配](../../updates/2026-12-09/#pipa) · 2026-12-09
   - [LLM Poker Agents：分层记忆与置信门控](../../updates/2026-12-09/#llm-poker-agents) · 2026-12-09
   - [gwskills：低成本Jev技能路由](../../updates/2026-12-09/#gwskills-jev) · 2026-12-09
   - [EDGAR：经验图引导执行恢复](../../updates/2026-12-09/#edgar) · 2026-12-09
   - [Claude Skills：三级按需加载省Token](../../updates/2026-12-09/#claude-skills-token) · 2026-12-09
   - [MemRx：探针感知的记忆路由](../../updates/2026-12-08/#memrx) · 2026-12-08
   - [Pass-Critic：阶段语义评判与双记忆](../../updates/2026-12-05/#pass-critic) · 2026-12-05
   - [TapMem：边界感知式流程路由](../../updates/2026-12-03/#tapmem) · 2026-12-03
   - [MOV-Evol：成熟编排式程序记忆演化](../../updates/2026-12-03/#mov-evol) · 2026-12-03
   - [智能体技能摄取与转化审计](../../updates/2026-12-03/#item-47) · 2026-12-03
   - [SQE：低置信查询选择性扩展](../../updates/2026-12-01/#sqe) · 2026-12-01
   - [Skill-Venus：按需技能检索](../../updates/2026-12-01/#skill-venus) · 2026-12-01
   - [LBLP：动作块贝尔曼线性规划](../../updates/2026-12-01/#lblp) · 2026-12-01
   - [HBT：边界感知技能组合](../../updates/2026-12-01/#hbt) · 2026-12-01
   - [Delegate or Pay：决策模型代理图导航](../../updates/2026-12-01/#delegate-or-pay) · 2026-12-01
   - [Bots：消息驱动的常驻智能体](../../updates/2026-12-01/#bots) · 2026-12-01
   - [BLaDe：贝叶斯计划引导决策](../../updates/2026-11-30/#blade) · 2026-11-30
   - [Boundary-Aware Policy Learning：策略交接边界塑形](../../updates/2026-11-28/#boundary-aware-policy-learning) · 2026-11-28
   - [PRECEPT：失误驱动的安全原则演化](../../updates/2026-11-26/#precept) · 2026-11-26
   - [MetaDecomp：程序记忆驱动自适应分解](../../updates/2026-11-26/#metadecomp) · 2026-11-26
   - [STUN-Bench：真未见工具路由评测](../../updates/2026-11-25/#stun-bench) · 2026-11-25
   - [STRIDE：策略战术分层技能披露](../../updates/2026-11-24/#stride) · 2026-11-24
   - [F³：形适融经验利用](../../updates/2026-11-20/#item-76) · 2026-11-20
   - [自蒸馏记忆：按模型能力调节记忆量](../../updates/2026-11-20/#item-34) · 2026-11-20
   - [ENA：物理索引式专家记忆](../../updates/2026-11-18/#ena) · 2026-11-18
   - [TokenEconomizer：仓库经验驱动降本](../../updates/2026-11-17/#tokeneconomizer) · 2026-11-17
   - [Skill Adapter：通用技能的个性化适配与在线路由](../../updates/2026-11-14/#skill-adapter) · 2026-11-14
   - [Synapse-Control：以轻量运行时控制激活智能体经验](../../updates/2026-11-12/#synapse-control) · 2026-11-12
   - [SCALE：小模型优先的概念抽象与 LLM 引导经验内化](../../updates/2026-11-12/#scale-llm) · 2026-11-12
   - [MIRIX-2.0：多智能体长期记忆系统](../../updates/2026-11-12/#mirix-2-0) · 2026-11-12
   - [LiveAsset：从纠正性交互学习意图资产以控制智能体运行](../../updates/2026-11-12/#liveasset) · 2026-11-12
   - [Decision Context：智能体持久化行为学习](../../updates/2026-11-12/#decision-context) · 2026-11-12
   - [AgentBaton：长程智能体任务中的高效模型接力](../../updates/2026-11-12/#agentbaton) · 2026-11-12
   - [ScienceCUA：科学软件智能体的资源转技能与执行引导技能演化](../../updates/2026-11-06/#sciencecua) · 2026-11-06
   - [主动式 LLM 智能体的前瞻记忆](../../updates/2026-11-06/#llm-2) · 2026-11-06
   - [OMCE：经验增强智能体的在线记忆演化与元控制](../../updates/2026-11-03/#omce) · 2026-11-03
   - [Meta提出路由式持续学习架构Routed CL](../../updates/2026-11-03/#meta-routed-cl) · 2026-11-03
   - [JitSkill：基于长程状态追踪的即时技能检索](../../updates/2026-11-03/#jitskill) · 2026-11-03
   - [检索即遍历：面向有状态长上下文智能体的价值索引记忆](../../updates/2026-10-30/#item-68) · 2026-10-30
6. **经验系统联合演化**：内容趋于饱和时，应联合搜索存储媒介、表示、写入、组织、检索、遗忘与变换；写入须解耦修订方向与写入强度，二者耦合会使跨会话保留与覆写相互干扰。按知识缺口筛选经验并以收敛证据停止验证，压缩须优化含缓存复用与失效代价的全周期成本。
   - [SOLM：零LLM调用的自组织格状记忆](../../updates/2026-12-22/#solm-llm) · 2026-12-22
   - [RepeatMem：作用域感知的智能体记忆检索](../../updates/2026-12-22/#repeatmem) · 2026-12-22
   - [MemDelta：选择性Delta规则长期记忆](../../updates/2026-12-22/#memdelta-delta) · 2026-12-22
   - [ECA：智能体经验按媒介择优分配](../../updates/2026-12-22/#eca) · 2026-12-22
   - [SkillZip Pro MAX：缓存感知技能压缩](../../updates/2026-12-19/#skillzip-pro-max) · 2026-12-19
   - [Skill-SEC：自适应经验筛选与收敛](../../updates/2026-12-15/#skill-sec) · 2026-12-15
   - [DxSkill：反馈驱动临床技能演化](../../updates/2026-12-15/#dxskill) · 2026-12-15
   - [Build on Recall：按需构建与前缀复用](../../updates/2026-12-15/#build-on-recall) · 2026-12-15
   - [SOMem：模式与内容联合维护](../../updates/2026-12-09/#somem) · 2026-12-09
   - [Seed Agent：持久状态自我改进](../../updates/2026-12-09/#seed-agent) · 2026-12-09
   - [RSI 2026：递归改进机制年度综述](../../updates/2026-12-09/#rsi-2026) · 2026-12-09
   - [Retry, Repeat or Quit：工具失败后的重复倾向](../../updates/2026-12-09/#retry-repeat-or-quit) · 2026-12-09
   - [Nomi-Mem：稀疏稠密记忆自组织](../../updates/2026-12-09/#nomi-mem) · 2026-12-09
   - [Ouroboros：智能体资产生命周期管理](../../updates/2026-12-08/#ouroboros) · 2026-12-08
   - [Anydev-Auto：验证脚手架递归自改进](../../updates/2026-12-08/#anydev-auto) · 2026-12-08
   - [Mem-∞：测试时演化记忆嵌入](../../updates/2026-12-05/#mem) · 2026-12-05
   - [EmbodiEvo：关系感知的经验持续演化](../../updates/2026-12-04/#embodievo) · 2026-12-04
   - [SC2SE：纠错经验驱动技能演化](../../updates/2026-12-03/#sc2se) · 2026-12-03
   - [Freehand：最小预设智能体框架](../../updates/2026-12-03/#freehand) · 2026-12-03
   - [ReMVP：轨迹反馈递归技能生成](../../updates/2026-12-02/#remvp) · 2026-12-02
   - [PRISM：个性化双记忆自进化](../../updates/2026-12-01/#prism) · 2026-12-01
   - [TIMA：测试时潜在记忆内化](../../updates/2026-11-30/#tima) · 2026-11-30
   - [Knowledge-Base Gradient Descent：问答驱动知识库重构](../../updates/2026-11-26/#knowledge-base-gradient-descent) · 2026-11-26
   - [DualPM：双极性记忆定期维护](../../updates/2026-11-26/#dualpm) · 2026-11-26
   - [MLEvolver：上下文折叠与技能删汰](../../updates/2026-11-24/#mlevolver) · 2026-11-24
   - [EvoSkill-S1：遗传算子驱动技能演化](../../updates/2026-11-18/#evoskill-s1) · 2026-11-18
   - [EvoDisco：策略发现式记忆演化](../../updates/2026-11-18/#evodisco) · 2026-11-18
   - [Dreaming：选择性记忆与离线纠错](../../updates/2026-11-17/#dreaming) · 2026-11-17
   - [MAPE：通过程序进化发现高效智能体记忆设计](../../updates/2026-11-14/#mape) · 2026-11-14
   - [SoMem：LLM 智能体自主组织持久记忆](../../updates/2026-11-12/#somem-llm) · 2026-11-12
   - [MIRIX-2.0：多智能体长期记忆系统](../../updates/2026-11-12/#mirix-2-0) · 2026-11-12
   - [Anthropic公开Claude离线“做梦”长期记忆架构](../../updates/2026-11-08/#anthropic-claude) · 2026-11-08
   - [智能体需要睡眠吗？睡眠启发的记忆巩固](../../updates/2026-11-06/#item-129) · 2026-11-06
   - [MemEvolve：智能体记忆架构的元进化](../../updates/2026-11-02/#memevolve) · 2026-11-02
7. **确定性技能程序化**：将确定性步骤编译为带适用条件的可验证程序，只把歧义决策留给模型，可提升稳定性、审计性和复用率；该做法可延伸至全身运动等高维连续控制技能，免权重训练即可跨任务积累迁移。
   - [SIMON：智能体自改进运动合成](../../updates/2026-12-24/#simon) · 2026-12-24
   - [AGenCode：智能体合成泛化代码策略](../../updates/2026-12-16/#agencode) · 2026-12-16
   - [ExperienceCompiler：可验证实例驱动经验编译](../../updates/2026-12-15/#experiencecompiler) · 2026-12-15
   - [BoP：可执行样例记忆复用](../../updates/2026-12-15/#bop) · 2026-12-15
   - [Kinex：自改进机器人脚手架](../../updates/2026-12-09/#kinex) · 2026-12-09
   - [SkillRSI：技能编排预编译](../../updates/2026-12-08/#skillrsi) · 2026-12-08
   - [Decompile to Learn：长轨迹技能蒸馏](../../updates/2026-12-08/#decompile-to-learn) · 2026-12-08
   - [USDCraft v2：物理类型化自改进建模](../../updates/2026-12-05/#usdcraft-v2) · 2026-12-05
   - [PlaySmith：自构建代码世界模型](../../updates/2026-12-01/#playsmith) · 2026-12-01
   - [智能体轨迹编译为类型化工作流](../../updates/2026-12-01/#item-204) · 2026-12-01
   - [EngineTailor：最小完整推理引擎](../../updates/2026-12-01/#enginetailor) · 2026-12-01
   - [AgentAssemble：双循环技能自进化](../../updates/2026-12-01/#agentassemble) · 2026-12-01
   - [ToolSmith：自动生成可复用工具](../../updates/2026-11-25/#toolsmith) · 2026-11-25
   - [SpatialCraft：经验技能双流自进化](../../updates/2026-11-25/#spatialcraft) · 2026-11-25
   - [HarnessMM：决策图复用免回调](../../updates/2026-11-25/#harnessmm) · 2026-11-25
   - [StarTV-Agent：快慢双路工具编排](../../updates/2026-11-21/#startv-agent) · 2026-11-21
   - [System-One RSI：引导练习式肌肉记忆](../../updates/2026-11-20/#system-one-rsi) · 2026-11-20
   - [SIGame：代码策略自我改进](../../updates/2026-11-20/#sigame) · 2026-11-20
   - [MetaAct：可执行动作约束自演化](../../updates/2026-11-17/#metaact) · 2026-11-17
   - [MEM-SQL：分层复用历史查询](../../updates/2026-11-17/#mem-sql) · 2026-11-17
   - [EvoX：将智能体脚手架重构为运行时策略](../../updates/2026-11-13/#evox) · 2026-11-13
   - [SMO：将自然语言技能编译为可复用状态-操作-结果图](../../updates/2026-11-12/#smo) · 2026-11-12
   - [PASE：程序辅助的可修补技能演化](../../updates/2026-11-12/#pase) · 2026-11-12
   - [CPU-ARC：可在 CPU 上复用的智能体推理缓存](../../updates/2026-11-12/#cpu-arc-cpu) · 2026-11-12
   - [Strategist：用智能体演化推理策略](../../updates/2026-11-06/#strategist) · 2026-11-06
   - [ScienceCUA：科学软件智能体的资源转技能与执行引导技能演化](../../updates/2026-11-06/#sciencecua) · 2026-11-06
   - [面向 LLM 智能体安全的累积式可审计护栏工具演化](../../updates/2026-11-06/#llm-3) · 2026-11-06
   - [LIBRA：程序化归纳可执行工具库](../../updates/2026-11-06/#libra) · 2026-11-06
   - [SeaFlow：基于语义任务分解的自演化智能体工作流](../../updates/2026-11-03/#seaflow) · 2026-11-03
   - [腾讯混元发布 Hyra 2.0：通用 Agent 研发可复用科学工具](../../updates/2026-11-03/#hyra-2-0-agent) · 2026-11-03
   - [SkillCompiler：以程序化编译降低自演化智能体技能的不确定性](../../updates/2026-10-30/#skillcompiler) · 2026-10-30
8. **组件与组织协同演化**：固定评分或独立升级易固化盲点并造成接口错配；技能按其对策略长期演化的影响而非单轮收益取舍；多目标搜索维护动态帕累托边界，组件、角色与协作结构协同演化并归档最佳配对。
   - [SCALE：技能-策略协同演化](../../updates/2026-12-22/#scale) · 2026-12-22
   - [SubtleLens：双人非语言感知脚手架演化](../../updates/2026-12-19/#subtlelens) · 2026-12-19
   - [NavRSI：帕累托导航式脚手架进化](../../updates/2026-12-17/#navrsi) · 2026-12-17
   - [CAMEL：可演化多智能体框架](../../updates/2026-12-16/#camel) · 2026-12-16
   - [Thinker-RSI：双环递归自我改进](../../updates/2026-12-15/#thinker-rsi) · 2026-12-15
   - [RedRSI-RL：记忆工作流与运行时共设计](../../updates/2026-12-15/#redrsi-rl) · 2026-12-15
   - [CoGrow：规划与控制协同演化](../../updates/2026-12-15/#cogrow) · 2026-12-15
   - [AgentOpt：智能体全栈递归优化](../../updates/2026-12-13/#agentopt) · 2026-12-13
   - [RVD：事后证据蒸馏验证器](../../updates/2026-12-09/#rvd) · 2026-12-09
   - [ASGM：多智能体组织自进化](../../updates/2026-12-09/#asgm) · 2026-12-09
   - [BadCoEvo：环境接口操纵植入后门](../../updates/2026-12-08/#badcoevo) · 2026-12-08
   - [B-Skill：贝叶斯更新式技能生成](../../updates/2026-12-08/#b-skill) · 2026-12-08
   - [I2S：干预转可复用技能](../../updates/2026-12-05/#i2s) · 2026-12-05
   - [EVA：虚实环境递归自我改进](../../updates/2026-12-02/#eva) · 2026-12-02
   - [MUSE：元认知协同自进化](../../updates/2026-12-01/#muse) · 2026-12-01
   - [HardwareRSI：机器人硬件递归改进](../../updates/2026-12-01/#hardwarersi) · 2026-12-01
   - [EvoMoSkill：信用分配式技能演化](../../updates/2026-11-30/#evomoskill) · 2026-11-30
   - [CoE-Agent：医患共演化策略图](../../updates/2026-11-30/#coe-agent) · 2026-11-30
   - [FORK：决策披露技能协同演化](../../updates/2026-11-28/#fork) · 2026-11-28
   - [CoEvo-RSI：模型与脚手架协同演化](../../updates/2026-11-28/#coevo-rsi) · 2026-11-28
   - [RoboEvo²：脚手架策略协同进化](../../updates/2026-11-26/#roboevo) · 2026-11-26
   - [Semantic PID-RSI：语义PID控制自改进](../../updates/2026-11-24/#semantic-pid-rsi-pid) · 2026-11-24
   - [MedicalRSI：临床模型与脚手架协同演化](../../updates/2026-11-23/#medicalrsi) · 2026-11-23
   - [CoEvoBench：模型与脚手架协同演化](../../updates/2026-11-23/#coevobench) · 2026-11-23
   - [GRAFT：执行证据引导遗传重组](../../updates/2026-11-19/#graft) · 2026-11-19
   - [ELITE：无评估机制整合](../../updates/2026-11-18/#elite) · 2026-11-18
   - [VbD：无外部反馈下执行与评估协同演化](../../updates/2026-11-13/#vbd) · 2026-11-13
   - [闭环智能体评估：分层测量与自校准](../../updates/2026-11-08/#item-45) · 2026-11-08
   - [学习任务还是学习验证器？具身自我改进中的标准暴露](../../updates/2026-11-08/#item-32) · 2026-11-08
   - [VERSE：面向智能体 Harness 的可验证自进化优化器](../../updates/2026-11-05/#verse-harness) · 2026-11-05
   - [Reglos：递归自我改进的自演化个人记忆智能体](../../updates/2026-11-05/#reglos) · 2026-11-05
   - [LegalEvolver：量规引导自进化的法律判决预测智能体](../../updates/2026-11-05/#legalevolver) · 2026-11-05
   - [RuHarness：评判准则与智能体脚手架协同演化](../../updates/2026-10-29/#ruharness) · 2026-10-29
9. **闭环必须可验证**：自进化闭环须由执行器、硬件或独立任务提供可复核反馈；监督含噪时将改动生成与后续验证解耦。用反事实重放或教师接管探针拆分故障，反例纳入回归集，验证器须独测。
   - [SIMON：智能体自改进运动合成](../../updates/2026-12-24/#simon) · 2026-12-24
   - [RIPPLE：无监督三角色递归自改进](../../updates/2026-12-22/#ripple) · 2026-12-22
   - [Harness²：智能体自主搭建机器人操控脚手架](../../updates/2026-12-22/#harness) · 2026-12-22
   - [TexAgent-Skills：仓库闭环写作验证](../../updates/2026-12-19/#texagent-skills) · 2026-12-19
   - [EvoInf：智能体驱动软硬协同优化](../../updates/2026-12-18/#evoinf) · 2026-12-18
   - [SEED：执行证据引导的预取器进化](../../updates/2026-12-17/#seed) · 2026-12-17
   - [RoVeRSI：滚动验证式递归自改进](../../updates/2026-12-17/#roversi) · 2026-12-17
   - [Onus：配对验收式智能体自进化](../../updates/2026-12-15/#onus) · 2026-12-15
   - [显式裁决驱动自纠错](../../updates/2026-12-15/#item-129) · 2026-12-15
   - [Agentic AI：验证闭环量子电路优化](../../updates/2026-12-15/#agentic-ai) · 2026-12-15
   - [Robot Daily Exam：跨日自改进机器人评测](../../updates/2026-12-11/#robot-daily-exam) · 2026-12-11
   - [RVD：事后证据蒸馏验证器](../../updates/2026-12-09/#rvd) · 2026-12-09
   - [PESCO-RSI：统计门控式递归自改进](../../updates/2026-12-09/#pesco-rsi) · 2026-12-09
   - [数字孪生验证驱动自进化](../../updates/2026-12-09/#item-108) · 2026-12-09
   - [AgentBlackBox：反事实世界模型修复](../../updates/2026-12-09/#agentblackbox) · 2026-12-09
   - [Skill Adherence：技能遵循度奖励](../../updates/2026-12-08/#skill-adherence) · 2026-12-08
   - [Prompt, Prove, Patch：反例驱动策略合成](../../updates/2026-12-08/#prompt-prove-patch) · 2026-12-08
   - [Idea Gap：关键创意缺口测量](../../updates/2026-12-08/#idea-gap) · 2026-12-08
   - [AgenticEvolve：智能体演化搜索暴胀势](../../updates/2026-12-04/#agenticevolve) · 2026-12-04
   - [E2SG：经验驱动流式纠错](../../updates/2026-12-03/#e2sg) · 2026-12-03
   - [PaperAnchor：随写随重算数字校验](../../updates/2026-12-02/#paperanchor) · 2026-12-02
   - [Solution Factory：人类门控递归改进](../../updates/2026-12-01/#solution-factory) · 2026-12-01
   - [LDV-RSI：确定性验证器自改进](../../updates/2026-12-01/#ldv-rsi) · 2026-12-01
   - [CytoCoScientist：任务内递归自我改进](../../updates/2026-12-01/#cytocoscientist) · 2026-12-01
   - [AgentAssemble：双循环技能自进化](../../updates/2026-12-01/#agentassemble) · 2026-12-01
   - [801：小闭环驱动前沿预训练](../../updates/2026-11-29/#801) · 2026-11-29
   - [Play2Evolve：趣味反馈驱动游戏演化](../../updates/2026-11-27/#play2evolve) · 2026-11-27
   - [PartAgent：专家集成与闭环分割](../../updates/2026-11-26/#partagent) · 2026-11-26
   - [AutoRLBench：真实RL故障诊修评测](../../updates/2026-11-26/#autorlbench-rl) · 2026-11-26
   - [VISE：工具实现反馈驱动技能演化](../../updates/2026-11-25/#vise) · 2026-11-25
   - [Detection Gap：自改进智能体失效盲区](../../updates/2026-11-25/#detection-gap) · 2026-11-25
   - [γ-Scape：智能体中心具身世界](../../updates/2026-11-24/#scape) · 2026-11-24
   - [Space-X：证据链驱动空间自进化](../../updates/2026-11-21/#space-x) · 2026-11-21
   - [Cyber-Physical RSI：物理反馈闭环自改进](../../updates/2026-11-20/#cyber-physical-rsi) · 2026-11-20
   - [QDA：智能体闭环量化设计](../../updates/2026-11-19/#qda) · 2026-11-19
   - [SPILLWAY：目标准入与净化分离](../../updates/2026-11-18/#spillway) · 2026-11-18
   - [书生·S2.1 Flash：统一表征与递归进化](../../updates/2026-11-17/#s2-1-flash) · 2026-11-17
   - [Craftax：续程反馈引导策略进化](../../updates/2026-11-17/#craftax) · 2026-11-17
   - [AGPV：智能体引导过程验证](../../updates/2026-11-17/#agpv) · 2026-11-17
   - [Verifiable pXRD：验证器引导的爬山解析](../../updates/2026-11-16/#verifiable-pxrd) · 2026-11-16
   - [TRUST：具备统计保证的可信递归自我改进](../../updates/2026-11-12/#trust) · 2026-11-12
   - [REINS：面向实时轨迹规划的自进化智能体脚手架](../../updates/2026-11-12/#reins) · 2026-11-12
   - [Enmo Safety：现成语言模型的外置非侵入式安全监督](../../updates/2026-11-12/#enmo-safety) · 2026-11-12
   - [闭环智能体评估：分层测量与自校准](../../updates/2026-11-08/#item-45) · 2026-11-08
   - [SpecPilot：面向投机解码的自主算法发现与系统优化](../../updates/2026-11-06/#specpilot) · 2026-11-06
   - [自主研究智能体优化 MSA 以提升蛋白质复合物结构预测](../../updates/2026-11-06/#msa) · 2026-11-06
   - [AI适应过程：达尔文式、拉马克式与智能体定向演化](../../updates/2026-11-06/#item-23) · 2026-11-06
   - [EvoML：验证门控的自进化机器学习流水线合成](../../updates/2026-11-06/#evoml) · 2026-11-06
   - [RSIGym：面向递归自我改进的真实训练环境](../../updates/2026-11-05/#rsigym) · 2026-11-05
   - [CUA-Master：开放世界双循环递归改进计算机使用智能体](../../updates/2026-11-04/#cua-master) · 2026-11-04
   - [ForgeKernel零样本自进化生成算子，性能超越DeepSeek FlashMLA 9.8%](../../updates/2026-10-31/#forgekernel-deepseek-flashmla-9-8) · 2026-10-31
   - [Gym-Anything：用编程智能体规模化构建机器人仿真](../../updates/2026-10-30/#gym-anything) · 2026-10-30
   - [The Trinity：能力驱动的多模态智能体递归自我改进](../../updates/2026-10-29/#the-trinity) · 2026-10-29
   - [无问芯穹算子优化Agent斩获SOL-ExecBench 88项第一](../../updates/2026-10-29/#agent-sol-execbench-88) · 2026-10-29
10. **长程上下文分段**：长程执行应分离可寻址的完整记录与决策用紧凑状态；将等待、状态和唤醒交给事件系统，让模型仅在高信息节点执行短事务。
    - [Penro Loop：语义成本感知上下文管理](../../updates/2026-12-18/#penro-loop) · 2026-12-18
    - [Mojo：事件驱动的智能体研发底座](../../updates/2026-12-18/#mojo) · 2026-12-18
    - [队列栈提醒增强状态追踪](../../updates/2026-12-16/#item-35) · 2026-12-16
    - [WorkMem：证据溯源式工作区记忆](../../updates/2026-12-15/#workmem) · 2026-12-15
    - [Endless-Harness：并行记忆与技能路由](../../updates/2026-12-15/#endless-harness) · 2026-12-15
    - [MGTM：时序局部性树记忆](../../updates/2026-12-10/#mgtm) · 2026-12-10
    - [Retry, Repeat or Quit：工具失败后的重复倾向](../../updates/2026-12-09/#retry-repeat-or-quit) · 2026-12-09
    - [CompactSkills：压缩技能的潜层操控](../../updates/2026-12-08/#compactskills) · 2026-12-08
    - [E2Mem：语义边界驱动记忆演化](../../updates/2026-12-05/#e2mem) · 2026-12-05
    - [Self-Context：图式上下文自管理](../../updates/2026-12-03/#self-context) · 2026-12-03
    - [ANCHOR：重构锚定式缓存压缩](../../updates/2026-12-03/#anchor) · 2026-12-03
    - [CtrlB Recall：可搜索记录替代长上下文](../../updates/2026-12-02/#ctrlb-recall) · 2026-12-02
    - [MMPact：自主多模态上下文压缩](../../updates/2026-12-01/#mmpact) · 2026-12-01
    - [失败成本：错误历史的持续代价](../../updates/2026-12-01/#item-214) · 2026-12-01
    - [模型自主上下文管理：按需压缩与缓存复用](../../updates/2026-11-26/#item-87) · 2026-11-26
    - [紧凑状态抽象：递归程序压缩历史](../../updates/2026-11-25/#item-64) · 2026-11-25
    - [DMC-5：双模型缓存感知压缩](../../updates/2026-11-25/#dmc-5) · 2026-11-25
    - [MLEvolver：上下文折叠与技能删汰](../../updates/2026-11-24/#mlevolver) · 2026-11-24
    - [EvoViM：递归自演化视觉程序](../../updates/2026-11-24/#evovim) · 2026-11-24
    - [GrepMem：无损免索引长期记忆](../../updates/2026-11-20/#grepmem) · 2026-11-20
    - [SCoRe：停机突发式上下文压缩](../../updates/2026-11-19/#score) · 2026-11-19
    - [SCH：状态证据分离式上下文交接](../../updates/2026-11-19/#sch) · 2026-11-19
    - [世界仍保留错误时，清理智能体历史反而有害](../../updates/2026-11-13/#item-41) · 2026-11-13
    - [WAAC：面向工作流的智能体轨迹压缩](../../updates/2026-11-12/#waac) · 2026-11-12
    - [千问 Personal Agent：模型、记忆与生态的协同架构](../../updates/2026-11-06/#personal-agent) · 2026-11-06
    - [智能体自写交接摘要何时变成无依据指令？](../../updates/2026-11-06/#item-33) · 2026-11-06
    - [CoworkOS：面向真实世界自动化的长程智能体协作框架](../../updates/2026-11-04/#coworkos) · 2026-11-04
    - [CORAL：面向长程智能体的认知资源自分配](../../updates/2026-10-30/#coral) · 2026-10-30
11. **增益归因控制噪声**：评估更新须用细粒度行为检查、配对重复、置换对照与样本外验证校准噪声，分开评测提议与选择。统一基线和成本，测自主/引导执行及技能发现到执行的转化，分解组件边际贡献。
    - [R²Orch：技能撤除驱动的递归自我对弈](../../updates/2026-12-23/#r-orch) · 2026-12-23
    - [ICLR 2027 自进化趋势：296 篇论文六维拆解](../../updates/2026-12-23/#iclr-2027-296) · 2026-12-23
    - [FlashRSI：快照式统一RSI实验平台](../../updates/2026-12-23/#flashrsi-rsi) · 2026-12-23
    - [分辨率假说：评估分辨率诊断进化](../../updates/2026-12-18/#item-2) · 2026-12-18
    - [acumen：迭代评测优化包专属技能](../../updates/2026-12-18/#acumen) · 2026-12-18
    - [SkillSkepticBench：反事实技能适用性审计](../../updates/2026-12-17/#skillskepticbench) · 2026-12-17
    - [Onus：配对验收式智能体自进化](../../updates/2026-12-15/#onus) · 2026-12-15
    - [Notes to Self：自写记忆效应解耦](../../updates/2026-12-15/#notes-to-self) · 2026-12-15
    - [ASSAY：故障状态反事实检验](../../updates/2026-12-12/#assay) · 2026-12-12
    - [SACD：因果图发现技能归因](../../updates/2026-12-11/#sacd) · 2026-12-11
    - [Seed Agent：持久状态自我改进](../../updates/2026-12-09/#seed-agent) · 2026-12-09
    - [PAIRS：配对动作因果适应](../../updates/2026-12-09/#pairs) · 2026-12-09
    - [单动作屏蔽未改善技能学习](../../updates/2026-12-08/#item-62) · 2026-12-08
    - [编码智能体技能优化：简单重写胜过智能体搜索](../../updates/2026-12-08/#item-107) · 2026-12-08
    - [EmbRSI-Bench：预算化具身递归自改进](../../updates/2026-12-08/#embrsi-bench) · 2026-12-08
    - [AgentEvolver：提问导航归因式自进化](../../updates/2026-12-05/#agentevolver) · 2026-12-05
    - [When Does Feedback Help：难度感知反馈评测](../../updates/2026-12-03/#when-does-feedback-help) · 2026-12-03
    - [智能体技能摄取与转化审计](../../updates/2026-12-03/#item-47) · 2026-12-03
    - [LBR：因果驱动的无偏递归探索](../../updates/2026-12-01/#lbr) · 2026-12-01
    - [记忆演化循环：三类增益流失诊断](../../updates/2026-12-01/#item-88) · 2026-12-01
    - [技能注册认证：抗重投可验证准入](../../updates/2026-12-01/#item-80) · 2026-12-01
    - [FACT：受控轨迹动作归因](../../updates/2026-12-01/#fact) · 2026-12-01
    - [ClawShiftBench：跨契约结论迁移评测](../../updates/2026-12-01/#clawshiftbench) · 2026-12-01
    - [SkillsBench：技能增益的噪声感知审计](../../updates/2026-11-26/#skillsbench) · 2026-11-26
    - [Scalpel and Brush：智能体稀疏权重编辑](../../updates/2026-11-26/#scalpel-and-brush) · 2026-11-26
    - [MedSkill-E²：医疗技能评测与演化](../../updates/2026-11-26/#medskill-e) · 2026-11-26
    - [失效类型驱动的智能体干预](../../updates/2026-11-25/#item-136) · 2026-11-25
    - [Retriever–Perceiver–Reasoner：诊断反馈协同进化](../../updates/2026-11-19/#retriever-perceiver-reasoner) · 2026-11-19
    - [Resolution Hypothesis：评测分辨率瓶颈](../../updates/2026-11-19/#resolution-hypothesis) · 2026-11-19
    - [SkillBuffBench：多因素技能贡献评测](../../updates/2026-11-18/#skillbuffbench) · 2026-11-18
    - [SkillMaster：策略内生技能进化](../../updates/2026-11-17/#skillmaster) · 2026-11-17
    - [One Run Is Not Enough：配对校准记忆增益](../../updates/2026-11-17/#one-run-is-not-enough) · 2026-11-17
    - [MemCredit：以决策效用优化长程 Web 智能体记忆](../../updates/2026-11-14/#memcredit-web) · 2026-11-14
    - [CoReMem：面向连续编程任务的成本内化记忆框架](../../updates/2026-11-14/#coremem) · 2026-11-14
    - [RSI Tax：递归自我改进何时得不偿失](../../updates/2026-11-12/#rsi-tax) · 2026-11-12
    - [EARN：冻结 LLM 智能体的测试时适应与路径固化](../../updates/2026-11-12/#earn-llm) · 2026-11-12
    - [Top-k 检索下的记忆价值不可识别](../../updates/2026-11-06/#top-k) · 2026-11-06
    - [EvoGuard：缓解在线技能演化中的性能退化](../../updates/2026-11-05/#evoguard) · 2026-11-05
    - [下一轮部署前：诊断策略更新引发的技能效用变化](../../updates/2026-10-30/#item-72) · 2026-10-30
    - [BiPA：用二部归因重新评估智能体技能优化](../../updates/2026-10-29/#bipa) · 2026-10-29
12. **群体共享演化资产**：群体资产应分域授权，并按本地实效选择性传播；大规模协作宜去中心化组队与继承，避免中心汇聚瓶颈，跨域事实须重新授权。
    - [行为权限隔离：策略标签约束记忆迁移](../../updates/2026-12-08/#item-116) · 2026-12-08
    - [EvoMap：自组织蜂群继承经验](../../updates/2026-12-05/#evomap) · 2026-12-05
    - [Ask, Forget, Repair：溯源门控防记忆投毒](../../updates/2026-12-03/#ask-forget-repair) · 2026-12-03
    - [经验共享与策略复用干扰](../../updates/2026-12-01/#item-133) · 2026-12-01
    - [Context Flywheel：调查反馈式安全知识增长](../../updates/2026-12-01/#context-flywheel) · 2026-12-01
    - [P-FedSkill：个性化联邦技能学习](../../updates/2026-11-26/#p-fedskill) · 2026-11-26
    - [STUN-Bench：真未见工具路由评测](../../updates/2026-11-25/#stun-bench) · 2026-11-25
    - [OpenKAGE：知识共享式群体演化](../../updates/2026-11-19/#openkage) · 2026-11-19
    - [MixUA：面向多用户多智能体交互的多粒度记忆提取](../../updates/2026-11-12/#mixua) · 2026-11-12
    - [EvolveNet：协作式 Harness 演化推动智能体自我改进](../../updates/2026-11-12/#evolvenet-harness) · 2026-11-12
    - [SwarmRSI：共享失败经验驱动科研智能体群递归自我改进](../../updates/2026-11-05/#swarmrsi) · 2026-11-05
    - [Group-Evolving Agents：经验共享驱动的开放式群体自进化](../../updates/2026-11-04/#group-evolving-agents) · 2026-11-04
    - [EvoTeam：通过团队演化增强多智能体协作](../../updates/2026-10-30/#evoteam) · 2026-10-30
13. **版本化原子更新**：生产更新应拆成可回滚局部编辑，绑定作用域、谱系、接口版本与失效条件；每次交接以可执行契约验证资格与连续性，并用历史回放测试跨任务延迟退化。
    - [TENET：可执行契约保留能力](../../updates/2026-12-19/#tenet) · 2026-12-19
    - [EvoGraph：历史感知的作用域技能演化](../../updates/2026-12-19/#evograph) · 2026-12-19
    - [AlphaPoké：实战复盘式脚手架进化](../../updates/2026-12-19/#alphapok) · 2026-12-19
    - [PinPatch：免自诊断的程序修补](../../updates/2026-12-17/#pinpatch) · 2026-12-17
    - [Frames：可版本化提示缓存帧](../../updates/2026-12-17/#frames) · 2026-12-17
    - [QwenPaw-Data 2.0：受审经验驱动企业分析](../../updates/2026-12-16/#qwenpaw-data-2-0) · 2026-12-16
    - [RSI-Drift：静默漂移下的演化评测](../../updates/2026-12-15/#rsi-drift) · 2026-12-15
    - [AIRun：失效驱动的MCP工具演化](../../updates/2026-12-15/#airun-mcp) · 2026-12-15
    - [SOMem：模式与内容联合维护](../../updates/2026-12-09/#somem) · 2026-12-09
    - [PESCO-RSI：统计门控式递归自改进](../../updates/2026-12-09/#pesco-rsi) · 2026-12-09
    - [EvoSkillQA：回归门控技能演化](../../updates/2026-12-09/#evoskillqa) · 2026-12-09
    - [Asynchronous Agentic Poisoning：记忆演化延迟投毒](../../updates/2026-12-08/#asynchronous-agentic-poisoning) · 2026-12-08
    - [SKILLTIDE：生产反馈驱动技能演化](../../updates/2026-12-05/#skilltide) · 2026-12-05
    - [RACE：规则级演化式上下文工程](../../updates/2026-12-04/#race) · 2026-12-04
    - [Continual Orchestration Bench：策略变更下持续编排评测](../../updates/2026-12-03/#continual-orchestration-bench) · 2026-12-03
    - [ANCHOR：重构锚定式缓存压缩](../../updates/2026-12-03/#anchor) · 2026-12-03
    - [SRT：技能持久行为契约](../../updates/2026-12-01/#srt) · 2026-12-01
    - [MCP：技能内置与自主任务循环](../../updates/2026-12-01/#mcp) · 2026-12-01
    - [LifecycleSkillBench：坐标引导技能更新](../../updates/2026-12-01/#lifecycleskillbench) · 2026-12-01
    - [DCM：派生证书式记忆校验](../../updates/2026-12-01/#dcm) · 2026-12-01
    - [Sports Agent：反馈驱动闭环自进化](../../updates/2026-11-26/#sports-agent) · 2026-11-26
    - [SkillLens：人机协同技能诊断优化](../../updates/2026-11-24/#skilllens) · 2026-11-24
    - [Semantic PID-RSI：语义PID控制自改进](../../updates/2026-11-24/#semantic-pid-rsi-pid) · 2026-11-24
    - [SkillPlumber：覆盖引导技能进化](../../updates/2026-11-20/#skillplumber) · 2026-11-20
    - [SkillDiff：标记先验外专家知识](../../updates/2026-11-20/#skilldiff) · 2026-11-20
    - [GUARD：后悔引导脚手架演化](../../updates/2026-11-19/#guard) · 2026-11-19
    - [选择性维护：运行时修复过时技能](../../updates/2026-11-18/#item-33) · 2026-11-18
    - [Experience Rot：静默变更引发经验腐化](../../updates/2026-11-18/#experience-rot) · 2026-11-18
    - [SPLICE：分块约束式提示演化](../../updates/2026-11-17/#splice) · 2026-11-17
    - [openJiuwen发布RSI原生AgentOS，支持Agent持续自我扩展](../../updates/2026-11-14/#openjiuwen-rsi-agentos-agent) · 2026-11-14
    - [PASE：程序辅助的可修补技能演化](../../updates/2026-11-12/#pase) · 2026-11-12
    - [快慢双环：长程智能体部署的控制论监督框架](../../updates/2026-11-12/#item-210) · 2026-11-12
    - [EvolveNet：协作式 Harness 演化推动智能体自我改进](../../updates/2026-11-12/#evolvenet-harness) · 2026-11-12
    - [Enmo Safety：现成语言模型的外置非侵入式安全监督](../../updates/2026-11-12/#enmo-safety) · 2026-11-12
    - [Meta²：为长程智能体在线脚手架演化预计算可复用知识](../../updates/2026-11-06/#meta) · 2026-11-06
    - [面向 LLM 智能体安全的累积式可审计护栏工具演化](../../updates/2026-11-06/#llm-3) · 2026-11-06
    - [KARMA：工业广告智能体的免训练知识原子化脚手架演化](../../updates/2026-10-30/#karma) · 2026-10-30
14. **代理模型预筛搜索**：真实执行或状态更新成本、风险高时，先用持续校准的世界模型预测编辑的即时收益、后续选择空间与不确定性，再按价值分配执行预算。
    - [Latch：选择性演化时机预测](../../updates/2026-12-22/#latch) · 2026-12-22
    - [ARISE：自进化技能树动作预演](../../updates/2026-12-17/#arise) · 2026-12-17
    - [HarnessWorld：多步前瞻式脚手架演化](../../updates/2026-12-11/#harnessworld) · 2026-12-11
    - [数字孪生验证驱动自进化](../../updates/2026-12-09/#item-108) · 2026-12-09
    - [BayesianAgent：贝叶斯优化引导演化](../../updates/2026-12-09/#bayesianagent) · 2026-12-09
    - [AgentBlackBox：反事实世界模型修复](../../updates/2026-12-09/#agentblackbox) · 2026-12-09
    - [HandoffSelect：世界模型引导技能选择](../../updates/2026-12-05/#handoffselect) · 2026-12-05
    - [WMem：世界模型驱动记忆更新](../../updates/2026-12-01/#wmem) · 2026-12-01
    - [WICL：面向智能体机器人操作的世界上下文学习](../../updates/2026-11-12/#wicl) · 2026-11-12
    - [REINS：面向实时轨迹规划的自进化智能体脚手架](../../updates/2026-11-12/#reins) · 2026-11-12
    - [MLE-World：用世界模型预测机器学习实验结果](../../updates/2026-10-29/#mle-world) · 2026-10-29
15. **感知先于规划**：交互环境中应先用可迁移观察协议定位任务相关证据，并按个体基线和环境变化主动刷新状态；持续同步常比堆叠感知输入或加深规划更有效，外部先验不得覆盖当前观测。
    - [TriLoupe：自进化三模态物种鉴定](../../updates/2026-12-19/#triloupe) · 2026-12-19
    - [SubtleLens：双人非语言感知脚手架演化](../../updates/2026-12-19/#subtlelens) · 2026-12-19
    - [ADAPT：意图与不确定性防错演化](../../updates/2026-12-03/#adapt) · 2026-12-03
    - [EPGA：像素驱动开放世界策略学习](../../updates/2026-12-01/#epga) · 2026-12-01
    - [SOARS：系统一辅助检索重排](../../updates/2026-11-28/#soars) · 2026-11-28
    - [NightWatch：主动流式界面感知](../../updates/2026-11-26/#nightwatch) · 2026-11-26
    - [Bel：动作落点可视化重排](../../updates/2026-11-23/#bel) · 2026-11-23
    - [PriorSplit：外部顺序记忆与在策略自蒸馏驱动的自进化 VLM 智能体](../../updates/2026-11-14/#priorsplit-vlm) · 2026-11-14
    - [智能体机器人自学习中的模型、技能、反馈与课程控制研究](../../updates/2026-11-12/#item-202) · 2026-11-12
    - [SARBLOH：空间感知主导 ARC-AGI-3 交互推理](../../updates/2026-11-06/#sarbloh-arc-agi-3) · 2026-11-06
    - [Reviso：面向视频字幕生成的优先级引导主动观察](../../updates/2026-11-04/#reviso) · 2026-11-04
<!-- experience-seen: 2026-12-17/arise 2026-12-17/borsi 2026-12-17/dime 2026-12-17/edl 2026-12-17/frames 2026-12-17/icsl 2026-12-17/item-59 2026-12-17/navrsi 2026-12-17/pinpatch 2026-12-17/roversi 2026-12-17/seed 2026-12-17/skillskepticbench 2026-12-17/t-cache 2026-12-18/acumen 2026-12-18/evimem 2026-12-18/evoinf 2026-12-18/item-2 2026-12-18/item-36 2026-12-18/mojo 2026-12-18/penro-loop 2026-12-18/prism-ds 2026-12-18/verge-mem 2026-12-19/alphapok 2026-12-19/evograph 2026-12-19/memdirector 2026-12-19/skillzip-pro-max 2026-12-19/subtlelens 2026-12-19/tenet 2026-12-19/texagent-skills 2026-12-19/triloupe 2026-12-19/vam 2026-12-22/aals-1t 2026-12-22/aeb 2026-12-22/cls-rsi 2026-12-22/eca 2026-12-22/egm 2026-12-22/harness 2026-12-22/item-56 2026-12-22/latch 2026-12-22/med-e1 2026-12-22/memdelta-delta 2026-12-22/reinforcement-learning-for-ai-agents-wit 2026-12-22/repeatmem 2026-12-22/ripple 2026-12-22/scale 2026-12-22/solm-llm 2026-12-23/flashrsi-rsi 2026-12-23/iclr-2027-296 2026-12-23/r-orch 2026-12-24/simon -->
<!-- research-experience:end -->

## 相关工作

**代码 / 框架**
- [Voyager](https://github.com/MineDojo/Voyager) — Minecraft 开放式具身 Agent，自动课程 + 可增长技能库
- [Reflexion](https://github.com/noahshinn/reflexion) — 语言反思写回记忆的"口头强化学习"
- [SkillWeaver](https://github.com/OSU-NLP-Group/SkillWeaver) — Web Agent 自主发现、打磨技能并沉淀为 API
- [Alita](https://github.com/CharlesQ9/Alita) — 最小预定义、最大自进化的通用 Agent，自造 MCP 工具
- [Dynamic Cheatsheet](https://github.com/suzgunmirac/dynamic-cheatsheet) — 测试时学习的自适应记忆
- [Agent Workflow Memory](https://github.com/zorazrw/agent-workflow-memory) — 从经验归纳可复用工作流
- [Youtu-agent (Training-Free GRPO)](https://github.com/TencentCloudADP/youtu-agent) — 免训练的经验库式 GRPO
- [Letta](https://github.com/letta-ai/letta) — 有状态、带长期记忆的 Agent 平台
- [Self-Evolving-Agents](https://github.com/CharlesQ9/Self-Evolving-Agents) — 自进化 Agent 综述资源库
- [Awesome-Self-Evolving-Agents](https://github.com/ANative-Lab/Awesome-Self-Evolving-Agents) — 自进化 AI Agent 论文清单

**论文**
- [Voyager: An Open-Ended Embodied Agent with Large Language Models](https://arxiv.org/abs/2305.16291)
- [Reflexion: Language Agents with Verbal Reinforcement Learning](https://arxiv.org/abs/2303.11366)
- [Cognitive Architectures for Language Agents](https://arxiv.org/abs/2309.02427) — CoALA 认知架构框架
- [Agent Workflow Memory](https://arxiv.org/abs/2409.07429)
- [SkillWeaver: Web Agents can Self-Improve by Discovering and Honing Skills](https://arxiv.org/abs/2504.07079)
- [Alita: Generalist Agent Enabling Scalable Agentic Reasoning with Minimal Predefinition and Maximal Self-Evolution](https://arxiv.org/abs/2505.20286)
- [Dynamic Cheatsheet: Test-Time Learning with Adaptive Memory](https://arxiv.org/abs/2504.07952)
- [Agentic Context Engineering: Evolving Contexts for Self-Improving Language Models](https://arxiv.org/abs/2510.04618) — 上下文作为演化中的"剧本"
- [Training-Free Group Relative Policy Optimization](https://arxiv.org/abs/2510.08191)
- [Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory](https://arxiv.org/abs/2504.19413)
- [A Survey of Self-Evolving Agents: What, When, How, and Where to Evolve on the Path to Artificial Super Intelligence](https://arxiv.org/abs/2507.21046)
- [A Comprehensive Survey of Self-Evolving AI Agents: A New Paradigm Bridging Foundation Models and Lifelong Agentic Systems](https://arxiv.org/abs/2508.07407)
