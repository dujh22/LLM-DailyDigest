+++
title = 'MemoryEvolve'
proposer = '杜晋华'
since = '2026-08-30'
date = 2026-08-30T00:00:00+08:00
draft = false
toc = true
+++

# MemoryEvolve

> 研究方向：**记忆自进化**——让智能体自主构建、组织、巩固并持续演化长期记忆。

## 研究范畴

记忆自进化（memory self-evolution）以"记忆"为核心驱动，让模型 / 智能体在交互与任务执行中自主完成记忆的写入、检索、压缩、巩固、遗忘与重组，从而突破上下文窗口限制、支撑长周期任务与持续学习。本方向涵盖：智能体长期记忆架构（分层记忆 / 记忆操作系统）、情景记忆与语义记忆的组织与索引（含时序知识图谱）、记忆巩固与反思（reflection / consolidation）、参数化记忆与非参数化记忆的协同、记忆驱动的经验复用与技能沉淀。社区关注的核心问题包括：记忆的写入 / 淘汰策略如何自动学习而非人工规则、长期记忆如何抗噪声与防止错误记忆累积、记忆检索与推理如何深度耦合、多智能体 / 多会话间记忆如何共享与隔离，以及如何评测记忆系统在长周期任务上的真实收益。

## 研究挑战

- 记忆质量随时间漂移：错误、过时与冲突记忆的检测与修正。
- 写入 / 遗忘策略的自动化学习，避免记忆膨胀与检索退化。
- 记忆与推理的耦合：何时检索、检索什么、如何融合进当前决策。
- 长周期评测困难：缺少可复现、可量化记忆收益的基准。
- 隐私与安全：跨会话记忆的泄漏、污染与投毒风险。

## 自研项目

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
1. **决策效用选忆**：固定预算下应按对当前决策的边际贡献选忆，而非表面相似度；联合评估冲突、互补、不确定性与未来可访问性，并用反事实或跨轮进展归因收益与代价。
   - [VEL：可验证经验学习](../../updates/2026-12-15/#vel) · 2026-12-15
   - [生成式记忆对齐：下游奖励细粒度归因](../../updates/2026-12-15/#item-168) · 2026-12-15
   - [ImpliRead：请求联合读取隐式记忆](../../updates/2026-12-15/#impliread) · 2026-12-15
   - [ActiViM：主动视觉记忆](../../updates/2026-12-15/#activim) · 2026-12-15
   - [OPSDM：双视角在策略记忆蒸馏](../../updates/2026-12-11/#opsdm) · 2026-12-11
   - [RoboMemo：语义引导式在线记忆](../../updates/2026-12-10/#robomemo) · 2026-12-10
   - [DEC-MEM：反事实去混淆记忆](../../updates/2026-12-10/#dec-mem) · 2026-12-10
   - [RAEM：后见归因式情景记忆](../../updates/2026-12-09/#raem) · 2026-12-09
   - [CORE-MAS：反事实可恢复记忆](../../updates/2026-12-09/#core-mas) · 2026-12-09
   - [Ouroboros：智能体资产生命周期管理](../../updates/2026-12-08/#ouroboros) · 2026-12-08
   - [MEMENTO：重读式无查询缓存压缩](../../updates/2026-12-08/#memento) · 2026-12-08
   - [DejaVuBench：超长程经验学习评测](../../updates/2026-12-08/#dejavubench) · 2026-12-08
   - [NoteTaker：后效奖励驱动记忆更新](../../updates/2026-12-05/#notetaker) · 2026-12-05
   - [MURL：强化学习式视觉记忆更新](../../updates/2026-12-05/#murl) · 2026-12-05
   - [KuaFu-Credit：奖惩解耦逐轮信用分配](../../updates/2026-12-03/#kuafu-credit) · 2026-12-03
   - [Bayesian Graphical Memory：信息增益主动检索](../../updates/2026-12-03/#bayesian-graphical-memory) · 2026-12-03
   - [Vernier：单遍联合证据筛选](../../updates/2026-12-01/#vernier) · 2026-12-01
   - [SoPivot：分支未来驱动社交策略发现](../../updates/2026-12-01/#sopivot) · 2026-12-01
   - [Situated Memory：情境价值驱动的记忆留存](../../updates/2026-12-01/#situated-memory) · 2026-12-01
   - [PQ-MeM：伪查询引导前瞻记忆](../../updates/2026-12-01/#pq-mem) · 2026-12-01
   - [BiDE-Mem：类型化需求引导证据组织](../../updates/2026-11-28/#bide-mem) · 2026-11-28
   - [Leto：效用导向智能体记忆](../../updates/2026-11-26/#leto) · 2026-11-26
   - [XMind：跨记忆反事实复核](../../updates/2026-11-25/#xmind) · 2026-11-25
   - [ReHarness：结果驱动的经验反向修正](../../updates/2026-11-25/#reharness) · 2026-11-25
   - [Memanto：信息论相关性记忆排序](../../updates/2026-11-24/#memanto) · 2026-11-24
   - [F³：形适融经验利用](../../updates/2026-11-20/#item-76) · 2026-11-20
   - [自蒸馏记忆：按模型能力调节记忆量](../../updates/2026-11-20/#item-34) · 2026-11-20
   - [DriftGuard：因果归因式记忆漂移检测](../../updates/2026-11-20/#driftguard) · 2026-11-20
   - [RegimeCouncil：配对证据路由记忆冲突](../../updates/2026-11-18/#regimecouncil) · 2026-11-18
   - [Jetriever：效用驱动记忆检索](../../updates/2026-11-18/#jetriever) · 2026-11-18
   - [Dreaming：选择性记忆与离线纠错](../../updates/2026-11-17/#dreaming) · 2026-11-17
   - [AdMem：期望对齐的程序记忆](../../updates/2026-11-17/#admem) · 2026-11-17
   - [MemCredit：以决策效用优化长程 Web 智能体记忆](../../updates/2026-11-14/#memcredit-web) · 2026-11-14
   - [CoReMem：面向连续编程任务的成本内化记忆框架](../../updates/2026-11-14/#coremem) · 2026-11-14
   - [ACE-RL：基于经验交接强化学习的递归自我改进](../../updates/2026-11-14/#ace-rl) · 2026-11-14
   - [PMR：面向用户个性化记忆更新的细粒度信用分配](../../updates/2026-11-12/#pmr) · 2026-11-12
   - [JCMC：基于雅可比因果效应的持久记忆控制](../../updates/2026-11-12/#jcmc) · 2026-11-12
   - [EARN：冻结 LLM 智能体的测试时适应与路径固化](../../updates/2026-11-12/#earn-llm) · 2026-11-12
   - [Top-k 检索下的记忆价值不可识别](../../updates/2026-11-06/#top-k) · 2026-11-06
   - [长期智能体记忆的任务条件效用评测](../../updates/2026-11-06/#item-80) · 2026-11-06
   - [SPAR：多轮 B2B 销售智能体的经验驱动策略演化](../../updates/2026-11-03/#spar-b2b) · 2026-11-03
   - [OMCE：经验增强智能体的在线记忆演化与元控制](../../updates/2026-11-03/#omce) · 2026-11-03
   - [MemUse：在使用点评估智能体记忆](../../updates/2026-11-03/#memuse) · 2026-11-03
   - [检索即遍历：面向有状态长上下文智能体的价值索引记忆](../../updates/2026-10-30/#item-68) · 2026-10-30
   - [Select-TTT：查询条件化的选择性快速权重更新](../../updates/2026-10-29/#select-ttt) · 2026-10-29
2. **写入期结构化**：写入时完成事件、角色归属、目标约束、协作关系与跨模态证据绑定并保留原文；检索边界可沿共同对象或已发现证据动态扩展，避免固定单元和预摘要丢失细节。
   - [RoMem：角色归属式协作记忆](../../updates/2026-12-12/#romem) · 2026-12-12
   - [LoopWriter：关键点与本体闭环学习](../../updates/2026-12-12/#loopwriter) · 2026-12-12
   - [MGTM：时序局部性树记忆](../../updates/2026-12-10/#mgtm) · 2026-12-10
   - [Nomi-Mem：稀疏稠密记忆自组织](../../updates/2026-12-09/#nomi-mem) · 2026-12-09
   - [DualMem：角色条件化双重记忆](../../updates/2026-12-09/#dualmem) · 2026-12-09
   - [REMMI：检索工具化记忆组织](../../updates/2026-12-08/#remmi) · 2026-12-08
   - [E2Mem：语义边界驱动记忆演化](../../updates/2026-12-05/#e2mem) · 2026-12-05
   - [Schema-Mem：事实图谱式演化记忆](../../updates/2026-12-04/#schema-mem) · 2026-12-04
   - [DriveBlox：代码积木与实例级记忆](../../updates/2026-12-04/#driveblox) · 2026-12-04
   - [Opinion-Target Memory：观点目标式长期记忆](../../updates/2026-12-03/#opinion-target-memory) · 2026-12-03
   - [MemTab：语义分块与无损索引](../../updates/2026-12-03/#memtab) · 2026-12-03
   - [D-ACR：查询时动态对话检索](../../updates/2026-12-03/#d-acr) · 2026-12-03
   - [H-Mem+：源增强分层记忆](../../updates/2026-12-02/#h-mem) · 2026-12-02
   - [MemRR：跨模态指代记忆评测](../../updates/2026-12-01/#memrr) · 2026-12-01
   - [ContextFact：事实上下文记忆](../../updates/2026-11-28/#contextfact) · 2026-11-28
   - [SAG-Mem：证据引导词法扩展](../../updates/2026-11-26/#sag-mem) · 2026-11-26
   - [MXI-MemICL：自检索交互记忆](../../updates/2026-11-25/#mxi-memicl) · 2026-11-25
   - [ReSpaceBench：跨重访空间记忆评测](../../updates/2026-11-24/#respacebench) · 2026-11-24
   - [NavTTT：导航条件式分层参数记忆](../../updates/2026-11-23/#navttt) · 2026-11-23
   - [STARK：事件作边的双图记忆](../../updates/2026-11-20/#stark) · 2026-11-20
   - [MEM-SQL：分层复用历史查询](../../updates/2026-11-17/#mem-sql) · 2026-11-17
   - [Looki 发布第一视角多模态模型系列 Loom](../../updates/2026-11-14/#looki-loom) · 2026-11-14
   - [浙大与联想提出 EM²Mem 事件中心多模态长期记忆方案](../../updates/2026-11-14/#em-mem) · 2026-11-14
   - [SoMem：LLM 智能体自主组织持久记忆](../../updates/2026-11-12/#somem-llm) · 2026-11-12
   - [MedGraph：面向长期医疗对话的患者状态图记忆](../../updates/2026-11-08/#medgraph) · 2026-11-08
   - [LExMem：探索任务长期记忆的图结构基准与框架](../../updates/2026-11-06/#lexmem) · 2026-11-06
   - [openJiuwen AgentMemory上线视听双流长视频记忆](../../updates/2026-11-04/#openjiuwen-agentmemory) · 2026-11-04
   - [TrackMem：追踪长程金融对话中的动态信念](../../updates/2026-11-03/#trackmem) · 2026-11-03
   - [MEMIG：面向抗体优化的自演化结构化记忆](../../updates/2026-11-02/#memig) · 2026-11-02
   - [互补策展与整合驱动的智能体长期记忆](../../updates/2026-10-30/#item-70) · 2026-10-30
   - [TrawMem：面向任务角色自适应工作空间的智能体记忆](../../updates/2026-10-29/#trawmem) · 2026-10-29
   - [ETAMem：面向长期对话智能体的异构记忆解耦与对齐](../../updates/2026-10-29/#etamem) · 2026-10-29
3. **证据溯源与验真**：长期记忆应保留来源、时态、原始证据及执行结果；未验证输出可供当步使用，但跨步复用须经更严格准入，未决假设持续修订，证据不足时拒绝裁决。
   - [DGMA：去相关门控记忆修复](../../updates/2026-12-15/#dgma) · 2026-12-15
   - [ADMIT：证据门控记忆准入](../../updates/2026-12-15/#admit) · 2026-12-15
   - [RSIGames-Play：回执驱动跨局学习](../../updates/2026-12-12/#rsigames-play) · 2026-12-12
   - [GuardMem：风险门控长期记忆](../../updates/2026-12-12/#guardmem) · 2026-12-12
   - [GraphGit：版本化场景图记忆](../../updates/2026-12-12/#graphgit) · 2026-12-12
   - [Vendor Onboarding：长程状态正确性评测](../../updates/2026-12-08/#vendor-onboarding) · 2026-12-08
   - [EBM：证据驱动的信念演化](../../updates/2026-12-08/#ebm) · 2026-12-08
   - [DoubtMem：操作级忠实度奖励](../../updates/2026-12-08/#doubtmem) · 2026-12-08
   - [ESTA-Mem：轨迹编译式可审计记忆](../../updates/2026-12-05/#esta-mem) · 2026-12-05
   - [InsightPro：可溯源领域知识压缩](../../updates/2026-12-02/#insightpro) · 2026-12-02
   - [CRT：确定性共享记忆仲裁](../../updates/2026-12-01/#crt) · 2026-12-01
   - [BECOS：溯源式会话证据记忆](../../updates/2026-12-01/#becos) · 2026-12-01
   - [证书式记忆依赖修复](../../updates/2026-11-30/#item-44) · 2026-11-30
   - [MMMem：任务感知多模态经验固化](../../updates/2026-11-25/#mmmem) · 2026-11-25
   - [lumimax：深度证据链知识网络](../../updates/2026-11-25/#lumimax) · 2026-11-25
   - [ExpGuard：经验风险预测与在线修复](../../updates/2026-11-25/#expguard) · 2026-11-25
   - [Epistemic Guard：收据绑定运行时验证](../../updates/2026-11-23/#epistemic-guard) · 2026-11-23
   - [MemDoctor：分阶段记忆归因修复](../../updates/2026-11-18/#memdoctor) · 2026-11-18
   - [多智能体记忆不一致：事实冲突流失定位](../../updates/2026-11-18/#item-69) · 2026-11-18
   - [Matrix with Steps：外部验真式双层记忆](../../updates/2026-11-17/#matrix-with-steps) · 2026-11-17
   - [CarryOn：源链接证据自适应保留](../../updates/2026-11-16/#carryon) · 2026-11-16
   - [DISCERN：写入时保留、读取时消解的持久化智能体记忆](../../updates/2026-11-14/#discern) · 2026-11-14
   - [世界仍保留错误时，清理智能体历史反而有害](../../updates/2026-11-13/#item-41) · 2026-11-13
   - [WikiTrace：证据关联记忆减少智能体性能退化](../../updates/2026-11-12/#wikitrace) · 2026-11-12
   - [SoMem：LLM 智能体自主组织持久记忆](../../updates/2026-11-12/#somem-llm) · 2026-11-12
   - [MIRIX-2.0：多智能体长期记忆系统](../../updates/2026-11-12/#mirix-2-0) · 2026-11-12
   - [StateGraph：面向长期智能体记忆的依赖感知状态修订](../../updates/2026-11-06/#stategraph) · 2026-11-06
   - [RRE：以演化推理图推进累积式数学研究](../../updates/2026-11-06/#rre) · 2026-11-06
   - [智能体自写交接摘要何时变成无依据指令？](../../updates/2026-11-06/#item-33) · 2026-11-06
   - [MemSteer：从用户历史生成监督信号以优化智能体记忆](../../updates/2026-10-30/#memsteer) · 2026-10-30
   - [ProactMem：面向事件驱动 LLM 智能体的主动记忆](../../updates/2026-10-29/#proactmem-llm) · 2026-10-29
4. **可恢复记忆压缩**：压缩应分离原始证据与可恢复索引，按任务证据分布选择摘要、原文或定长账本，并保留规则身份、参数语义和推理依赖闭包；以证据留存而非压缩率选型。
   - [Ledger：驱逐前写入定长账本](../../updates/2026-12-15/#ledger) · 2026-12-15
   - [上下文压缩：证据留存评测](../../updates/2026-12-15/#item-48) · 2026-12-15
   - [Revision-Ready Memory：规则身份保持式记忆](../../updates/2026-12-12/#revision-ready-memory) · 2026-12-12
   - [AptMem：逐头自适应记忆](../../updates/2026-12-12/#aptmem) · 2026-12-12
   - [ProofKV：完整证据链KV记忆](../../updates/2026-12-10/#proofkv-kv) · 2026-12-10
   - [少量远距键解释上下文增益](../../updates/2026-12-09/#item-27) · 2026-12-09
   - [少数关键记忆解释远程增益](../../updates/2026-12-09/#item-123) · 2026-12-09
   - [Context Bookmarking：可恢复上下文压缩](../../updates/2026-12-09/#context-bookmarking) · 2026-12-09
   - [RefMem：可刷新自适应KV记忆](../../updates/2026-12-08/#refmem-kv) · 2026-12-08
   - [MEMENTO：重读式无查询缓存压缩](../../updates/2026-12-08/#memento) · 2026-12-08
   - [EffiMem：保真与缓存联合优化](../../updates/2026-12-08/#effimem) · 2026-12-08
   - [Self-Context：图式上下文自管理](../../updates/2026-12-03/#self-context) · 2026-12-03
   - [PRISM：递归隐式流记忆](../../updates/2026-12-03/#prism) · 2026-12-03
   - [PheromoneLM：岭回归高阶绑定记忆](../../updates/2026-12-03/#pheromonelm) · 2026-12-03
   - [Paintress：持久高斯外观记忆](../../updates/2026-12-02/#paintress) · 2026-12-02
   - [Stiefel-Tucker Memory：四维立方核快权重记忆](../../updates/2026-12-01/#stiefel-tucker-memory) · 2026-12-01
   - [MMPact：自主多模态上下文压缩](../../updates/2026-12-01/#mmpact) · 2026-12-01
   - [HeadMem：检索头压缩记忆](../../updates/2026-12-01/#headmem) · 2026-12-01
   - [Fast Weights Recurrent Transformer：门控精炼固定KV记忆](../../updates/2026-12-01/#fast-weights-recurrent-transformer-kv) · 2026-12-01
   - [MemJev：定长递归视觉记忆](../../updates/2026-11-30/#memjev) · 2026-11-30
   - [SSA：上下文依赖记忆保留](../../updates/2026-11-26/#ssa) · 2026-11-26
   - [模型自主上下文管理：按需压缩与缓存复用](../../updates/2026-11-26/#item-87) · 2026-11-26
   - [Motion Mamba 2.0：持久记忆式长时控制](../../updates/2026-11-25/#motion-mamba-2-0) · 2026-11-25
   - [Integral DeltaNet：双状态自适应记忆](../../updates/2026-11-25/#integral-deltanet) · 2026-11-25
   - [EvoViM：递归自演化视觉程序](../../updates/2026-11-24/#evovim) · 2026-11-24
   - [Memory Tax：量化记忆重构损耗](../../updates/2026-11-23/#memory-tax) · 2026-11-23
   - [MemOnce：稀疏解码式可扩展记忆](../../updates/2026-11-23/#memonce) · 2026-11-23
   - [MemFolder：结构引导记忆折叠](../../updates/2026-11-20/#memfolder) · 2026-11-20
   - [GrepMem：无损免索引长期记忆](../../updates/2026-11-20/#grepmem) · 2026-11-20
   - [MoE-Context：按需分块上下文掩码](../../updates/2026-11-19/#moe-context) · 2026-11-19
   - [KV-LTM：会话KV缓存长期记忆](../../updates/2026-11-18/#kv-ltm-kv) · 2026-11-18
   - [RecMem：递归式推荐记忆压缩](../../updates/2026-11-16/#recmem) · 2026-11-16
   - [Folio：面向长程智能体的可恢复多分辨率上下文折叠](../../updates/2026-11-14/#folio) · 2026-11-14
   - [CoMem：面向选择性上下文压缩的对比记忆学习](../../updates/2026-11-14/#comem) · 2026-11-14
   - [双层对话记忆的压缩、衰减与强化：对比 RAG 的配对评测](../../updates/2026-11-12/#rag) · 2026-11-12
   - [MIRIX-2.0：多智能体长期记忆系统](../../updates/2026-11-12/#mirix-2-0) · 2026-11-12
   - [MaxIM：基于强化学习的最大信息增量摘要](../../updates/2026-11-12/#maxim) · 2026-11-12
   - [HiMEM：面向3D场景VLA模型的仿海马记忆管理](../../updates/2026-11-12/#himem-3d-vla) · 2026-11-12
   - [增强压缩式 AI 智能体记忆的局部与全局结构](../../updates/2026-11-08/#item-31) · 2026-11-08
   - [长期智能体记忆的任务条件效用评测](../../updates/2026-11-06/#item-80) · 2026-11-06
   - [无需长上下文：频繁压缩与语义状态空间模型](../../updates/2026-11-06/#item-50) · 2026-11-06
   - [Anchor：跨层循环状态增强长上下文检索](../../updates/2026-11-06/#anchor) · 2026-11-06
   - [Falcon快速权重注意力实现持续学习](../../updates/2026-11-02/#falcon) · 2026-11-02
5. **版本感知更新**：记忆更新须管理版本、适用边界、强度与期限，并让结构与内容双向校验；变化时重验时间前提，按内容键和依赖路径选择性失效并局部修复。
   - [LangState：多语记忆纠错评测](../../updates/2026-12-15/#langstate) · 2026-12-15
   - [Delta-Softmax Attention：键选择性擦除](../../updates/2026-12-15/#delta-softmax-attention) · 2026-12-15
   - [Cell Cache（C²）：可寻址单元更新记忆](../../updates/2026-12-15/#cell-cache-c) · 2026-12-15
   - [撤源后LLM记忆：依赖追踪式定向失效](../../updates/2026-12-12/#llm) · 2026-12-12
   - [GraphGit：版本化场景图记忆](../../updates/2026-12-12/#graphgit) · 2026-12-12
   - [FDABench2：数据空间学习评测](../../updates/2026-12-12/#fdabench2) · 2026-12-12
   - [post-graph-rag：持续衰减式记忆治理](../../updates/2026-12-10/#post-graph-rag) · 2026-12-10
   - [The Hegel Machine：假设谱系式递归改进](../../updates/2026-12-09/#the-hegel-machine) · 2026-12-09
   - [SOMem：模式与内容联合维护](../../updates/2026-12-09/#somem) · 2026-12-09
   - [Exact-Diff：解耦擦写扩展记忆容量](../../updates/2026-12-09/#exact-diff) · 2026-12-09
   - [EDGAR：经验图引导执行恢复](../../updates/2026-12-09/#edgar) · 2026-12-09
   - [WebArena-Drift：漂移记忆评测与修复](../../updates/2026-12-08/#webarena-drift) · 2026-12-08
   - [Ouroboros：智能体资产生命周期管理](../../updates/2026-12-08/#ouroboros) · 2026-12-08
   - [情境适用性建模：四维偏好记忆检索](../../updates/2026-12-08/#item-63) · 2026-12-08
   - [GRC：残差闭包统一持续学习](../../updates/2026-12-05/#grc) · 2026-12-05
   - [DUNE：证据图传播式派生记忆更新](../../updates/2026-12-05/#dune) · 2026-12-05
   - [EmbodiEvo：关系感知的经验持续演化](../../updates/2026-12-04/#embodievo) · 2026-12-04
   - [Continual Orchestration Bench：策略变更下持续编排评测](../../updates/2026-12-03/#continual-orchestration-bench) · 2026-12-03
   - [WMem：世界模型驱动记忆更新](../../updates/2026-12-01/#wmem) · 2026-12-01
   - [PRISM：个性化双记忆自进化](../../updates/2026-12-01/#prism) · 2026-12-01
   - [DCM：派生证书式记忆校验](../../updates/2026-12-01/#dcm) · 2026-12-01
   - [CulSTAR：动态文化记忆抑制漂移](../../updates/2026-12-01/#culstar) · 2026-12-01
   - [AutoPersona：持续个性化注入](../../updates/2026-12-01/#autopersona) · 2026-12-01
   - [MERIT：经验引导的个性化说服记忆](../../updates/2026-11-28/#merit) · 2026-11-28
   - [TASK Memory：激活引导与知识编辑记忆](../../updates/2026-11-26/#task-memory) · 2026-11-26
   - [RoboLiveMem：动静态配对记忆评测](../../updates/2026-11-25/#robolivemem) · 2026-11-25
   - [MemMend：选择性记忆答案修订](../../updates/2026-11-20/#memmend) · 2026-11-20
   - [参数记忆：可控持久与衰减](../../updates/2026-11-20/#item-63) · 2026-11-20
   - [HabitusMem：信念式动态偏好记忆](../../updates/2026-11-20/#habitusmem) · 2026-11-20
   - [RegimeCouncil：配对证据路由记忆冲突](../../updates/2026-11-18/#regimecouncil) · 2026-11-18
   - [选择性维护：运行时修复过时技能](../../updates/2026-11-18/#item-33) · 2026-11-18
   - [Experience Rot：静默变更引发经验腐化](../../updates/2026-11-18/#experience-rot) · 2026-11-18
   - [StaleBench：隔离陈旧检索并量化修复成本](../../updates/2026-11-17/#stalebench) · 2026-11-17
   - [ReHarness：反向修订式持续学习](../../updates/2026-11-17/#reharness) · 2026-11-17
   - [场景记忆选择性更新](../../updates/2026-11-17/#item-85) · 2026-11-17
   - [UAPM：从未来交互学习的不确定性感知动态用户画像](../../updates/2026-11-12/#uapm) · 2026-11-12
   - [TransMem：面向演化式个人记忆的转变感知检索](../../updates/2026-11-12/#transmem) · 2026-11-12
   - [LiveAsset：从纠正性交互学习意图资产以控制智能体运行](../../updates/2026-11-12/#liveasset) · 2026-11-12
   - [StateGraph：面向长期智能体记忆的依赖感知状态修订](../../updates/2026-11-06/#stategraph) · 2026-11-06
   - [ReScopeBench：演化环境中的智能体经验生命周期评测](../../updates/2026-11-06/#rescopebench) · 2026-11-06
   - [MemShift：分离个人记忆的变更检测与修复评测](../../updates/2026-11-06/#memshift) · 2026-11-06
   - [主动式 LLM 智能体的前瞻记忆](../../updates/2026-11-06/#llm-2) · 2026-11-06
   - [TrackMem：追踪长程金融对话中的动态信念](../../updates/2026-11-03/#trackmem) · 2026-11-03
   - [StreamVibe：面向意图演变的主动式视频智能体](../../updates/2026-10-29/#streamvibe) · 2026-10-29
   - [HABIT-Bench：评估智能体从长期弱证据中归纳用户习惯](../../updates/2026-10-29/#habit-bench) · 2026-10-29
6. **技能化经验复用**：技能须保留可执行实例及其证据，再抽象执行顺序、纠错、适用前提与交接条件；按当前状态筛选或改写，沿“实例—行为—结果”归因，验收后固化并允许回退。
   - [VEL：可验证经验学习](../../updates/2026-12-15/#vel) · 2026-12-15
   - [ExperienceCompiler：可验证实例驱动经验编译](../../updates/2026-12-15/#experiencecompiler) · 2026-12-15
   - [DxSkill：反馈驱动临床技能演化](../../updates/2026-12-15/#dxskill) · 2026-12-15
   - [BoP：可执行样例记忆复用](../../updates/2026-12-15/#bop) · 2026-12-15
   - [RSIGames-Play：回执驱动跨局学习](../../updates/2026-12-12/#rsigames-play) · 2026-12-12
   - [FDABench2：数据空间学习评测](../../updates/2026-12-12/#fdabench2) · 2026-12-12
   - [B-MEM：信念驱动技能适配](../../updates/2026-12-12/#b-mem) · 2026-12-12
   - [SACD：因果图发现技能归因](../../updates/2026-12-11/#sacd) · 2026-12-11
   - [ExperienceReaderBench：经验规则应用诊断](../../updates/2026-12-11/#experiencereaderbench) · 2026-12-11
   - [Forth-and-Back：反向失败归因](../../updates/2026-12-09/#forth-and-back) · 2026-12-09
   - [SnowBall：执行经验递归复用](../../updates/2026-12-08/#snowball) · 2026-12-08
   - [SkillRSI：技能编排预编译](../../updates/2026-12-08/#skillrsi) · 2026-12-08
   - [S-Code：验证经验与共享技能](../../updates/2026-12-08/#s-code) · 2026-12-08
   - [EvoRepair：跨漏洞经验复用](../../updates/2026-12-08/#evorepair) · 2026-12-08
   - [AscendLLM：经验驱动内核后训练](../../updates/2026-12-08/#ascendllm) · 2026-12-08
   - [Pass-Critic：阶段语义评判与双记忆](../../updates/2026-12-05/#pass-critic) · 2026-12-05
   - [TapMem：边界感知式流程路由](../../updates/2026-12-03/#tapmem) · 2026-12-03
   - [MOV-Evol：成熟编排式程序记忆演化](../../updates/2026-12-03/#mov-evol) · 2026-12-03
   - [E2SG：经验驱动流式纠错](../../updates/2026-12-03/#e2sg) · 2026-12-03
   - [SuperNav-1.5：结构化空间记忆](../../updates/2026-12-01/#supernav-1-5) · 2026-12-01
   - [SkillACE：自适应错误分类技能演化](../../updates/2026-12-01/#skillace) · 2026-12-01
   - [Skill-Venus：按需技能检索](../../updates/2026-12-01/#skill-venus) · 2026-12-01
   - [RecurNav：递归演化时空记忆](../../updates/2026-12-01/#recurnav) · 2026-12-01
   - [LifecycleSkillBench：坐标引导技能更新](../../updates/2026-12-01/#lifecycleskillbench) · 2026-12-01
   - [Procedure Memory：情节驱动的程序记忆](../../updates/2026-11-26/#procedure-memory) · 2026-11-26
   - [MetaDecomp：程序记忆驱动自适应分解](../../updates/2026-11-26/#metadecomp) · 2026-11-26
   - [EGSE：证据溯源式技能演化](../../updates/2026-11-26/#egse) · 2026-11-26
   - [SpatialCraft：经验技能双流自进化](../../updates/2026-11-25/#spatialcraft) · 2026-11-25
   - [MXI-MemICL：自检索交互记忆](../../updates/2026-11-25/#mxi-memicl) · 2026-11-25
   - [HyperHarness：历史驱动的个性化脚手架生成](../../updates/2026-11-24/#hyperharness) · 2026-11-24
   - [Embodied-Harness：经验驱动脚手架自改进](../../updates/2026-11-23/#embodied-harness) · 2026-11-23
   - [StarTV-Agent：快慢双路工具编排](../../updates/2026-11-21/#startv-agent) · 2026-11-21
   - [F³：形适融经验利用](../../updates/2026-11-20/#item-76) · 2026-11-20
   - [Brain：会话驱动的个性化技能演化](../../updates/2026-11-20/#brain) · 2026-11-20
   - [OpenKAGE：知识共享式群体演化](../../updates/2026-11-19/#openkage) · 2026-11-19
   - [BRIDGE：极简检索记忆](../../updates/2026-11-18/#bridge) · 2026-11-18
   - [SIM：自改进记忆支持持续递归优化](../../updates/2026-11-17/#sim) · 2026-11-17
   - [MEM-SQL：分层复用历史查询](../../updates/2026-11-17/#mem-sql) · 2026-11-17
   - [HyperSkill：基于超图技能库演化的免训练全模态 GRPO](../../updates/2026-11-13/#hyperskill-grpo) · 2026-11-13
   - [WICL：面向智能体机器人操作的世界上下文学习](../../updates/2026-11-12/#wicl) · 2026-11-12
   - [Synapse-Control：以轻量运行时控制激活智能体经验](../../updates/2026-11-12/#synapse-control) · 2026-11-12
   - [SMO：将自然语言技能编译为可复用状态-操作-结果图](../../updates/2026-11-12/#smo) · 2026-11-12
   - [openJiuwen发布TTSE双轨经验学习框架](../../updates/2026-11-12/#openjiuwen-ttse) · 2026-11-12
   - [LiveAsset：从纠正性交互学习意图资产以控制智能体运行](../../updates/2026-11-12/#liveasset) · 2026-11-12
   - [KnowEvo：面向蛋白质优化的知识演化框架](../../updates/2026-11-12/#knowevo) · 2026-11-12
   - [Decision Context：智能体持久化行为学习](../../updates/2026-11-12/#decision-context) · 2026-11-12
   - [CPU-ARC：可在 CPU 上复用的智能体推理缓存](../../updates/2026-11-12/#cpu-arc-cpu) · 2026-11-12
   - [Evolver：将智能体探索转化为持续演化能力](../../updates/2026-11-08/#evolver) · 2026-11-08
   - [Auto-Robotist：用可复用经验驱动机器人协同设计](../../updates/2026-11-08/#auto-robotist) · 2026-11-08
   - [WASP-Mem：智能体自主组织过程记忆，人类专注失败诊断](../../updates/2026-11-06/#wasp-mem) · 2026-11-06
   - [MDSKILL：多视图蒸馏实现技能记忆内化与智能体自进化](../../updates/2026-11-06/#mdskill) · 2026-11-06
   - [HTCE：受同胚启发的跨场景导航经验规范化与复用](../../updates/2026-11-06/#htce) · 2026-11-06
   - [EvoGuard：缓解在线技能演化中的性能退化](../../updates/2026-11-05/#evoguard) · 2026-11-05
   - [SPAR：多轮 B2B 销售智能体的经验驱动策略演化](../../updates/2026-11-03/#spar-b2b) · 2026-11-03
   - [MEMIG：面向抗体优化的自演化结构化记忆](../../updates/2026-11-02/#memig) · 2026-11-02
   - [TAM：以任务推进状态与监督增强 GUI 智能体能力](../../updates/2026-10-29/#tam-gui) · 2026-10-29
7. **情境分区防遗忘**：持续学习应先识别情境或动力学，以共享和专属模块隔离更新；训练须保留连续会话并回放成功轨迹，失败轨迹应隔离提炼边界。
   - [SE-JEPA：分域巩固式世界模型自进化](../../updates/2026-12-02/#se-jepa) · 2026-12-02
   - [No Reset：无重置序列强化学习](../../updates/2026-12-01/#no-reset) · 2026-12-01
   - [失败成本：错误历史的持续代价](../../updates/2026-12-01/#item-214) · 2026-12-01
   - [EvoMoSkill：信用分配式技能演化](../../updates/2026-11-30/#evomoskill) · 2026-11-30
   - [Endogenous Forgetting：成功轨迹回放抑制遗忘](../../updates/2026-11-30/#endogenous-forgetting) · 2026-11-30
   - [DualPM：双极性记忆定期维护](../../updates/2026-11-26/#dualpm) · 2026-11-26
   - [ENA：物理索引式专家记忆](../../updates/2026-11-18/#ena) · 2026-11-18
   - [R2A：成败记忆驱动在线适应](../../updates/2026-11-17/#r2a) · 2026-11-17
   - [SPIRE：基于情境推断与因果运动基元复用的具身持续学习](../../updates/2026-11-13/#spire) · 2026-11-13
   - [ReScopeBench：演化环境中的智能体经验生命周期评测](../../updates/2026-11-06/#rescopebench) · 2026-11-06
   - [Meta提出路由式持续学习架构Routed CL](../../updates/2026-11-03/#meta-routed-cl) · 2026-11-03
8. **双时标记忆协同**：易变状态与保真证据宜留在外部快记忆，稳定规律可固化为慢状态或参数；复用预训练参数作快记忆可能被能力保护抑制，须隔离验证实际利用并仲裁冲突。
   - [In-Place TTT：快权重利用受限](../../updates/2026-12-15/#in-place-ttt) · 2026-12-15
   - [R³-LoRA：LoRA方向动态重配](../../updates/2026-12-12/#r-lora-lora) · 2026-12-12
   - [HeCo：快慢赫布状态记忆](../../updates/2026-12-12/#heco) · 2026-12-12
   - [EnMem：显隐分离式直觉记忆](../../updates/2026-12-09/#enmem) · 2026-12-09
   - [CompactSkills：压缩技能的潜层操控](../../updates/2026-12-08/#compactskills) · 2026-12-08
   - [Mem-∞：测试时演化记忆嵌入](../../updates/2026-12-05/#mem) · 2026-12-05
   - [MeT：独立扩展视觉记忆](../../updates/2026-12-02/#met) · 2026-12-02
   - [TeachRSI²：师导双环视觉关系学习](../../updates/2026-12-01/#teachrsi) · 2026-12-01
   - [TIMA：测试时潜在记忆内化](../../updates/2026-11-30/#tima) · 2026-11-30
   - [TASK Memory：激活引导与知识编辑记忆](../../updates/2026-11-26/#task-memory) · 2026-11-26
   - [MMMem：任务感知多模态经验固化](../../updates/2026-11-25/#mmmem) · 2026-11-25
   - [VaW：视频编译为权重记忆](../../updates/2026-11-24/#vaw) · 2026-11-24
   - [MemT-1.0-Pro：记忆原生模型](../../updates/2026-11-24/#memt-1-0-pro) · 2026-11-24
   - [MemOnce：稀疏解码式可扩展记忆](../../updates/2026-11-23/#memonce) · 2026-11-23
   - [参数记忆：可控持久与衰减](../../updates/2026-11-20/#item-63) · 2026-11-20
   - [BiSpace：双空间解耦知识编辑](../../updates/2026-11-20/#bispace) · 2026-11-20
   - [KV-LTM：会话KV缓存长期记忆](../../updates/2026-11-18/#kv-ltm-kv) · 2026-11-18
   - [Microfitting：文档隔离式缓存适配](../../updates/2026-11-17/#microfitting) · 2026-11-17
   - [CLAM：单次前向权重记忆固化](../../updates/2026-11-17/#clam) · 2026-11-17
   - [Recursive SALM：基于持久潜在状态的预训练语言模型适配](../../updates/2026-11-14/#recursive-salm) · 2026-11-14
   - [PriorSplit：外部顺序记忆与在策略自蒸馏驱动的自进化 VLM 智能体](../../updates/2026-11-14/#priorsplit-vlm) · 2026-11-14
   - [MindMem：心理状态驱动的长期角色对话记忆](../../updates/2026-11-14/#mindmem) · 2026-11-14
   - [SCALE：小模型优先的概念抽象与 LLM 引导经验内化](../../updates/2026-11-12/#scale-llm) · 2026-11-12
   - [ENGRAM：通过验证式巩固将智能体经验内化为权重](../../updates/2026-11-12/#engram) · 2026-11-12
   - [CPU-ARC：可在 CPU 上复用的智能体推理缓存](../../updates/2026-11-12/#cpu-arc-cpu) · 2026-11-12
   - [Route to Remember：LLM 智能体的自适应记忆选择](../../updates/2026-11-06/#route-to-remember-llm) · 2026-11-06
   - [MDSKILL：多视图蒸馏实现技能记忆内化与智能体自进化](../../updates/2026-11-06/#mdskill) · 2026-11-06
   - [Falcon快速权重注意力实现持续学习](../../updates/2026-11-02/#falcon) · 2026-11-02
   - [Google 为大模型引入「睡眠」机制，缓解灾难性遗忘](../../updates/2026-10-30/#google) · 2026-10-30
   - [TTME：测试时记忆演化以更低成本助力科学发现](../../updates/2026-10-29/#ttme) · 2026-10-29
   - [Select-TTT：查询条件化的选择性快速权重更新](../../updates/2026-10-29/#select-ttt) · 2026-10-29
9. **记忆策略自动优化**：记忆策略可联合学习、程序搜索或分别蒸馏；单样本优化宜聚合跨轮重复错误降噪，脚手架须随失效模式演化，组合前验证接口。
   - [HarnessKG：知识超图记忆演化](../../updates/2026-12-15/#harnesskg) · 2026-12-15
   - [OPSDM：双视角在策略记忆蒸馏](../../updates/2026-12-11/#opsdm) · 2026-12-11
   - [MEMO：误差记忆驱动提示优化](../../updates/2026-12-11/#memo) · 2026-12-11
   - [RSI 2026：递归改进机制年度综述](../../updates/2026-12-09/#rsi-2026) · 2026-12-09
   - [MemRx：探针感知的记忆路由](../../updates/2026-12-08/#memrx) · 2026-12-08
   - [MemRSI：递归策略脚手架共演](../../updates/2026-12-01/#memrsi) · 2026-12-01
   - [定向监督激活线性注意力召回](../../updates/2026-11-28/#item-23) · 2026-11-28
   - [Knowledge-Base Gradient Descent：问答驱动知识库重构](../../updates/2026-11-26/#knowledge-base-gradient-descent) · 2026-11-26
   - [HoMe：评测驱动的记忆脚手架优化](../../updates/2026-11-26/#home) · 2026-11-26
   - [独立蒸馏记忆检索策略](../../updates/2026-11-25/#item-105) · 2026-11-25
   - [EvoDisco：策略发现式记忆演化](../../updates/2026-11-18/#evodisco) · 2026-11-18
   - [MAPE：通过程序进化发现高效智能体记忆设计](../../updates/2026-11-14/#mape) · 2026-11-14
   - [ACE-RL：基于经验交接强化学习的递归自我改进](../../updates/2026-11-14/#ace-rl) · 2026-11-14
   - [SciMARS：面向闭环科学发现的多智能体递归自我改进](../../updates/2026-11-12/#scimars) · 2026-11-12
   - [PMR：面向用户个性化记忆更新的细粒度信用分配](../../updates/2026-11-12/#pmr) · 2026-11-12
   - [MaxIM：基于强化学习的最大信息增量摘要](../../updates/2026-11-12/#maxim) · 2026-11-12
   - [KnowEvo：面向蛋白质优化的知识演化框架](../../updates/2026-11-12/#knowevo) · 2026-11-12
   - [HiMEM：面向3D场景VLA模型的仿海马记忆管理](../../updates/2026-11-12/#himem-3d-vla) · 2026-11-12
   - [CAMP-II：通过在策略蒸馏释放文件操作的长期记忆潜力](../../updates/2026-11-12/#camp-ii) · 2026-11-12
   - [长程角色扮演对话的递归自我改进](../../updates/2026-11-08/#item-53) · 2026-11-08
   - [Axis-LoRA：面向个人记忆检索的多轴嵌入适配](../../updates/2026-11-08/#axis-lora) · 2026-11-08
   - [Recursa：递归自我改进的基础模型系统](../../updates/2026-11-06/#recursa) · 2026-11-06
   - [EvoGroup：面向共享上下文群体智能体的自演化脚手架](../../updates/2026-11-06/#evogroup) · 2026-11-06
   - [SPAR：多轮 B2B 销售智能体的经验驱动策略演化](../../updates/2026-11-03/#spar-b2b) · 2026-11-03
   - [OMCE：经验增强智能体的在线记忆演化与元控制](../../updates/2026-11-03/#omce) · 2026-11-03
   - [MemEvolve：智能体记忆架构的元进化](../../updates/2026-11-02/#memevolve) · 2026-11-02
   - [MoLRSI：面向分子发现的递归自我改进智能体](../../updates/2026-10-30/#molrsi) · 2026-10-30
   - [MemSteer：从用户历史生成监督信号以优化智能体记忆](../../updates/2026-10-30/#memsteer) · 2026-10-30
10. **成本内化决策**：记忆策略应联合优化成功率、步骤、词元、延迟和服务成本；可按命中延迟构建并复用缓存，在服务空档验收后固化，持续校准资源调度。
    - [RedRSI-RL：记忆工作流与运行时共设计](../../updates/2026-12-15/#redrsi-rl) · 2026-12-15
    - [Build on Recall：按需构建与前缀复用](../../updates/2026-12-15/#build-on-recall) · 2026-12-15
    - [BubbleTune：服务空闲算力蒸馏经验](../../updates/2026-12-15/#bubbletune) · 2026-12-15
    - [Threshold-able Hybrid Search：稀有元数据加权拒答](../../updates/2026-12-09/#threshold-able-hybrid-search) · 2026-12-09
    - [FlashMEM：按需取证与KV复用](../../updates/2026-12-09/#flashmem-kv) · 2026-12-09
    - [RefMem：可刷新自适应KV记忆](../../updates/2026-12-08/#refmem-kv) · 2026-12-08
    - [EffiMem：保真与缓存联合优化](../../updates/2026-12-08/#effimem) · 2026-12-08
    - [SQE：低置信查询选择性扩展](../../updates/2026-12-01/#sqe) · 2026-12-01
    - [ReflexMem：快速验证式具身记忆](../../updates/2026-12-01/#reflexmem) · 2026-12-01
    - [GistPilot：用户轨迹引导的自适应记忆访问](../../updates/2026-12-01/#gistpilot) · 2026-12-01
    - [模型自主上下文管理：按需压缩与缓存复用](../../updates/2026-11-26/#item-87) · 2026-11-26
    - [DMC-5：双模型缓存感知压缩](../../updates/2026-11-25/#dmc-5) · 2026-11-25
    - [MemT-1.0-Pro：记忆原生模型](../../updates/2026-11-24/#memt-1-0-pro) · 2026-11-24
    - [HyperHarness：历史驱动的个性化脚手架生成](../../updates/2026-11-24/#hyperharness) · 2026-11-24
    - [Memory Tax：量化记忆重构损耗](../../updates/2026-11-23/#memory-tax) · 2026-11-23
    - [MemOnce：稀疏解码式可扩展记忆](../../updates/2026-11-23/#memonce) · 2026-11-23
    - [StarTV-Agent：快慢双路工具编排](../../updates/2026-11-21/#startv-agent) · 2026-11-21
    - [RAA：分辨率式记忆注意](../../updates/2026-11-20/#raa) · 2026-11-20
    - [MemMend：选择性记忆答案修订](../../updates/2026-11-20/#memmend) · 2026-11-20
    - [MemFolder：结构引导记忆折叠](../../updates/2026-11-20/#memfolder) · 2026-11-20
    - [KV-LTM：会话KV缓存长期记忆](../../updates/2026-11-18/#kv-ltm-kv) · 2026-11-18
    - [TokenEconomizer：仓库经验驱动降本](../../updates/2026-11-17/#tokeneconomizer) · 2026-11-17
    - [Folio：面向长程智能体的可恢复多分辨率上下文折叠](../../updates/2026-11-14/#folio) · 2026-11-14
    - [CoReMem：面向连续编程任务的成本内化记忆框架](../../updates/2026-11-14/#coremem) · 2026-11-14
    - [WAAC：面向工作流的智能体轨迹压缩](../../updates/2026-11-12/#waac) · 2026-11-12
    - [SCALE：小模型优先的概念抽象与 LLM 引导经验内化](../../updates/2026-11-12/#scale-llm) · 2026-11-12
    - [HiVe-Mem：横向扩展与纵向证据组合的多模态智能体记忆](../../updates/2026-11-12/#hive-mem) · 2026-11-12
    - [ENGRAM：通过验证式巩固将智能体经验内化为权重](../../updates/2026-11-12/#engram) · 2026-11-12
    - [CPU-ARC：可在 CPU 上复用的智能体推理缓存](../../updates/2026-11-12/#cpu-arc-cpu) · 2026-11-12
    - [QRAE：面向深度搜索智能体的查询相关注意力熵上下文压缩](../../updates/2026-11-08/#qrae) · 2026-11-08
    - [SUMONE：即插即用智能体记忆摘要器](../../updates/2026-11-06/#sumone) · 2026-11-06
    - [ModelBlaster：跨模型、内核与硬件后端的学习增强优化智能体](../../updates/2026-11-06/#modelblaster) · 2026-11-06
    - [无需长上下文：频繁压缩与语义状态空间模型](../../updates/2026-11-06/#item-50) · 2026-11-06
    - [openJiuwen AgentMemory上线视听双流长视频记忆](../../updates/2026-11-04/#openjiuwen-agentmemory) · 2026-11-04
    - [OMCE：经验增强智能体的在线记忆演化与元控制](../../updates/2026-11-03/#omce) · 2026-11-03
    - [Meta提出路由式持续学习架构Routed CL](../../updates/2026-11-03/#meta-routed-cl) · 2026-11-03
    - [MemEvolve：智能体记忆架构的元进化](../../updates/2026-11-02/#memevolve) · 2026-11-02
    - [检索即遍历：面向有状态长上下文智能体的价值索引记忆](../../updates/2026-10-30/#item-68) · 2026-10-30
    - [单一紧凑解码器联合决策辅助时机与记忆提示生成](../../updates/2026-10-30/#item-31) · 2026-10-30
    - [CORAL：面向长程智能体的认知资源自分配](../../updates/2026-10-30/#coral) · 2026-10-30
    - [TTME：测试时记忆演化以更低成本助力科学发现](../../updates/2026-10-29/#ttme) · 2026-10-29
    - [Memory Tax：剖析智能体记忆的净价值](../../updates/2026-10-29/#memory-tax) · 2026-10-29
    - [ETAMem：面向长期对话智能体的异构记忆解耦与对齐](../../updates/2026-10-29/#etamem) · 2026-10-29
11. **跨模型记忆接口**：将经验状态与宿主模型解耦，并记录结构变更的理由、效果、适配边界和验证环境，可使长期记忆跨数据集与模型迁移而无需重建。
    - [HarnessKG：知识超图记忆演化](../../updates/2026-12-15/#harnesskg) · 2026-12-15
    - [SIM：问题分组式自改进记忆](../../updates/2026-12-04/#sim) · 2026-12-04
    - [SIM：经验记忆驱动持续改进](../../updates/2026-11-26/#sim) · 2026-11-26
    - [Engram：异构调优的多阶段记忆](../../updates/2026-11-24/#engram) · 2026-11-24
    - [Memory Tax：量化记忆重构损耗](../../updates/2026-11-23/#memory-tax) · 2026-11-23
    - [OpenKAGE：知识共享式群体演化](../../updates/2026-11-19/#openkage) · 2026-11-19
    - [认知共生体：关系可迁移的终身增强](../../updates/2026-11-19/#item-1) · 2026-11-19
    - [SIM：自改进记忆支持持续递归优化](../../updates/2026-11-17/#sim) · 2026-11-17
    - [MIGRO：跨模型可移植的解耦长期记忆系统](../../updates/2026-11-13/#migro) · 2026-11-13
    - [WICL：面向智能体机器人操作的世界上下文学习](../../updates/2026-11-12/#wicl) · 2026-11-12
    - [SimplEvo：通过文本记忆演化提升具身智能体](../../updates/2026-11-12/#simplevo) · 2026-11-12
    - [SUMONE：即插即用智能体记忆摘要器](../../updates/2026-11-06/#sumone) · 2026-11-06
    - [ModelBlaster：跨模型、内核与硬件后端的学习增强优化智能体](../../updates/2026-11-06/#modelblaster) · 2026-11-06
12. **评测链路校准**：记忆评测应固定证据，分解写入—保留—检索—使用—执行，用反事实配对与通路隔离定位失效。还须追踪未变事实、更新时间边界；具身任务以物理结果验真。
    - [Notes to Self：自写记忆效应解耦](../../updates/2026-12-15/#notes-to-self) · 2026-12-15
    - [LangState：多语记忆纠错评测](../../updates/2026-12-15/#langstate) · 2026-12-15
    - [上下文压缩：证据留存评测](../../updates/2026-12-15/#item-48) · 2026-12-15
    - [CW-KDN：协方差白化递归记忆](../../updates/2026-12-15/#cw-kdn) · 2026-12-15
    - [Beyond Recall：细粒度多模态记忆评测](../../updates/2026-12-15/#beyond-recall) · 2026-12-15
    - [Attention Spoils Recurrence：反转注意力与递归记忆角色](../../updates/2026-12-15/#attention-spoils-recurrence) · 2026-12-15
    - [Robot Daily Exam：跨日自改进机器人评测](../../updates/2026-12-11/#robot-daily-exam) · 2026-12-11
    - [CATCH：反事实轨迹上下文评测](../../updates/2026-12-11/#catch) · 2026-12-11
    - [S²Mem：稀疏线索决策记忆](../../updates/2026-12-09/#s-mem) · 2026-12-09
    - [WebArena-Drift：漂移记忆评测与修复](../../updates/2026-12-08/#webarena-drift) · 2026-12-08
    - [Vendor Onboarding：长程状态正确性评测](../../updates/2026-12-08/#vendor-onboarding) · 2026-12-08
    - [PokéWorld：状态延续与成对滚动训练](../../updates/2026-12-08/#pok-world) · 2026-12-08
    - [LifeTrail：真实生活轨迹智能体评测](../../updates/2026-12-08/#lifetrail) · 2026-12-08
    - [EdgeRock-4B：恒定记忆混合推理审计](../../updates/2026-12-08/#edgerock-4b) · 2026-12-08
    - [DejaVuBench：超长程经验学习评测](../../updates/2026-12-08/#dejavubench) · 2026-12-08
    - [Beyond Source Records：智能体记忆控制评测](../../updates/2026-12-08/#beyond-source-records) · 2026-12-08
    - [WBench-Long：小时级交互世界模型评测](../../updates/2026-12-05/#wbench-long) · 2026-12-05
    - [PuzzleMixEscape：探索推理行动解耦评测](../../updates/2026-12-05/#puzzlemixescape) · 2026-12-05
    - [PantryBenchGen：真实订单生成记忆评测](../../updates/2026-12-05/#pantrybenchgen) · 2026-12-05
    - [DC-Bench：决策关键记忆评测](../../updates/2026-12-03/#dc-bench) · 2026-12-03
    - [H-Mem+：源增强分层记忆](../../updates/2026-12-02/#h-mem) · 2026-12-02
    - [EmbodiedExploreGym：探索交互记忆评测](../../updates/2026-12-02/#embodiedexploregym) · 2026-12-02
    - [WM-Bench：分阶段诊断工作记忆](../../updates/2026-12-01/#wm-bench) · 2026-12-01
    - [R²-MobileMemory：动静分离记忆评测](../../updates/2026-12-01/#r-mobilememory) · 2026-12-01
    - [OmniMemBench：全模态长期记忆评测](../../updates/2026-12-01/#omnimembench) · 2026-12-01
    - [JARVIS-Bench：长程真实用户个性化评测](../../updates/2026-12-01/#jarvis-bench) · 2026-12-01
    - [MemRU：视觉记忆先读后用](../../updates/2026-11-26/#memru) · 2026-11-26
    - [RoboLiveMem：动静态配对记忆评测](../../updates/2026-11-25/#robolivemem) · 2026-11-25
    - [Memory Tax：量化记忆重构损耗](../../updates/2026-11-23/#memory-tax) · 2026-11-23
    - [GroupAssistBench：群聊记忆使用评测](../../updates/2026-11-23/#groupassistbench) · 2026-11-23
    - [CompAct-Bench：工作上下文压缩评测](../../updates/2026-11-20/#compact-bench) · 2026-11-20
    - [ChronoDossier：长档案式时序记忆评测](../../updates/2026-11-20/#chronodossier) · 2026-11-20
    - [One Run Is Not Enough：配对校准记忆增益](../../updates/2026-11-17/#one-run-is-not-enough) · 2026-11-17
    - [LoCoMo：提示与评判器敏感性审计](../../updates/2026-11-17/#locomo) · 2026-11-17
    - [Conversation ESAA 中的智能体记忆整合：RRR 能与不能解释什么](../../updates/2026-11-14/#conversation-esaa-rrr) · 2026-11-14
    - [双层对话记忆的压缩、衰减与强化：对比 RAG 的配对评测](../../updates/2026-11-12/#rag) · 2026-11-12
    - [不充分历史下的正确答案：智能体记忆评测对照研究](../../updates/2026-11-12/#item-121) · 2026-11-12
    - [EviCover：诊断长期对话记忆中的证据集丢失](../../updates/2026-11-12/#evicover) · 2026-11-12
    - [Continual-ARC：衡量智能体终身技能习得](../../updates/2026-11-12/#continual-arc) · 2026-11-12
    - [BioMem：生物医学 LLM 智能体记忆评测与 HMRU 框架](../../updates/2026-11-12/#biomem-llm-hmru) · 2026-11-12
    - [ReScopeBench：演化环境中的智能体经验生命周期评测](../../updates/2026-11-06/#rescopebench) · 2026-11-06
    - [MemShift：分离个人记忆的变更检测与修复评测](../../updates/2026-11-06/#memshift) · 2026-11-06
    - [LExMem：探索任务长期记忆的图结构基准与框架](../../updates/2026-11-06/#lexmem) · 2026-11-06
    - [从产物到能力：诊断自演化智能体的能力形成断点](../../updates/2026-11-06/#item-61) · 2026-11-06
    - [Continual AutoResearch：智能体能否跨任务持续学习](../../updates/2026-11-06/#continual-autoresearch) · 2026-11-06
    - [MemUse：在使用点评估智能体记忆](../../updates/2026-11-03/#memuse) · 2026-11-03
    - [Memory Tax：剖析智能体记忆的净价值](../../updates/2026-10-29/#memory-tax) · 2026-10-29
    - [HABIT-Bench：评估智能体从长期弱证据中归纳用户习惯](../../updates/2026-10-29/#habit-bench) · 2026-10-29
    - [CLE：LLM 智能体长时程持续学习与经验学习基准](../../updates/2026-10-29/#cle-llm) · 2026-10-29
13. **责任化记忆治理**：个人与共享记忆须评测隐私、撤回、投毒及跨域迁移，并对读写路径做权限隔离与审计。撤回须清除派生影响，并测试目标事实能否由残留信息重新推导。
    - [Uproot：黑盒推导路径切断](../../updates/2026-12-15/#uproot) · 2026-12-15
    - [SSGM：可审计记忆治理](../../updates/2026-12-15/#ssgm) · 2026-12-15
    - [撤源后LLM记忆：依赖追踪式定向失效](../../updates/2026-12-12/#llm) · 2026-12-12
    - [共享智能体记忆：写路径协调越权泄露](../../updates/2026-12-12/#item-90) · 2026-12-12
    - [Claude 风险案例：记忆回滚绕过监控](../../updates/2026-12-12/#claude) · 2026-12-12
    - [post-graph-rag：持续衰减式记忆治理](../../updates/2026-12-10/#post-graph-rag) · 2026-12-10
    - [行为权限隔离：策略标签约束记忆迁移](../../updates/2026-12-08/#item-116) · 2026-12-08
    - [Beyond Source Records：智能体记忆控制评测](../../updates/2026-12-08/#beyond-source-records) · 2026-12-08
    - [Asynchronous Agentic Poisoning：记忆演化延迟投毒](../../updates/2026-12-08/#asynchronous-agentic-poisoning) · 2026-12-08
    - [Unwrite：无回放线性记忆删除](../../updates/2026-12-05/#unwrite) · 2026-12-05
    - [Ask, Forget, Repair：溯源门控防记忆投毒](../../updates/2026-12-03/#ask-forget-repair) · 2026-12-03
    - [MIMPA：协作记忆投毒](../../updates/2026-11-25/#mimpa) · 2026-11-25
    - [跨载体隐私记忆治理](../../updates/2026-11-23/#item-45) · 2026-11-23
    - [认知共生体：关系可迁移的终身增强](../../updates/2026-11-19/#item-1) · 2026-11-19
    - [Remembered as Brief：偏好记忆静默删减](../../updates/2026-11-18/#remembered-as-brief) · 2026-11-18
    - [持续在线个人智能：三模块持续闭环](../../updates/2026-11-17/#item-1) · 2026-11-17
    - [HEAMS：智能体记忆全责评测](../../updates/2026-11-17/#heams) · 2026-11-17
    - [MixUA：面向多用户多智能体交互的多粒度记忆提取](../../updates/2026-11-12/#mixua) · 2026-11-12
    - [共享记忆触发 LLM 智能体无提示协调：双实现锁定复现](../../updates/2026-11-12/#llm-3) · 2026-11-12
    - [BadEvolve：通过失败感知任务优化投毒自进化智能体](../../updates/2026-11-12/#badevolve) · 2026-11-12
    - [记忆陷阱：语言智能体从良性交互中过度泛化](../../updates/2026-11-08/#item-44) · 2026-11-08
    - [智能体自写交接摘要何时变成无依据指令？](../../updates/2026-11-06/#item-33) · 2026-11-06
14. **状态证据分离**：长程交互应以紧凑结构维护目标、关系与行动痕迹，原始证据和工具结果独立持久化、按需重读；以判断、动作及崩溃续跑验收记忆是否被正确使用。
    - [WorkMem：证据溯源式工作区记忆](../../updates/2026-12-15/#workmem) · 2026-12-15
    - [LiveSpace：在线空间记忆推理](../../updates/2026-12-15/#livespace) · 2026-12-15
    - [Endless-Harness：并行记忆与技能路由](../../updates/2026-12-15/#endless-harness) · 2026-12-15
    - [SGF：定长语义场与轨道召回](../../updates/2026-12-12/#sgf) · 2026-12-12
    - [GraphGit：版本化场景图记忆](../../updates/2026-12-12/#graphgit) · 2026-12-12
    - [HERM-VLA：情景递归混合记忆](../../updates/2026-12-10/#herm-vla) · 2026-12-10
    - [FlashMEM：按需取证与KV复用](../../updates/2026-12-09/#flashmem-kv) · 2026-12-09
    - [Vendor Onboarding：长程状态正确性评测](../../updates/2026-12-08/#vendor-onboarding) · 2026-12-08
    - [Perdura：运行时持久化任务状态](../../updates/2026-12-05/#perdura) · 2026-12-05
    - [LongMemOS：零模型写入的确定性记忆](../../updates/2026-12-05/#longmemos) · 2026-12-05
    - [Agent Memory：摘要笔记低耗记忆](../../updates/2026-12-04/#agent-memory) · 2026-12-04
    - [智能体会话恢复：对话快照无损续跑](../../updates/2026-12-03/#item-79) · 2026-12-03
    - [T4CT：动作读出激活关联记忆](../../updates/2026-12-02/#t4ct) · 2026-12-02
    - [Heed：服从奖励与书面记忆](../../updates/2026-12-02/#heed) · 2026-12-02
    - [CtrlB Recall：可搜索记录替代长上下文](../../updates/2026-12-02/#ctrlb-recall) · 2026-12-02
    - [SuffiCE：后缀兼容性稠密监督](../../updates/2026-12-01/#suffice) · 2026-12-01
    - [PGM：预览引导式选择重读](../../updates/2026-12-01/#pgm) · 2026-12-01
    - [MindMem：关系状态驱动记忆推理](../../updates/2026-12-01/#mindmem) · 2026-12-01
    - [TC：保持元认知连续性的上下文压缩](../../updates/2026-12-01/#item-132) · 2026-12-01
    - [紧凑状态抽象：递归程序压缩历史](../../updates/2026-11-25/#item-64) · 2026-11-25
    - [保留观测历史应对惯例复现](../../updates/2026-11-25/#item-117) · 2026-11-25
    - [DMC-5：双模型缓存感知压缩](../../updates/2026-11-25/#dmc-5) · 2026-11-25
    - [SKILL.state：结构化状态转移](../../updates/2026-11-24/#skill-state) · 2026-11-24
    - [HoH：双状态长程编码代理](../../updates/2026-11-24/#hoh) · 2026-11-24
    - [CompAct-Bench：工作上下文压缩评测](../../updates/2026-11-20/#compact-bench) · 2026-11-20
    - [SCH：状态证据分离式上下文交接](../../updates/2026-11-19/#sch) · 2026-11-19
    - [WAAC：面向工作流的智能体轨迹压缩](../../updates/2026-11-12/#waac) · 2026-11-12
    - [推理历史删除敏感性是模型级属性](../../updates/2026-11-12/#item-220) · 2026-11-12
    - [ASCENT：冻结长上下文模型的尺度互补外部状态](../../updates/2026-11-12/#ascent) · 2026-11-12
    - [MedGraph：面向长期医疗对话的患者状态图记忆](../../updates/2026-11-08/#medgraph) · 2026-11-08
    - [LExMem：探索任务长期记忆的图结构基准与框架](../../updates/2026-11-06/#lexmem) · 2026-11-06
    - [无需长上下文：频繁压缩与语义状态空间模型](../../updates/2026-11-06/#item-50) · 2026-11-06
    - [智能体自写交接摘要何时变成无依据指令？](../../updates/2026-11-06/#item-33) · 2026-11-06
    - [智能体记忆的限速过滤：显式状态在长历史中优于长上下文](../../updates/2026-11-06/#item-124) · 2026-11-06
    - [EvoMemState：面向个人智能体的演化记忆状态](../../updates/2026-11-06/#evomemstate) · 2026-11-06
    - [CoworkOS：面向真实世界自动化的长程智能体协作框架](../../updates/2026-11-04/#coworkos) · 2026-11-04
    - [CORAL：面向长程智能体的认知资源自分配](../../updates/2026-10-30/#coral) · 2026-10-30
    - [TAM：以任务推进状态与监督增强 GUI 智能体能力](../../updates/2026-10-29/#tam-gui) · 2026-10-29
15. **验收后再巩固**：失败反思、规则或技能修复不应直接固化；须逐项用留出任务或真实执行验收，并检查非目标回归，未通过则回滚隔离。
    - [ExperienceCompiler：可验证实例驱动经验编译](../../updates/2026-12-15/#experiencecompiler) · 2026-12-15
    - [DxSkill：反馈驱动临床技能演化](../../updates/2026-12-15/#dxskill) · 2026-12-15
    - [BoP：可执行样例记忆复用](../../updates/2026-12-15/#bop) · 2026-12-15
    - [EvoSkillQA：回归门控技能演化](../../updates/2026-12-09/#evoskillqa) · 2026-12-09
    - [S-Code：验证经验与共享技能](../../updates/2026-12-08/#s-code) · 2026-12-08
    - [EvoRepair：跨漏洞经验复用](../../updates/2026-12-08/#evorepair) · 2026-12-08
    - [AscendLLM：经验驱动内核后训练](../../updates/2026-12-08/#ascendllm) · 2026-12-08
    - [记忆演化循环：三类增益流失诊断](../../updates/2026-12-01/#item-88) · 2026-12-01
    - [Context Flywheel：调查反馈式安全知识增长](../../updates/2026-12-01/#context-flywheel) · 2026-12-01
    - [ChipArc：验证器门控共享记忆](../../updates/2026-12-01/#chiparc) · 2026-12-01
    - [801：小闭环驱动前沿预训练](../../updates/2026-11-29/#801) · 2026-11-29
    - [Notary门控回顾环：规则准入效用验证](../../updates/2026-11-25/#notary) · 2026-11-25
    - [ZhuLong-SE：执行轨迹驱动自进化](../../updates/2026-11-23/#zhulong-se) · 2026-11-23
    - [Epistemic Guard：收据绑定运行时验证](../../updates/2026-11-23/#epistemic-guard) · 2026-11-23
    - [ARISE：留出验证式记忆演化](../../updates/2026-11-19/#arise) · 2026-11-19
    - [WikiTrace：证据关联记忆减少智能体性能退化](../../updates/2026-11-12/#wikitrace) · 2026-11-12
    - [LiveAsset：从纠正性交互学习意图资产以控制智能体运行](../../updates/2026-11-12/#liveasset) · 2026-11-12
    - [JCMC：基于雅可比因果效应的持久记忆控制](../../updates/2026-11-12/#jcmc) · 2026-11-12
    - [何时应让智能体记忆？基于证伪门控的自进化框架 FGSE](../../updates/2026-11-12/#fgse) · 2026-11-12
    - [ENGRAM：通过验证式巩固将智能体经验内化为权重](../../updates/2026-11-12/#engram) · 2026-11-12
    - [Anthropic公开Claude离线“做梦”长期记忆架构](../../updates/2026-11-08/#anthropic-claude) · 2026-11-08
    - [Route to Remember：LLM 智能体的自适应记忆选择](../../updates/2026-11-06/#route-to-remember-llm) · 2026-11-06
    - [Recursa：递归自我改进的基础模型系统](../../updates/2026-11-06/#recursa) · 2026-11-06
    - [智能体需要睡眠吗？睡眠启发的记忆巩固](../../updates/2026-11-06/#item-129) · 2026-11-06
    - [Reglos：递归自我改进的自演化个人记忆智能体](../../updates/2026-11-05/#reglos) · 2026-11-05
    - [EvoGuard：缓解在线技能演化中的性能退化](../../updates/2026-11-05/#evoguard) · 2026-11-05
<!-- experience-seen: 2026-12-08/ascendllm 2026-12-08/asynchronous-agentic-poisoning 2026-12-08/beyond-source-records 2026-12-08/compactskills 2026-12-08/dejavubench 2026-12-08/doubtmem 2026-12-08/ebm 2026-12-08/edgerock-4b 2026-12-08/effimem 2026-12-08/evorepair 2026-12-08/hive 2026-12-08/item-116 2026-12-08/item-63 2026-12-08/lifetrail 2026-12-08/memento 2026-12-08/memrx 2026-12-08/ouroboros 2026-12-08/pok-world 2026-12-08/refmem-kv 2026-12-08/remmi 2026-12-08/s-code 2026-12-08/skillrsi 2026-12-08/snowball 2026-12-08/vendor-onboarding 2026-12-08/webarena-drift 2026-12-09/context-bookmarking 2026-12-09/core-mas 2026-12-09/dualmem 2026-12-09/edgar 2026-12-09/enmem 2026-12-09/evoskillqa 2026-12-09/exact-diff 2026-12-09/flashmem-kv 2026-12-09/forth-and-back 2026-12-09/item-123 2026-12-09/item-27 2026-12-09/llm-poker-agents 2026-12-09/nomi-mem 2026-12-09/push 2026-12-09/raem 2026-12-09/rsi-2026 2026-12-09/s-mem 2026-12-09/somem 2026-12-09/the-hegel-machine 2026-12-09/threshold-able-hybrid-search 2026-12-10/dec-mem 2026-12-10/herm-vla 2026-12-10/mgtm 2026-12-10/post-graph-rag 2026-12-10/proofkv-kv 2026-12-10/robomemo 2026-12-11/catch 2026-12-11/experiencereaderbench 2026-12-11/memo 2026-12-11/opsdm 2026-12-11/robot-daily-exam 2026-12-11/sacd 2026-12-12/aptmem 2026-12-12/b-mem 2026-12-12/claude 2026-12-12/fdabench2 2026-12-12/graphgit 2026-12-12/guardmem 2026-12-12/heco 2026-12-12/item-90 2026-12-12/llm 2026-12-12/loopwriter 2026-12-12/r-lora-lora 2026-12-12/revision-ready-memory 2026-12-12/romem 2026-12-12/rsigames-play 2026-12-12/sgf 2026-12-15/activim 2026-12-15/admit 2026-12-15/attention-spoils-recurrence 2026-12-15/beyond-recall 2026-12-15/bop 2026-12-15/bubbletune 2026-12-15/build-on-recall 2026-12-15/cell-cache-c 2026-12-15/cw-kdn 2026-12-15/delta-softmax-attention 2026-12-15/dgma 2026-12-15/dxskill 2026-12-15/endless-harness 2026-12-15/experiencecompiler 2026-12-15/harnesskg 2026-12-15/impliread 2026-12-15/in-place-ttt 2026-12-15/item-168 2026-12-15/item-48 2026-12-15/langstate 2026-12-15/ledger 2026-12-15/livespace 2026-12-15/notes-to-self 2026-12-15/rai 2026-12-15/redrsi-rl 2026-12-15/ssgm 2026-12-15/uproot 2026-12-15/vel 2026-12-15/workmem -->
<!-- research-experience:end -->

## 相关工作

**代码 / 框架**
- [Letta (MemGPT)](https://github.com/letta-ai/letta) — 将操作系统分页思想引入 LLM 记忆管理的智能体记忆框架
- [mem0](https://github.com/mem0ai/mem0) — 面向生产的智能体可扩展长期记忆层
- [Graphiti (Zep)](https://github.com/getzep/graphiti) — 基于时序知识图谱的智能体记忆
- [A-mem](https://github.com/agiresearch/A-mem) — 受 Zettelkasten 启发的智能体自组织记忆系统
- [HippoRAG](https://github.com/OSU-NLP-Group/HippoRAG) — 受海马体记忆索引理论启发的长期记忆检索框架
- [MemOS](https://github.com/MemTensor/MemOS) — 把记忆作为一等资源调度的"记忆操作系统"

**论文**
- [MemGPT: Towards LLMs as Operating Systems](https://arxiv.org/abs/2310.08560) — 分层虚拟上下文与记忆分页管理
- [Generative Agents: Interactive Simulacra of Human Behavior](https://arxiv.org/abs/2304.03442) — 记忆流 + 反思 + 检索的经典智能体记忆架构
- [MemoryBank: Enhancing Large Language Models with Long-Term Memory](https://arxiv.org/abs/2305.10250) — 基于遗忘曲线的长期记忆更新机制
- [A-MEM: Agentic Memory for LLM Agents](https://arxiv.org/abs/2502.12110) — 动态链接与演化的自组织智能体记忆
- [Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory](https://arxiv.org/abs/2504.19413) — 可扩展记忆抽取与更新管线
- [A Survey on the Memory Mechanism of Large Language Model based Agents](https://arxiv.org/abs/2404.13501) — LLM 智能体记忆机制综述
