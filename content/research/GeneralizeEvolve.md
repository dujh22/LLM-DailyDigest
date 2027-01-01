+++
title = 'GeneralizeEvolve'
proposer = '杜晋华'
since = '2026-10-18'
date = 2026-10-18T00:00:00+08:00
draft = false
toc = true
+++

# GeneralizeEvolve

> 研究方向：**自进化中的泛化**——自进化带来的提升能否跨任务、跨分布迁移而非基准过拟合，以及测试时学习与持续学习如何不遗忘。

## 研究范畴

自进化中的泛化（generalization in self-evolution）追问一个核心问题：模型 / Agent 通过自迭代获得的能力，究竟是真实的能力扩展，还是对训练分布与评测基准的记忆与过拟合。本方向涵盖：SFT 与 RL 后训练的泛化差异（"SFT 记忆、RL 泛化"）、RLVR 是否扩展了基座模型的推理边界、在线 RL 为何遗忘更少、无外部奖励的自信号学习（Intuitor 类）、测试时训练与自适应（TTT、SEAL 自生成微调数据）、测试时记忆与长上下文架构（Titans）、持续学习与灾难性遗忘、弱到强泛化，以及 ARC-AGI 类强调流体智能而非知识回忆的评测。社区关注的核心问题包括：如何在自进化闭环中设计分布外（OOD）与组合泛化的检验、如何区分"学到的算法"与"记住的模式"（grokking 现象）、持续自进化下能力增益与遗忘的权衡，以及测试时计算与测试时学习在多大程度上能替代参数规模。

## 研究挑战

- 基准过拟合与数据污染：自迭代容易把评测集"学进去"。
- 持续自进化下的灾难性遗忘与能力退化。
- 自生成信号（自信度、自评）可能强化已有偏差而非扩展边界。
- OOD / 组合泛化缺乏公认且不易被攻陷的度量。
- 测试时学习的算力成本与稳定性。

## 自研项目

- [EvolveLLM](https://github.com/dujh22/EvolveLLM) — 博士课题《Toward True ASI》承载仓库，自进化的泛化边界是综述《大语言模型复杂推理的自我进化机制》讨论的核心科学问题。
- [CLUB-benchmark (LogicEvolve)](https://github.com/dujh22/CLUB-benchmark) — 元数据驱动的可控逻辑推理任务生成，可按难度 / 规模 / 规则维度构造 OOD 测试，检验自进化带来的泛化。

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
1. **持续学习四维评测**：持续学习不能只看末轮均值；应先沿领域接入与时间漂移分型，判断需写入权重还是外部支架已足够，再分时测可塑性、保持、干扰和迁移，并以域外对照与等效检验排除误判。
   - [SelfImprove-Bench：五级阶梯检验Agent自进化](../../updates/2027-01-01/#selfimprove-bench-agent) · 2027-01-01
   - [CoLES：LLM后训练持续学习评测套件](../../updates/2026-12-26/#coles-llm) · 2026-12-26
   - [When Does Continual Learning Require Learning：双轴持续学习评测](../../updates/2026-12-17/#when-does-continual-learning-require-lea) · 2026-12-17
   - [耦合衰减放大持续遗忘](../../updates/2026-12-17/#item-69) · 2026-12-17
   - [RA-Eval：四重校准消解训练伪象](../../updates/2026-12-15/#ra-eval) · 2026-12-15
   - [等效检验纠正遗忘误判](../../updates/2026-12-12/#item-62) · 2026-12-12
   - [Erasure Index：以重学成本审计机器遗忘](../../updates/2026-12-11/#erasure-index) · 2026-12-11
   - [SPM：诊断驱动的定向可塑性维护](../../updates/2026-12-09/#spm) · 2026-12-09
   - [RouteDumb：困难任务重现稳定可塑困境](../../updates/2026-12-09/#routedumb) · 2026-12-09
   - [ReKAP：残差反馈式在线适配](../../updates/2026-12-05/#rekap) · 2026-12-05
   - [Resolution Blind Spot：代理评测盲区审计](../../updates/2026-12-01/#resolution-blind-spot) · 2026-12-01
   - [双时间尺度遗忘：行为快抑制、表征慢漂移](../../updates/2026-11-28/#item-21) · 2026-11-28
   - [预训练VLA持续学习：分布外遗忘诊断](../../updates/2026-11-25/#vla) · 2026-11-25
   - [三接口持续学习诊断](../../updates/2026-11-25/#item-109) · 2026-11-25
   - [Stability Gap：持续强化学习稳定性缺口](../../updates/2026-11-20/#stability-gap) · 2026-11-20
   - [RSI 持续进步评测：从 RSIBench-Data 到 S³Gym](../../updates/2026-11-13/#rsi-rsibench-data-s-gym) · 2026-11-13
   - [Continual-ARC：衡量智能体终身技能习得](../../updates/2026-11-12/#continual-arc) · 2026-11-12
   - [DeepMind：自演化智能体能否持续学习？](../../updates/2026-10-29/#deepmind) · 2026-10-29
   - [CLE：LLM 智能体长时程持续学习与经验学习基准](../../updates/2026-10-29/#cle-llm) · 2026-10-29
2. **经验保留不等于迁移**：经验或数据能解题不等于可迁移；应分离通用价值与任务匹配价值，以适用条件、认证及未见任务边际增益筛选，并回测旧任务终局质量。
   - [RoboRSIBench：具身自改进迁移评测](../../updates/2026-12-17/#roborsibench) · 2026-12-17
   - [通用价值与匹配价值解耦](../../updates/2026-12-15/#item-64) · 2026-12-15
   - [ReEmbody：零样本跨本体数据迁移](../../updates/2026-12-09/#reembody) · 2026-12-09
   - [Game2Bot：游戏化具身对齐](../../updates/2026-12-09/#game2bot) · 2026-12-09
   - [ZGCM-1.5-27B：环境任务递归后训练](../../updates/2026-12-08/#zgcm-1-5-27b) · 2026-12-08
   - [Stencil：认证式冲突跨题迁移](../../updates/2026-12-08/#stencil) · 2026-12-08
   - [GRSP：跨任务泛化奖励自博弈](../../updates/2026-12-08/#grsp) · 2026-12-08
   - [CogArch：候选答案选择式自我改进](../../updates/2026-12-03/#cogarch) · 2026-12-03
   - [可执行环境持续学习：执行验证式技能积累](../../updates/2026-12-01/#item-72) · 2026-12-01
   - [机器人学习迁移综述：双轴分类与证据分级](../../updates/2026-12-01/#item-217) · 2026-12-01
   - [跨任务共享动作修正](../../updates/2026-12-01/#item-125) · 2026-12-01
   - [IT-RFT：推理时弱到强蒸馏](../../updates/2026-11-30/#it-rft) · 2026-11-30
   - [STUN-Bench：真未见工具路由评测](../../updates/2026-11-25/#stun-bench) · 2026-11-25
   - [E2L：梯度对齐经验演化](../../updates/2026-11-25/#e2l) · 2026-11-25
   - [AutoSECO：可迁移求解技能演化](../../updates/2026-11-25/#autoseco) · 2026-11-25
   - [From Acting to Learning：优化器感知梯度选样](../../updates/2026-11-23/#from-acting-to-learning) · 2026-11-23
   - [SIM：自改进记忆支持持续递归优化](../../updates/2026-11-17/#sim) · 2026-11-17
   - [上下文与权重协同适应](../../updates/2026-11-17/#item-54) · 2026-11-17
   - [VLA 有多少能力来自 kNN 检索？](../../updates/2026-11-12/#vla-knn) · 2026-11-12
   - [编程智能体能否在持续演化中避免遗忘？](../../updates/2026-11-06/#item-94) · 2026-11-06
   - [Continual AutoResearch：智能体能否跨任务持续学习](../../updates/2026-11-06/#continual-autoresearch) · 2026-11-06
3. **路由隔离任务干扰**：任务规模扩大或域漂移时，按原型、任务簇、域归属或在线可靠性路由隔离适配器、提示、记忆与统计，比共享状态更新更稳；须验接口兼容，并在不确定时回退基座。
   - [CoLES：LLM后训练持续学习评测套件](../../updates/2026-12-26/#coles-llm) · 2026-12-26
   - [ScePA：球面路由与切比雪夫适配](../../updates/2026-12-13/#scepa) · 2026-12-13
   - [SLED-LoRA：无元数据流式专家发现](../../updates/2026-12-09/#sled-lora) · 2026-12-09
   - [RtR：冻结路由与适配识别解耦](../../updates/2026-12-05/#rtr) · 2026-12-05
   - [PONIX：方差感知专家路由](../../updates/2026-12-05/#ponix) · 2026-12-05
   - [SE-JEPA：分域巩固式世界模型自进化](../../updates/2026-12-02/#se-jepa) · 2026-12-02
   - [Dynamic Duos：无标签可靠性动态门控](../../updates/2026-12-01/#dynamic-duos) · 2026-12-01
   - [CREST：共享子空间流路由](../../updates/2026-12-01/#crest) · 2026-12-01
   - [DOSE：概率域推断加权适应](../../updates/2026-11-28/#dose) · 2026-11-28
   - [AdaptRouter：演化任务自适应路由](../../updates/2026-11-28/#adaptrouter) · 2026-11-28
   - [独立蒸馏记忆检索策略](../../updates/2026-11-25/#item-105) · 2026-11-25
   - [CSPD：可组合软提示蒸馏](../../updates/2026-11-25/#cspd) · 2026-11-25
   - [BiSpace：双空间解耦知识编辑](../../updates/2026-11-20/#bispace) · 2026-11-20
   - [ENA：物理索引式专家记忆](../../updates/2026-11-18/#ena) · 2026-11-18
   - [Microfitting：文档隔离式缓存适配](../../updates/2026-11-17/#microfitting) · 2026-11-17
   - [Meta提出路由式持续学习架构Routed CL](../../updates/2026-11-03/#meta-routed-cl) · 2026-11-03
   - [CaRE：扩展至300+任务的持续学习架构](../../updates/2026-11-03/#care-300) · 2026-11-03
   - [CaLLM：基于非参数适配器路由的持续适应](../../updates/2026-10-29/#callm) · 2026-10-29
4. **更新前控险后巩固**：更新前界定行为变化、分布重叠与覆盖风险；更新中按技能方向、坐标冲突、熵梯度或近期梯度主导方向（无需旧数据）定向投影，以几何预警泛化停滞；更新后回放验域外累积。
   - [DiGPro：主导方向梯度投影抗遗忘](../../updates/2026-12-25/#digpro) · 2026-12-25
   - [L-IPG：熵正交投影防跨任务坍缩](../../updates/2026-12-22/#l-ipg) · 2026-12-22
   - [Tangent Geometry：切线几何预判微调遗忘](../../updates/2026-12-19/#tangent-geometry) · 2026-12-19
   - [R2G：结构排斥加速顿悟泛化](../../updates/2026-12-17/#r2g) · 2026-12-17
   - [GSD：梯度技能方向防遗忘](../../updates/2026-12-17/#gsd) · 2026-12-17
   - [Coordinate Mortality：坐标级偏好漂移控制](../../updates/2026-12-17/#coordinate-mortality) · 2026-12-17
   - [Manifold Recrystallization：流形相变预警能力崩塌](../../updates/2026-12-16/#manifold-recrystallization) · 2026-12-16
   - [COMPASS：组件级诊断与定向保护](../../updates/2026-12-16/#compass) · 2026-12-16
   - [TASR：任务感知自回放](../../updates/2026-12-15/#tasr) · 2026-12-15
   - [SZA：稳定可塑性激活函数](../../updates/2026-12-15/#sza) · 2026-12-15
   - [Delay-Aware OPD：时延感知蒸馏调度](../../updates/2026-12-15/#delay-aware-opd) · 2026-12-15
   - [AstraForge：行为引导式权重修复](../../updates/2026-12-15/#astraforge) · 2026-12-15
   - [TopoLearner：拓扑引导持续学习](../../updates/2026-12-12/#topolearner) · 2026-12-12
   - [R³-LoRA：LoRA方向动态重配](../../updates/2026-12-12/#r-lora-lora) · 2026-12-12
   - [ErrorBook-RSI：双账本回归控制](../../updates/2026-12-12/#errorbook-rsi) · 2026-12-12
   - [TRSD：信赖域约束自蒸馏](../../updates/2026-12-09/#trsd) · 2026-12-09
   - [TPSDA：文本锚点抑制双适配](../../updates/2026-12-09/#tpsda) · 2026-12-09
   - [Seed Agent：持久状态自我改进](../../updates/2026-12-09/#seed-agent) · 2026-12-09
   - [EWC-IA3：适配器几何抑制遗忘](../../updates/2026-12-09/#ewc-ia3) · 2026-12-09
   - [Theory of Adaptation and Retention：输入依赖式遗忘抑制](../../updates/2026-12-08/#theory-of-adaptation-and-retention) · 2026-12-08
   - [PANDA：源后验锚定开放集适应](../../updates/2026-12-08/#panda) · 2026-12-08
   - [严格稳定性：可靠计数能力上限](../../updates/2026-12-08/#item-64) · 2026-12-08
   - [AGN：自适应组数抑制遗忘](../../updates/2026-12-08/#agn) · 2026-12-08
   - [ARISE：成功锚定式残差强化](../../updates/2026-12-05/#arise) · 2026-12-05
   - [MeTAPlan：反事实监督元适应](../../updates/2026-12-04/#metaplan) · 2026-12-04
   - [GUARD：遗憾引导式防退化演进](../../updates/2026-12-04/#guard) · 2026-12-04
   - [SSA：选择性自锚定蒸馏](../../updates/2026-12-03/#ssa) · 2026-12-03
   - [LiT：随机权重坐标训练](../../updates/2026-12-02/#lit) · 2026-12-02
   - [RETENTION PROBE：后训练鲁棒性的几何选择性](../../updates/2026-12-01/#retention-probe) · 2026-12-01
   - [MACR：能力保持式世界模型适配](../../updates/2026-12-01/#macr) · 2026-12-01
   - [kunekune：曲率匹配保持塑性](../../updates/2026-12-01/#kunekune) · 2026-12-01
   - [CFA：无内容锚点抗遗忘](../../updates/2026-12-01/#cfa) · 2026-12-01
   - [Endogenous Forgetting：成功轨迹回放抑制遗忘](../../updates/2026-11-30/#endogenous-forgetting) · 2026-11-30
   - [RSI 2026：自我进化效果验证](../../updates/2026-11-28/#rsi-2026) · 2026-11-28
   - [增益保留联合调参](../../updates/2026-11-26/#item-34) · 2026-11-26
   - [InstructReplay：自答回放保留通用能力](../../updates/2026-11-25/#instructreplay) · 2026-11-25
   - [CurvDelta：低曲率约束式学习遗忘](../../updates/2026-11-20/#curvdelta) · 2026-11-20
   - [Safe AD：动态预算蒸馏与成本重加权](../../updates/2026-11-18/#safe-ad) · 2026-11-18
   - [G-CAST：治理式持续自训练](../../updates/2026-11-16/#g-cast) · 2026-11-16
   - [FireGate：持续强化学习微调前的行为变化界定](../../updates/2026-11-12/#firegate) · 2026-11-12
   - [Agentic-OPD：通过在策略蒸馏恢复智能体遗忘能力](../../updates/2026-11-12/#agentic-opd) · 2026-11-12
   - [在策略蒸馏用于强化学习后能力巩固的泛化局限](../../updates/2026-11-06/#item-14) · 2026-11-06
   - [DRAP：面向物理 AI 持续学习的动力学风险自适应可塑性](../../updates/2026-11-06/#drap-ai) · 2026-11-06
   - [Google「睡眠框架」缓解大模型灾难性遗忘](../../updates/2026-10-31/#google) · 2026-10-31
   - [Google 为大模型引入「睡眠」机制，缓解灾难性遗忘](../../updates/2026-10-30/#google) · 2026-10-30
5. **选择性自训练适应**：测试时更新须先元训练可从纠错获益的初始化，再筛查样本、核验方向、按任务分布校准强度；信号可来自伪标签、可验证变化或失败反馈，仅当修正跨查询一致且收益为正才内化。
   - [RCTS：反思条件化的测试时强化学习](../../updates/2026-12-30/#rcts) · 2026-12-30
   - [Latch：选择性演化时机预测](../../updates/2026-12-22/#latch) · 2026-12-22
   - [Experience Updater：样例聚合式单层适配](../../updates/2026-12-19/#experience-updater) · 2026-12-19
   - [TTT-E2E：稀疏纠错式测试时训练](../../updates/2026-12-18/#ttt-e2e) · 2026-12-18
   - [Hebbian Update：推理时关联学习](../../updates/2026-12-17/#hebbian-update) · 2026-12-17
   - [MRAS-WM：动作反馈式测试时适应](../../updates/2026-12-16/#mras-wm) · 2026-12-16
   - [RoAR：未知先验鲁棒测试时优化](../../updates/2026-12-15/#roar) · 2026-12-15
   - [IsoCal-TTA：无标签在线置信度校准](../../updates/2026-12-13/#isocal-tta) · 2026-12-13
   - [AdaBFM：无奖励持续动力适应](../../updates/2026-12-12/#adabfm) · 2026-12-12
   - [CoRed：失败驱动的分布重塑](../../updates/2026-12-11/#cored) · 2026-12-11
   - [VEC-TTA：视觉证据校准式测试时适应](../../updates/2026-12-10/#vec-tta) · 2026-12-10
   - [VAC：无标签一致性纠正](../../updates/2026-12-10/#vac) · 2026-12-10
   - [VeilGRPO：观测掩码与响应过滤](../../updates/2026-12-05/#veilgrpo) · 2026-12-05
   - [测试时精炼：软压缩适应新知识](../../updates/2026-12-03/#item-68) · 2026-12-03
   - [反向自训练：熵几何判定采样补偿](../../updates/2026-12-02/#item-49) · 2026-12-02
   - [ClassReST：空间令牌类别恢复](../../updates/2026-12-01/#classrest) · 2026-12-01
   - [P-TAP：会话适配器渐进投毒](../../updates/2026-11-25/#p-tap) · 2026-11-25
   - [RoTTT：旋转监督式测试时训练](../../updates/2026-11-24/#rottt) · 2026-11-24
   - [Normal-Only TTA：正常更新不保证检测增益](../../updates/2026-11-19/#normal-only-tta) · 2026-11-19
   - [SpeCal：隐藏态谱双层校准](../../updates/2026-11-17/#specal) · 2026-11-17
   - [TRUER：面向测试时强化学习的错误感知奖励校正](../../updates/2026-11-12/#truer) · 2026-11-12
   - [SCALAR：控制时序伪标签边际以稳定在线测试时适应](../../updates/2026-11-12/#scalar) · 2026-11-12
   - [无需训练的视觉语言模型主动测试时适应](../../updates/2026-11-12/#item-201) · 2026-11-12
   - [多数投票伪标签在测试时强化学习中的可靠性](../../updates/2026-11-12/#item-176) · 2026-11-12
   - [核定律预测多数投票测试时强化学习的答案锁定](../../updates/2026-11-12/#item-143) · 2026-11-12
   - [MIRA：互信息引导的可靠测试时适应校准](../../updates/2026-11-03/#mira) · 2026-11-03
   - [Timbre：面向无标签多模态测试时强化学习的可靠性感知调和共识](../../updates/2026-10-30/#timbre) · 2026-10-30
   - [PORTAL：何时应在测试时干预？](../../updates/2026-10-29/#portal) · 2026-10-29
6. **相关记忆选择修订**：在线记忆应按任务状态、下游效用及误差复现性决定写入层级、强度和期限，并用结果修订；持续写入须有界且保持衰减，同时监测状态秩以发现损失掩盖的坍缩。
   - [深度TTT记忆：有界写入与秩监测](../../updates/2026-12-19/#ttt) · 2026-12-19
   - [FFM：因式分解快速记忆](../../updates/2026-12-19/#ffm) · 2026-12-19
   - [EnergyGradMem：学习能量式记忆写入](../../updates/2026-12-19/#energygradmem) · 2026-12-19
   - [SOFT：会话快权重自蒸馏](../../updates/2026-12-17/#soft) · 2026-12-17
   - [BoRSI：类脑记忆巩固式递归改进](../../updates/2026-12-17/#borsi) · 2026-12-17
   - [RSI-Drift：静默漂移下的演化评测](../../updates/2026-12-15/#rsi-drift) · 2026-12-15
   - [反事实剖析非平稳适应](../../updates/2026-12-12/#item-46) · 2026-12-12
   - [PAIRS：配对动作因果适应](../../updates/2026-12-09/#pairs) · 2026-12-09
   - [WebArena-Drift：漂移记忆评测与修复](../../updates/2026-12-08/#webarena-drift) · 2026-12-08
   - [Continual Orchestration Bench：策略变更下持续编排评测](../../updates/2026-12-03/#continual-orchestration-bench) · 2026-12-03
   - [一步记忆：提升自博弈容错](../../updates/2026-12-02/#item-64) · 2026-12-02
   - [EPGA：像素驱动开放世界策略学习](../../updates/2026-12-01/#epga) · 2026-12-01
   - [FINDER：分阶段诊断修复经验](../../updates/2026-11-30/#finder) · 2026-11-30
   - [sft-JEPA：快慢分治测试时训练](../../updates/2026-11-28/#sft-jepa) · 2026-11-28
   - [XMind：跨记忆反事实复核](../../updates/2026-11-25/#xmind) · 2026-11-25
   - [WASP：流式权重个性化](../../updates/2026-11-25/#wasp) · 2026-11-25
   - [NavTTT：导航条件式分层参数记忆](../../updates/2026-11-23/#navttt) · 2026-11-23
   - [LoCo-WAM：测试时训练延展长上下文](../../updates/2026-11-23/#loco-wam) · 2026-11-23
   - [F³：形适融经验利用](../../updates/2026-11-20/#item-76) · 2026-11-20
   - [参数记忆：可控持久与衰减](../../updates/2026-11-20/#item-63) · 2026-11-20
   - [Experience Rot：静默变更引发经验腐化](../../updates/2026-11-18/#experience-rot) · 2026-11-18
   - [ReHarness：反向修订式持续学习](../../updates/2026-11-17/#reharness) · 2026-11-17
   - [Anchor：跨层循环状态增强长上下文检索](../../updates/2026-11-06/#anchor) · 2026-11-06
   - [Falcon快速权重注意力实现持续学习](../../updates/2026-11-02/#falcon) · 2026-11-02
   - [Select-TTT：查询条件化的选择性快速权重更新](../../updates/2026-10-29/#select-ttt) · 2026-10-29
7. **先测可恢复能力边界**：RLVR潜力不由偶然成功轨迹决定；训练前应测完整解、原子技能、步骤协调及策略承载力。诱导未见能力时须证明行为超出专家技能组合闭包，并施加兼容约束。
   - [在岗学习评测：小模型工具学习潜力](../../updates/2026-12-18/#item-36) · 2026-12-18
   - [精确运气基线判别能力扩展](../../updates/2026-12-15/#item-128) · 2026-12-15
   - [Skill Discovery：专家闭包外技能发现](../../updates/2026-12-10/#skill-discovery) · 2026-12-10
   - [兼容约束池：诱导未见能力形成](../../updates/2026-12-08/#item-131) · 2026-12-08
   - [AlgeScope：协调质量决定RL潜力](../../updates/2026-12-08/#algescope-rl) · 2026-12-08
   - [Grokking：关系重叠与容量双条件](../../updates/2026-12-04/#grokking) · 2026-12-04
   - [PAC后训练理论：刻画可学性边界](../../updates/2026-12-03/#pac) · 2026-12-03
   - [解耦基座与强化学习贡献](../../updates/2026-12-03/#item-81) · 2026-12-03
   - [Steepest Paths First：Fisher几何解耦推理强化](../../updates/2026-12-02/#steepest-paths-first-fisher) · 2026-12-02
   - [Shift Adapter：逐层恒定偏移适配](../../updates/2026-11-26/#shift-adapter) · 2026-11-26
   - [成功组数预测强化学习起飞](../../updates/2026-11-20/#item-44) · 2026-11-20
   - [基础能力状态如何预测强化学习后训练效果](../../updates/2026-11-12/#item-140) · 2026-11-12
   - [TOPSD：从可教前缀进行多语言推理蒸馏](../../updates/2026-11-08/#topsd) · 2026-11-08
   - [验证器强化学习相对 SFT 的边际价值评估](../../updates/2026-11-08/#sft) · 2026-11-08
   - [RLVR只优化解题路径选择，未提升内在推理能力](../../updates/2026-11-06/#rlvr-4) · 2026-11-06
   - [RLVR 训练中的首因偏差](../../updates/2026-11-06/#rlvr) · 2026-11-06
   - [ReSI-Math：探索可恢复能力边界以高效提升数学推理](../../updates/2026-11-06/#resi-math) · 2026-11-06
8. **同时报告采样曲线**：RLVR提升pass@1可能伴随覆盖坍缩和pass@k反转；应区分格式与正确性，报告跨条件采样曲线，并按奖励水平对基策略KL做信息投影，沿KL–准确率前沿权衡。
   - [在策略蒸馏：泛化界与Pass@k权衡](../../updates/2026-12-26/#pass-k) · 2026-12-26
   - [βBPO：信息投影保持解法多样性](../../updates/2026-12-24/#bpo) · 2026-12-24
   - [L-IPG：熵正交投影防跨任务坍缩](../../updates/2026-12-22/#l-ipg) · 2026-12-22
   - [精确运气基线判别能力扩展](../../updates/2026-12-15/#item-128) · 2026-12-15
   - [小模型RLVR：多维评测揭示隐性失效](../../updates/2026-12-05/#rlvr-2) · 2026-12-05
   - [Beyond Sharpening：适当评分策略优化](../../updates/2026-12-01/#beyond-sharpening) · 2026-12-01
   - [后训练策略优化理论：覆盖坍缩与参考策略重置](../../updates/2026-11-12/#item-64) · 2026-11-12
   - [KAPPO：控制 LLM 后训练中的策略锐化](../../updates/2026-11-06/#kappo-llm) · 2026-11-06
   - [RLVR 无免费午餐：pass@1 提升必付出 pass@k 代价](../../updates/2026-10-30/#rlvr-pass-1-pass-k) · 2026-10-30
9. **核验推理机制泛化**：高分或扰动后降分可能源于污染、答案先验、契约负担、标注错误或沙箱部署脱节；应以隔离新题、等价变换、因果干预或注入反世界规则分离核心能力与接口遵循，再验难度外推。
   - [上下文RL对未见任务的推断停滞](../../updates/2026-12-26/#item-48) · 2026-12-26
   - [TwinEnv-Bench：环境适应的反事实双沙箱评测](../../updates/2026-12-22/#twinenv-bench) · 2026-12-22
   - [OOWD：反世界规则泛化评测](../../updates/2026-12-22/#oowd) · 2026-12-22
   - [Sage Evolve：黑盒动态观测自进化](../../updates/2026-12-17/#sage-evolve) · 2026-12-17
   - [架构与规模感知的代码记忆诊断](../../updates/2026-12-17/#item-32) · 2026-12-17
   - [ARMA：尺度等变三维度量](../../updates/2026-12-17/#arma) · 2026-12-17
   - [In-Place TTT：快权重利用受限](../../updates/2026-12-15/#in-place-ttt) · 2026-12-15
   - [Illusion of Progress：单比特反馈揭示基准过拟合](../../updates/2026-12-15/#illusion-of-progress) · 2026-12-15
   - [Beyond Loop Escape：循环视野截断编辑](../../updates/2026-12-15/#beyond-loop-escape) · 2026-12-15
   - [RSI-Exam：隐藏执行验证改进泛化](../../updates/2026-12-12/#rsi-exam) · 2026-12-12
   - [OPSD：自动化诱发思维坍缩](../../updates/2026-12-12/#opsd) · 2026-12-12
   - [Explain First, Abstain Less：解释前置绕过拒答](../../updates/2026-12-12/#explain-first-abstain-less) · 2026-12-12
   - [The Factorization Was the Circuit：CRT分流式模幂电路](../../updates/2026-12-10/#the-factorization-was-the-circuit-crt) · 2026-12-10
   - [Style, Not Capability：蒸馏风格迁移审计](../../updates/2026-12-08/#style-not-capability) · 2026-12-08
   - [MXI-PhysICL：常规交互物理适应](../../updates/2026-12-08/#mxi-physicl) · 2026-12-08
   - [Exact Restatements：等价重述与独立验算](../../updates/2026-12-08/#exact-restatements) · 2026-12-08
   - [Blind RL：无视觉训练检验视觉接地](../../updates/2026-12-08/#blind-rl) · 2026-12-08
   - [CounterPlay：反事实游戏适应评测](../../updates/2026-12-05/#counterplay) · 2026-12-05
   - [Scaling Past Memorization：数据扩展难消记忆偏差](../../updates/2026-12-04/#scaling-past-memorization) · 2026-12-04
   - [MATH-Perturb：RLVR放大旧答案偏置](../../updates/2026-12-04/#math-perturb-rlvr) · 2026-12-04
   - [Self-Validating Heuristics：前缀回放式运行时验证](../../updates/2026-12-03/#self-validating-heuristics) · 2026-12-03
   - [WSP：无梯度权重编辑](../../updates/2026-12-01/#wsp) · 2026-12-01
   - [RSI年度清单：自改进真实性验证](../../updates/2026-12-01/#rsi) · 2026-12-01
   - [GOALPOST：共享偏移重定目标](../../updates/2026-12-01/#goalpost) · 2026-12-01
   - [Beyond-Reach Test：解码可达性审计](../../updates/2026-12-01/#beyond-reach-test) · 2026-12-01
   - [LLM-AAD：随机平移消除中心偏置](../../updates/2026-11-30/#llm-aad) · 2026-11-30
   - [VFR：验证式失败驱动修复](../../updates/2026-11-26/#vfr) · 2026-11-26
   - [多玩家社交游戏：可验证社会智能训练](../../updates/2026-11-25/#item-63) · 2026-11-25
   - [RDQA：原始证据轨迹核验](../../updates/2026-11-24/#rdqa) · 2026-11-24
   - [Benchleaking：基准污染校正评测](../../updates/2026-11-18/#benchleaking) · 2026-11-18
   - [VLA 有多少能力来自 kNN 检索？](../../updates/2026-11-12/#vla-knn) · 2026-11-12
   - [示例解答会掩盖自生成训练数据中的规则组合能力成本](../../updates/2026-11-12/#item-106) · 2026-11-12
   - [学习任务还是学习验证器？具身自我改进中的标准暴露](../../updates/2026-11-08/#item-32) · 2026-11-08
   - [RLVR 推理策略并非都能泛化：可控方程求解案例](../../updates/2026-11-06/#rlvr-2) · 2026-11-06
   - [视频 RLVR 中的捷径放大与感知不确定性坍缩](../../updates/2026-10-29/#rlvr-2) · 2026-10-29
10. **后训练泛化看数据**：“SFT记忆、RL泛化”并非定律；对齐预算后，应按接收模型成熟度评估更新。预训练任务覆盖、解法结构、样本时序与评判器比算法标签更决定迁移，窄域优化须回放未奖励能力。
    - [How Models Memorize vs. Generalize：区分特征记忆与特征泛化](../../updates/2026-12-26/#how-models-memorize-vs-generalize) · 2026-12-26
    - [VideoGym：七级视频推理泛化评测](../../updates/2026-12-16/#videogym) · 2026-12-16
    - [TAM：点追踪器迁移操作策略](../../updates/2026-12-16/#tam) · 2026-12-16
    - [Post-Training Arithmetic：状态依赖式更新迁移](../../updates/2026-12-16/#post-training-arithmetic) · 2026-12-16
    - [课程学习顿悟效应解耦](../../updates/2026-12-12/#item-67) · 2026-12-12
    - [MinRSI：极简递归自我改进](../../updates/2026-12-08/#minrsi) · 2026-12-08
    - [Feynman-0 Flash：物理强化学习跨域迁移](../../updates/2026-12-08/#feynman-0-flash) · 2026-12-08
    - [偏好信号消融：欠优化掩盖推理迁移](../../updates/2026-12-05/#item-125) · 2026-12-05
    - [SeDo：步骤丢弃增强隐式推理](../../updates/2026-12-03/#sedo) · 2026-12-03
    - [不可约监督驱动组合泛化](../../updates/2026-12-01/#item-136) · 2026-12-01
    - [PRIOR：调用前推理保留工具能力](../../updates/2026-11-26/#prior) · 2026-11-26
    - [IRTIQA：自进化跨语言迁移评测](../../updates/2026-11-26/#irtiqa) · 2026-11-26
    - [强化学习解耦推理形式与功能](../../updates/2026-11-23/#item-53) · 2026-11-23
    - [科学论证迁移：显式脚手架训练](../../updates/2026-11-23/#item-25) · 2026-11-23
    - [盲点迁移：评判偏见类别泛化](../../updates/2026-11-20/#item-65) · 2026-11-20
    - [奖励范围之外：多语言后训练中的能力漂移](../../updates/2026-11-14/#item-46) · 2026-11-14
    - [强化学习后印度语言任务的增益与退化](../../updates/2026-11-14/#item-35) · 2026-11-14
    - [重新审视“RL 泛化、SFT 记忆”：SFT 数据的关键作用](../../updates/2026-11-13/#rl-sft-sft) · 2026-11-13
    - [验证器强化学习相对 SFT 的边际价值评估](../../updates/2026-11-08/#sft) · 2026-11-08
    - [特征干扰视角下的 SFT 普遍能力退化理论与 AEGIS 损失](../../updates/2026-11-06/#sft-aegis) · 2026-11-06
    - [金融小型决策模型：专业化坍缩与混合语料修复](../../updates/2026-11-06/#item-102) · 2026-11-06
11. **合成循环需外源刷新**：递归使用模型生成数据会侵蚀稀有知识并传递隐性偏好；自生成样本的价值须持续由外部验证背书，而非凭模型自身不确定性或一致性判定，并以稀有知识和分布形态等多指标监测。
    - [EVERA：可验证经验驱动的免数据自进化](../../updates/2026-12-22/#evera) · 2026-12-22
    - [Variable-Loop Transformer：深层自教浅层](../../updates/2026-12-15/#variable-loop-transformer) · 2026-12-15
    - [SRE：单反馈锚定探索](../../updates/2026-11-30/#sre) · 2026-11-30
    - [视觉语言模型中的潜意识学习与隐性偏好迁移](../../updates/2026-11-13/#item-14) · 2026-11-13
    - [自训练中的有序 Rényi 熵交叉：丰富度不等于均匀度](../../updates/2026-11-12/#r-nyi) · 2026-11-12
    - [批量生成具有意外副作用的训练数据](../../updates/2026-11-08/#item-46) · 2026-11-08
    - [谁为模型复制的知识买单？Rogers 悖论下的模型坍缩](../../updates/2026-11-05/#rogers) · 2026-11-05
12. **按交互预算训练**：多轮RL主要增强错误恢复和长程韧性，且收益依赖交互预算；训练时混合预算，并按预算分层报告表现。
    - [多轮强化学习究竟提升了 LLM 智能体的什么能力？](../../updates/2026-11-05/#llm-3) · 2026-11-05
13. **脚手架能力回迁**：脚手架演化应保留多种编排并对比成败轨迹；修改须门控复杂度、语义泛化与非回归，名义可编辑不等于改进器被实际改进；增益只在未见任务上度量，部署前回迁到无辅助策略。
    - [SelfImprove-Bench：五级阶梯检验Agent自进化](../../updates/2027-01-01/#selfimprove-bench-agent) · 2027-01-01
    - [RSIBench：智能体自改进脚手架评测](../../updates/2026-12-26/#rsibench) · 2026-12-26
    - [TwinEnv-Bench：环境适应的反事实双沙箱评测](../../updates/2026-12-22/#twinenv-bench) · 2026-12-22
    - [MORL：多编排联合强化学习](../../updates/2026-12-17/#morl) · 2026-12-17
    - [Variable-Loop Transformer：深层自教浅层](../../updates/2026-12-15/#variable-loop-transformer) · 2026-12-15
    - [RSI-Verifier：双阶段校准验证](../../updates/2026-12-15/#rsi-verifier) · 2026-12-15
    - [IPD：迭代提示蒸馏域适配](../../updates/2026-12-08/#ipd) · 2026-12-08
    - [TransHarness：可迁移脚手架演化](../../updates/2026-11-26/#transharness) · 2026-11-26
    - [RLM-27B：脚手架组合泛化](../../updates/2026-11-24/#rlm-27b) · 2026-11-24
    - [自进化多模态智能体的跨场景综述与迁移分析](../../updates/2026-11-12/#item-68) · 2026-11-12
    - [表面之下：智能体演化中被忽视的可靠性、成本与迁移问题](../../updates/2026-11-08/#item-41) · 2026-11-08
    - [Harness-S：从同源脚手架学习实现可泛化智能体训练](../../updates/2026-11-06/#harness-s) · 2026-11-06
    - [The Trinity：能力驱动的多模态智能体递归自我改进](../../updates/2026-10-29/#the-trinity) · 2026-10-29
14. **增益归因控制成本**：开发集增益应扣除随模型而异的判分偏差及交互、词元、能耗成本，分开审计累计收益、编辑可靠性与能力上限；Best-of-n增益须Oracle抽审，静态补测不可靠。
    - [Beyond Warm Starts：发现优势≠部署增益](../../updates/2026-12-30/#beyond-warm-starts) · 2026-12-30
    - [Goodhart幻象：基准判分错误扭曲排行与优化](../../updates/2026-12-25/#goodhart) · 2026-12-25
    - [已知生成过程审计：验证增益测真](../../updates/2026-12-15/#item-106) · 2026-12-15
    - [ZGCM-1.5-27B：环境任务递归后训练](../../updates/2026-12-08/#zgcm-1-5-27b) · 2026-12-08
    - [MinRSI：极简递归自我改进](../../updates/2026-12-08/#minrsi) · 2026-12-08
    - [Measure Then Revise：实测修订预算路由](../../updates/2026-12-01/#measure-then-revise) · 2026-12-01
    - [Sleep：循环前向提升上下文适应](../../updates/2026-11-25/#sleep) · 2026-11-25
    - [Gemini 4 Neon：低成本高分推理](../../updates/2026-11-25/#gemini-4-neon) · 2026-11-25
    - [Gemini 4 Hydrogen：半量Token高分推理](../../updates/2026-11-21/#gemini-4-hydrogen-token) · 2026-11-21
    - [Grokking：顿悟不改训练能效走势](../../updates/2026-11-16/#grokking) · 2026-11-16
    - [RSI 持续进步评测：从 RSIBench-Data 到 S³Gym](../../updates/2026-11-13/#rsi-rsibench-data-s-gym) · 2026-11-13
    - [示例解答会掩盖自生成训练数据中的规则组合能力成本](../../updates/2026-11-12/#item-106) · 2026-11-12
    - [数据策展究竟提升上限还是加速训练？](../../updates/2026-10-29/#item-73) · 2026-10-29
    - [BiPA：用二部归因重新评估智能体技能优化](../../updates/2026-10-29/#bipa) · 2026-10-29
15. **抽象评测拆解瓶颈**：流体智能基准区分力数月即耗尽，分数须核对时点、官方验证与所用集；评测按未见规则与外推难度分级、拆分感知到表征瓶颈，披露脚手架与推理预算，单一总分不代表抽象迁移。
    - [ARC-AGI-3：交互推理基准年内饱和](../../updates/2026-12-27/#arc-agi-3) · 2026-12-27
    - [ARC-AGI-3D：抽象目标驱动的三维任务评测](../../updates/2026-12-19/#arc-agi-3d) · 2026-12-19
    - [GPT-6.3 Astra：框架敏感的ARC新纪录](../../updates/2026-12-17/#gpt-6-3-astra-arc) · 2026-12-17
    - [VideoGym：七级视频推理泛化评测](../../updates/2026-12-16/#videogym) · 2026-12-16
    - [Idea Gap：关键创意缺口测量](../../updates/2026-12-08/#idea-gap) · 2026-12-08
    - [Grokking：训练前定位泛化子空间](../../updates/2026-11-25/#grokking) · 2026-11-25
    - [AgriManager：农业策略模式迁移评测](../../updates/2026-11-24/#agrimanager) · 2026-11-24
    - [ORION：精确规范状态监督](../../updates/2026-11-23/#orion) · 2026-11-23
    - [Rigel-Ladon：选项数准确率定律](../../updates/2026-11-20/#rigel-ladon) · 2026-11-20
    - [SelfImprove-Bench：自改进智能体泛化能力评测](../../updates/2026-11-06/#selfimprove-bench) · 2026-11-06
    - [SARBLOH：空间感知主导 ARC-AGI-3 交互推理](../../updates/2026-11-06/#sarbloh-arc-agi-3) · 2026-11-06
    - [规模化 ConceptARC：评估推理模型的概念理解](../../updates/2026-11-06/#conceptarc) · 2026-11-06
<!-- experience-seen: 2026-12-25/digpro 2026-12-25/goodhart 2026-12-26/coles-llm 2026-12-26/how-models-memorize-vs-generalize 2026-12-26/item-48 2026-12-26/pass-k 2026-12-26/rsibench 2026-12-27/arc-agi-3 2026-12-30/beyond-warm-starts 2026-12-30/rcts 2027-01-01/selfimprove-bench-agent -->
<!-- research-experience:end -->

## 相关工作

**代码 / 框架**
- [SEAL](https://github.com/Continual-Intelligence/SEAL) — Self-Adapting Language Models：模型自生成微调数据与更新指令
- [marc](https://github.com/ekinakyurek/marc) — ARC 上测试时训练（TTT）的参考实现
- [ttt-lm-pytorch](https://github.com/test-time-training/ttt-lm-pytorch) — 测试时训练层（Learning to Learn at Test Time）
- [ARC-AGI-2](https://github.com/arcprize/ARC-AGI-2) — 强调流体智能的抽象推理基准
- [limit-of-RLVR](https://github.com/LeapLabTHU/limit-of-RLVR) — "RL 是否真正扩展推理边界"的实验代码
- [Intuitor](https://github.com/sunblaze-ucb/Intuitor) — 以自信度为内在奖励、无外部奖励的 RL
- [weak-to-strong](https://github.com/openai/weak-to-strong) — 弱到强泛化实验代码
- [Avalanche](https://github.com/ContinualAI/avalanche) — 持续学习端到端库

**论文**
- [SFT Memorizes, RL Generalizes: A Comparative Study of Foundation Model Post-training](https://arxiv.org/abs/2501.17161)
- [Does Reinforcement Learning Really Incentivize Reasoning Capacity in LLMs Beyond the Base Model?](https://arxiv.org/abs/2504.13837) — RLVR 的能力边界
- [RL's Razor: Why Online Reinforcement Learning Forgets Less](https://arxiv.org/abs/2509.04259) — 在线 RL 偏向 KL 最小解因而遗忘更少
- [Learning to Reason without External Rewards](https://arxiv.org/abs/2505.19590) — Intuitor，自信度驱动的泛化
- [Self-Adapting Language Models](https://arxiv.org/abs/2506.10943) — SEAL
- [The Surprising Effectiveness of Test-Time Training for Few-Shot Learning](https://arxiv.org/abs/2411.07279) — ARC 上 TTT 大幅提升
- [Learning to (Learn at Test Time): RNNs with Expressive Hidden States](https://arxiv.org/abs/2407.04620)
- [Titans: Learning to Memorize at Test Time](https://arxiv.org/abs/2501.00663)
- [Scaling LLM Test-Time Compute Optimally can be More Effective than Scaling Model Parameters](https://arxiv.org/abs/2408.03314)
- [Weak-to-Strong Generalization: Eliciting Strong Capabilities With Weak Supervision](https://arxiv.org/abs/2312.09390)
- [Grokking: Generalization Beyond Overfitting on Small Algorithmic Datasets](https://arxiv.org/abs/2201.02177) — 记忆到泛化的相变
- [Continual Learning of Large Language Models: A Comprehensive Survey](https://arxiv.org/abs/2404.16789)
