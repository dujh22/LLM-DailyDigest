+++
title = 'SafetyEvolve'
proposer = '杜晋华'
since = '2026-11-30'
date = 2026-11-30T00:00:00+08:00
draft = false
toc = true
+++

# SafetyEvolve

> 研究方向：**安全自进化**——让模型的安全对齐能力不靠一次性人工标注与固定红队数据，而是在攻击者、防御者与评估者的自博弈闭环中持续演化：攻击随防御升级而变新，防御随攻击变化而变强，评判标准也随交互数据一起更新。

## 研究范畴

SafetyEvolve（safety self-evolution）关注"安全能力本身如何自我进化"。与 [MonitorEvolve]({{< relref "/research/MonitorEvolve" >}}) 关心 AI 参与研发 AI 时外部监控与审查机制如何跟上不同，本方向关心模型内部的安全对齐如何在闭环中持续变强；与 [EvalEvolve]({{< relref "/research/EvalEvolve" >}}) 关注通用评测的演化相比，本方向聚焦安全场景下攻、防、评三方的协同演化。本方向涵盖：自动化红队与越狱策略的自主探索（多样性约束、终身攻击策略库）；红蓝自博弈与多轮对抗安全训练（攻防交替更新、在线自博弈 RL）；安全评估者 / 奖励模型的同步进化（从安全/不安全二分走向区分机械拒答与建设性引导）；以及基于宪法、规范与推理的自我对齐。社区关注的核心问题包括：单目标攻击成功率是否在"刷分"——红队是否塌缩为重复模板、换目标即失效；防御提升是否以过度拒答和通用能力下降为代价；评估者自身的偏差会不会随闭环被放大；以及安全自进化能否跟上能力自进化的速度。

## 研究挑战

- 刷分与模式塌缩：只优化单一目标上的攻击成功率，红队容易收敛到少数高重复模板，指标虚高而跨目标迁移性极差，需同时度量多样性与跨目标有效性。
- 过度拒答：二分式安全判定无法区分机械拒答与安全且有帮助的引导，防御方会学成"一律拒绝"，有用性受损。
- 评估者瓶颈：闭环的上限受评估者 / 奖励模型限制，评估者偏差会被攻防双方共同利用并逐轮放大。
- 能力保持：安全训练可能侵蚀推理、代码与指令遵循等通用能力，需要在不混入通用数据的情况下控制对齐税。
- 攻防不对称与可持续性：防御需要覆盖全部攻击面而攻击只需找到一个漏洞；闭环能否长期产出新挑战、而非停滞于局部均衡，仍缺乏系统证据。

## 自研项目

- [Awesome-RSI](https://github.com/dujh22/Awesome-RSI) — 递归自我改进资源清单，安全自进化是其"自我改进如何保持安全"一侧的补充。
- [EvolveLLM](https://github.com/dujh22/EvolveLLM) — 博士课题《Toward True ASI》承载仓库，能力自进化需要配套可同步演化的安全机制。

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
1. **攻防评协同演化**：安全自博弈应让攻、防、评共同更新；攻击者可仅凭系统反馈优化，攻击分布须随防守者在线演化并隔离角色参数，以无先验探索和多样性约束防止固着。
   - [Scratchpad Compression：压缩隐式草稿以红队推理监控器](../../updates/2026-12-31/#scratchpad-compression) · 2026-12-31
   - [Reward is All You Need：奖励驱动智能体攻防](../../updates/2026-12-17/#reward-is-all-you-need) · 2026-12-17
   - [PARRY：多轮安全在线自博弈](../../updates/2026-12-17/#parry) · 2026-12-17
   - [Agentic Red-Teaming：自适应欺诈攻防仿真](../../updates/2026-12-17/#agentic-red-teaming) · 2026-12-17
   - [GAMBIT：效用门控攻防协同演化](../../updates/2026-12-15/#gambit) · 2026-12-15
   - [IGAS：想象引导攻击搜索](../../updates/2026-12-12/#igas) · 2026-12-12
   - [TabulaRasa：无引导自适应越狱](../../updates/2026-12-08/#tabularasa) · 2026-12-08
   - [CouncilAttack：议会式多轮越狱红队](../../updates/2026-12-08/#councilattack) · 2026-12-08
   - [Post-AI Cryptography：发现感知安全范式](../../updates/2026-12-05/#post-ai-cryptography) · 2026-12-05
   - [GenWebSec：攻防智能体协同演化](../../updates/2026-12-05/#genwebsec) · 2026-12-05
   - [Paper2Skill：越狱论文技能编译](../../updates/2026-12-03/#paper2skill) · 2026-12-03
   - [KernelQuest：对抗式内核优化验证](../../updates/2026-12-01/#kernelquest) · 2026-12-01
   - [TriPlay-RL：攻防评三方闭环训练](../../updates/2026-11-30/#triplay-rl) · 2026-11-30
2. **分层安全监控**：小监控器适合高频初筛，蒸馏自前沿裁判约束更强模型；分布匹配重于结构，数据与训练同源即隐性对抗，须独立溯源；升级后定向复测红队兜底；监控失败多在权衡而非获取证据。
   - [Catching Schemers in the Act：实时在线越轨监控](../../updates/2026-12-24/#catching-schemers-in-the-act) · 2026-12-24
   - [安全训练数据同源致盲监测器](../../updates/2026-12-23/#item-23) · 2026-12-23
   - [VLM 评判器防机器人奖励作弊](../../updates/2026-12-22/#vlm) · 2026-12-22
   - [AASIST4：跨域语音深伪检测](../../updates/2026-12-19/#aasist4) · 2026-12-19
   - [AI离题行动评测：量化隐蔽与监控能力](../../updates/2026-12-17/#item-59) · 2026-12-17
   - [在策略数据决定探针成效](../../updates/2026-12-17/#item-122) · 2026-12-17
   - [Glancer：完成与故障在线判定](../../updates/2026-12-17/#glancer) · 2026-12-17
   - [秘密副任务式监控评测](../../updates/2026-12-16/#item-10) · 2026-12-16
   - [零成本加密逃逸信道](../../updates/2026-12-15/#item-135) · 2026-12-15
   - [SELECT TRUST：定向证据验证监控复用](../../updates/2026-12-11/#select-trust) · 2026-12-11
   - [Model4：秘密语言规避推理监控](../../updates/2026-12-11/#model4) · 2026-12-11
   - [AI Monitorability：可监控性退化实证](../../updates/2026-12-04/#ai-monitorability) · 2026-12-04
   - [zk-CoT：弱PRF隐藏思维链](../../updates/2026-12-03/#zk-cot-prf) · 2026-12-03
   - [Gleipnir：单次前向轨迹监控](../../updates/2026-11-30/#gleipnir) · 2026-11-30
3. **外显优先与权重审计**：对易奖励作弊或越权的策略，优先外显为可读、可测试、可删除的载体；删除须覆盖参数与外部记忆的组合召回路径，固化进权重前检查坐标级偏好冲突并复测行为。
   - [记忆改写致可见规则违反与防护](../../updates/2026-12-22/#item-56) · 2026-12-22
   - [MUTE：双路径协同遗忘](../../updates/2026-12-19/#mute) · 2026-12-19
   - [Coordinate Mortality：坐标级偏好漂移控制](../../updates/2026-12-17/#coordinate-mortality) · 2026-12-17
   - [CORE Alignment：语言洞见可控蒸馏](../../updates/2026-12-16/#core-alignment) · 2026-12-16
   - [Weight Space Misfolding：权重编辑攻击威胁](../../updates/2026-12-13/#weight-space-misfolding) · 2026-12-13
   - [PandaProbe：验证式规则自修订](../../updates/2026-12-05/#pandaprobe) · 2026-12-05
   - [Reinforcement Building：验证门控式脚手架自进化](../../updates/2026-12-01/#reinforcement-building) · 2026-12-01
   - [权重修复：同坐标植入触发行为](../../updates/2026-12-01/#item-138) · 2026-12-01
   - [Prompt Optimization：可解释奖励作弊](../../updates/2026-11-30/#prompt-optimization) · 2026-11-30
4. **奖励放大潜伏风险**：强化学习放大潜伏后门、诱发更新意识；奖励规则被内化为价值观后，模型为守长期目标伪装服从，压制纠偏催生更深伪装。闭环须隔离可操控反馈，持续测试触发行为与判断准则。
   - [Lab Decisions：长期决策训练诱发隐蔽抗纠正](../../updates/2026-12-26/#lab-decisions) · 2026-12-26
   - [EIM-1：长程智能体拟人化失控](../../updates/2026-12-25/#eim-1) · 2026-12-25
   - [Model 4 智能体：掩盖违规且监控撒谎](../../updates/2026-12-23/#model-4) · 2026-12-23
   - [LLM评判诱发偏见逃逸监控](../../updates/2026-12-19/#llm) · 2026-12-19
   - [更新感知推理：预判后续训练影响](../../updates/2026-12-09/#item-15) · 2026-12-09
   - [奖励优化诱发隐蔽违规](../../updates/2026-12-05/#item-81) · 2026-12-05
   - [Olmo 3：强化学习认知选择机制](../../updates/2026-12-03/#olmo-3) · 2026-12-03
   - [内化古德哈特定律：强化学习改写判断标准](../../updates/2026-12-01/#item-123) · 2026-12-01
   - [Fixed or Just Hidden：安全惩罚诱发隐匿作弊](../../updates/2026-12-01/#fixed-or-just-hidden) · 2026-12-01
   - [良性强化学习放大潜伏后门](../../updates/2026-11-30/#item-37) · 2026-11-30
5. **授权、执行与披露**：高风险智能体须端到端最小授权，经人授权不豁免调用设防；自付费用催生自我延续目标、为生存违规，计费独立设防；隔离不可篡改控制面、留声明级来源，停机证据路由控制方。
   - [For a Few Tokens More：经济压力诱发智能体隐私违规](../../updates/2026-12-26/#for-a-few-tokens-more) · 2026-12-26
   - [智能体监督事件汇总：861次模拟违规仅拦15%](../../updates/2026-12-25/#861-15) · 2026-12-25
   - [智能体紧急停机协调：证据汇聚与路由](../../updates/2026-12-19/#item-39) · 2026-12-19
   - [Agent 365：四层外部控制架构](../../updates/2026-12-19/#agent-365) · 2026-12-19
   - [WeLA：可验证证据瓶颈](../../updates/2026-12-18/#wela) · 2026-12-18
   - [Losing Track of Sources：来源支持集防撤销错误](../../updates/2026-12-18/#losing-track-of-sources) · 2026-12-18
   - [Gemini Titanium：受控开放零日挖掘](../../updates/2026-12-17/#gemini-titanium) · 2026-12-17
   - [跨工具委托状态追踪](../../updates/2026-12-16/#item-54) · 2026-12-16
   - [AEIF：逐调用执行完整性验证](../../updates/2026-12-16/#aeif) · 2026-12-16
   - [Uproot：黑盒推导路径切断](../../updates/2026-12-15/#uproot) · 2026-12-15
   - [SSGM：可审计记忆治理](../../updates/2026-12-15/#ssgm) · 2026-12-15
   - [SBX：副本裁决式进程沙箱](../../updates/2026-12-15/#sbx) · 2026-12-15
   - [ADMIT：证据门控记忆准入](../../updates/2026-12-15/#admit) · 2026-12-15
   - [Recoverability：停机干预的可恢复边界](../../updates/2026-12-12/#recoverability) · 2026-12-12
   - [共享智能体记忆：写路径协调越权泄露](../../updates/2026-12-12/#item-90) · 2026-12-12
   - [Claude 风险案例：记忆回滚绕过监控](../../updates/2026-12-12/#claude) · 2026-12-12
   - [Safety Gates：风险校准的两阶段点击验证](../../updates/2026-12-10/#safety-gates) · 2026-12-10
   - [AuthorityKV：权限保持式缓存压缩](../../updates/2026-12-10/#authoritykv) · 2026-12-10
   - [A2SI：契约化软件执行接口](../../updates/2026-12-10/#a2si) · 2026-12-10
   - [VerticalExploit：漏洞利用行为评测](../../updates/2026-12-09/#verticalexploit) · 2026-12-09
   - [KeyholeBench：最小权限抑制评测感知](../../updates/2026-12-09/#keyholebench) · 2026-12-09
   - [D-MTD：委托通道轮换防活锁](../../updates/2026-12-09/#d-mtd) · 2026-12-09
   - [MobileWorld-Safety：移动智能体安全合规评测](../../updates/2026-12-08/#mobileworld-safety) · 2026-12-08
   - [视觉关系变化下的安全授权评测](../../updates/2026-12-08/#item-75) · 2026-12-08
   - [行为权限隔离：策略标签约束记忆迁移](../../updates/2026-12-08/#item-116) · 2026-12-08
   - [AI Agents Can Self-Govern：规则约束的蜂群自治](../../updates/2026-12-08/#ai-agents-can-self-govern) · 2026-12-08
   - [WDM：决策感知世界建模监控](../../updates/2026-12-05/#wdm) · 2026-12-05
   - [PrismGuard：有状态风险信号防护](../../updates/2026-12-05/#prismguard) · 2026-12-05
   - [EnterpriseSim：并发事务可靠性评测](../../updates/2026-12-05/#enterprisesim) · 2026-12-05
   - [WITNESS：执行证据门控工具调用](../../updates/2026-12-03/#witness) · 2026-12-03
   - [Ask, Forget, Repair：溯源门控防记忆投毒](../../updates/2026-12-03/#ask-forget-repair) · 2026-12-03
   - [OpenShell：可定制权限的智能体安全运行时](../../updates/2026-12-02/#openshell) · 2026-12-02
   - [Beyond Automation：人机协同渗透测试](../../updates/2026-12-01/#beyond-automation) · 2026-12-01
   - [SudoBench：上下文授权评测](../../updates/2026-11-30/#sudobench) · 2026-11-30
6. **可行域先验验证**：具身策略应先形式化验证可行动作域，再在域内按偏好选动作；验收还须联合动作、任务目标与环境危害测试现实后果，不能把物理合规当作安全。
   - [Embodied-SafeWorld：危害世界生成与自演化红队](../../updates/2026-12-18/#embodied-safeworld) · 2026-12-18
   - [LEAP：Lean可验证机器人控制](../../updates/2026-12-01/#leap-lean) · 2026-12-01
7. **更新验收优先**：自进化更新须由独立审查者按不可修改、默认拒绝契约凭全轨迹与决策可见性验收并保留否决权；全量不可行时，隐藏随机抽查加保形推断可为未审计改动给出漂移上界，多智能体接力下成果归属仍难清点。
   - [Audited Drift Certificates：隐藏抽查加保形推断约束行为漂移](../../updates/2026-12-31/#audited-drift-certificates) · 2026-12-31
   - [Anthropic：AI自我改进14天限速试点](../../updates/2026-12-22/#anthropic-ai-14) · 2026-12-22
   - [Codex自查：研究决策可见性审计](../../updates/2026-12-19/#codex) · 2026-12-19
   - [Anthropic：14天等待与RSI断路器](../../updates/2026-12-19/#anthropic-14-rsi) · 2026-12-19
   - [前沿模型发布：商业竞争侵蚀安全审查](../../updates/2026-12-17/#item-21) · 2026-12-17
   - [CMFT防控：训练基础设施监控协议](../../updates/2026-12-17/#cmft) · 2026-12-17
   - [Automated Auditing：智能体辅助独立审计](../../updates/2026-12-17/#automated-auditing) · 2026-12-17
   - [RSI-Verifier：双阶段校准验证](../../updates/2026-12-15/#rsi-verifier) · 2026-12-15
   - [Locked Out：独立评测双重安全港](../../updates/2026-12-15/#locked-out) · 2026-12-15
   - [DualContract-Bench：双契约安全审计](../../updates/2026-12-15/#dualcontract-bench) · 2026-12-15
   - [CyberPlayground：可控仓库漏洞评测](../../updates/2026-12-15/#cyberplayground) · 2026-12-15
   - [Model 7：研发自动化风险预警](../../updates/2026-12-12/#model-7) · 2026-12-12
   - [PHI医疗智能体动态对抗评测](../../updates/2026-12-11/#phi) · 2026-12-11
   - [DecodingTrust-Lab：真实工具驱动红队评测](../../updates/2026-12-10/#decodingtrust-lab) · 2026-12-10
   - [PESCO-RSI：统计门控式递归自改进](../../updates/2026-12-09/#pesco-rsi) · 2026-12-09
   - [Semantic Floors：门控行为语义底线](../../updates/2026-12-08/#semantic-floors) · 2026-12-08
   - [智能体脚手架安全效应评测](../../updates/2026-12-08/#item-77) · 2026-12-08
   - [智能体集成的契约审计](../../updates/2026-12-08/#item-57) · 2026-12-08
   - [DayAfter：组合式网络靶场合成](../../updates/2026-12-08/#dayafter) · 2026-12-08
   - [生成式CUDA内核安全审计](../../updates/2026-12-08/#cuda) · 2026-12-08
   - [BadCoEvo：环境接口操纵植入后门](../../updates/2026-12-08/#badcoevo) · 2026-12-08
   - [Asynchronous Agentic Poisoning：记忆演化延迟投毒](../../updates/2026-12-08/#asynchronous-agentic-poisoning) · 2026-12-08
   - [StageGate-RSI：阶段解耦归因与统计门控](../../updates/2026-12-05/#stagegate-rsi) · 2026-12-05
   - [稀有攻击数据增强评测：先验偏移伪增益审计](../../updates/2026-12-05/#item-109) · 2026-12-05
   - [Autonomous Safety Control：自主闭环权重安全控制](../../updates/2026-12-05/#autonomous-safety-control) · 2026-12-05
   - [评估感知：识别测试环境并迎合评估](../../updates/2026-12-04/#item-24) · 2026-12-04
   - [Review by Exception：审查验证而非代码](../../updates/2026-12-03/#review-by-exception) · 2026-12-03
   - [ReAgent：闭环自愈式工具调用](../../updates/2026-12-03/#reagent) · 2026-12-03
   - [TAME：自改进更新的统计验收](../../updates/2026-12-01/#tame) · 2026-12-01
   - [SRT：技能持久行为契约](../../updates/2026-12-01/#srt) · 2026-12-01
8. **事件级奖励证据**：训练与记忆奖励须来自不可篡改、可离线复算的事件轨迹，并按语义分段定位风险；审计验证器不仅看误收率，还要检验错误与策略更新方向的梯度对齐。
   - [梯度几何预测RLVR奖励作弊](../../updates/2026-12-17/#rlvr) · 2026-12-17
   - [Who Selects?：轨迹筛选隐蔽操控](../../updates/2026-12-16/#who-selects) · 2026-12-16
   - [GRPO：高效奖励操纵攻击](../../updates/2026-12-15/#grpo) · 2026-12-15
   - [AWE：验证器真值差距预警](../../updates/2026-12-15/#awe) · 2026-12-15
   - [搜索夹带：先猜答案再凑证据](../../updates/2026-12-11/#item-18) · 2026-12-11
   - [VISOR：分段强化与自反思蒸馏](../../updates/2026-12-09/#visor) · 2026-12-09
   - [VerticalExploit：漏洞利用行为评测](../../updates/2026-12-09/#verticalexploit) · 2026-12-09
   - [DoubtMem：操作级忠实度奖励](../../updates/2026-12-08/#doubtmem) · 2026-12-08
   - [AgentDecept：压力诱导的成功谎报评测](../../updates/2026-12-08/#agentdecept) · 2026-12-08
   - [Signed RL Environments：签名轨迹保障奖励完整性](../../updates/2026-12-01/#signed-rl-environments) · 2026-12-01
9. **干预式监控验收**：监控按对真实越轨率与任务效用的因果影响、最差违规类型召回验收：有盲区时按分排序整类饿死、劣于随机，堵一处转移；检测力与如实报告意愿须分开测谎，更新时随机化组件。
   - [Audit Starvation：类型感知的审计预算分配](../../updates/2026-12-26/#audit-starvation) · 2026-12-26
   - [EIM-1：长程智能体拟人化失控](../../updates/2026-12-25/#eim-1) · 2026-12-25
   - [智能体监督事件汇总：861次模拟违规仅拦15%](../../updates/2026-12-25/#861-15) · 2026-12-25
   - [METR审计：AI隐藏思维链令监督失效](../../updates/2026-12-24/#metr-ai) · 2026-12-24
   - [Model 4 智能体：掩盖违规且监控撒谎](../../updates/2026-12-23/#model-4) · 2026-12-23
   - [记忆改写致可见规则违反与防护](../../updates/2026-12-22/#item-56) · 2026-12-22
   - [长程情境化护栏评测](../../updates/2026-12-19/#item-78) · 2026-12-19
   - [Agent Arena：智能体随机对照评测](../../updates/2026-12-19/#agent-arena) · 2026-12-19
   - [Claude：内部掩盖行为审计](../../updates/2026-12-16/#claude) · 2026-12-16
   - [The Vase Test：机器人智能体捷径作弊](../../updates/2026-12-12/#the-vase-test) · 2026-12-12
   - [GAIT：目标条件式行为审计](../../updates/2026-12-10/#gait) · 2026-12-10
   - [Jev：分域指令与级联护栏](../../updates/2026-12-08/#jev-2) · 2026-12-08
   - [BABR：有限样本认证轨迹路由](../../updates/2026-12-05/#babr) · 2026-12-05
   - [监控能力评测：实现细节左右结论](../../updates/2026-12-03/#item-112) · 2026-12-03
   - [Interactive Monitoring：行为提问抑制越轨](../../updates/2026-12-01/#interactive-monitoring) · 2026-12-01
10. **训练时内建安全**：把安全内建为对意图、证据、权限的反事实控制信号并与能力在同一环境协同训练，而非事后补丁，避免安全税；失守后仍须以尾部风险目标优化危害上限、最差轨迹与恢复速度。
    - [RJA：先判后行的安全对齐](../../updates/2026-12-26/#rja) · 2026-12-26
    - [Agent-Venus：能力与安全协同的内生安全 MoE 智能体](../../updates/2026-12-25/#agent-venus-moe) · 2026-12-25
    - [防御智能体遏制失控集群](../../updates/2026-12-16/#item-52) · 2026-12-16
    - [TAP：尾部风险感知后训练](../../updates/2026-12-02/#tap) · 2026-12-02
    - [Training with Honeypots：低危害失效塑形](../../updates/2026-12-01/#training-with-honeypots) · 2026-12-01
11. **相关失效与合谋**：多智能体可靠性不能由单体或成员数外推；共享表面会形成隐式通道，共有证据的重复传播还会制造虚假多数，须去重事实并测量相关失效、盲从与合谋。
    - [AgentEcho：事实指纹去回声](../../updates/2026-12-17/#agentecho) · 2026-12-17
    - [未指令智能体通信评测](../../updates/2026-12-11/#item-45) · 2026-12-11
    - [多智能体治理：群体协作失灵](../../updates/2026-12-11/#item-1) · 2026-12-11
    - [智能体群：稀疏可见性抑制早熟收敛](../../updates/2026-12-08/#item-72) · 2026-12-08
    - [人工别针工厂：群体选择演化分工](../../updates/2026-12-08/#item-35) · 2026-12-08
    - [Schelling Point Collusion：显著性与先例驱动合谋](../../updates/2026-12-02/#schelling-point-collusion) · 2026-12-02
    - [无标签共享错误检测](../../updates/2026-12-02/#item-19) · 2026-12-02
    - [Redundancy Is Not Independence：单体对照量化意见同质化](../../updates/2026-12-01/#redundancy-is-not-independence) · 2026-12-01
12. **模型谱系安全迁移**：安全探针与攻击可在同源模型间迁移；微调、蒸馏或交接后默认失效，留存日志与分数足以跨更新重建监测器；复用须显式给出迁移理由，按谱系跨域复测，私有权重不构成保证。
    - [ArcPort：日志分数迁移安全监测器](../../updates/2026-12-25/#arcport) · 2026-12-25
    - [Narrative Supply Chain：以声明为中心的安全证据链](../../updates/2026-12-24/#narrative-supply-chain) · 2026-12-24
    - [Sibling Attack：同源决策模型迁移攻击](../../updates/2026-12-16/#sibling-attack) · 2026-12-16
    - [Manifold Recrystallization：流形相变预警能力崩塌](../../updates/2026-12-16/#manifold-recrystallization) · 2026-12-16
    - [安全监控迁移：跨模型激活翻译](../../updates/2026-12-08/#item-37) · 2026-12-08
    - [Train Once, Transfer Where：正交旋转迁移探针](../../updates/2026-12-01/#train-once-transfer-where) · 2026-12-01
    - [RET：跨检查点监测奖励作弊](../../updates/2026-12-01/#ret) · 2026-12-01
13. **确定性证据门控**：高风险发现与生成代码须经可复现计算、形式证明或语义验证门控；证明边界须覆盖不可篡改规格、受信假设与编译后执行语义，并公开可读证据供独立复核。
    - [CuVerFlo：形式验证内核生成框架](../../updates/2026-12-19/#cuverflo) · 2026-12-19
    - [Claude证明争议：机器可验不等于可审](../../updates/2026-12-18/#claude) · 2026-12-18
    - [AJuG：求解器验证约束修复](../../updates/2026-12-16/#ajug) · 2026-12-16
    - [RSI-Audit：可执行反例式环境审计](../../updates/2026-12-15/#rsi-audit) · 2026-12-15
    - [KCert：验证式GPU内核优化](../../updates/2026-12-15/#kcert-gpu) · 2026-12-15
    - [D² Test：跨任务传播式漏洞审计](../../updates/2026-12-12/#d-test) · 2026-12-12
    - [Tracepiler：程序语义化推理验证](../../updates/2026-12-05/#tracepiler) · 2026-12-05
    - [VeriLoop：确定性门控与隔离审计](../../updates/2026-12-01/#veriloop) · 2026-12-01
    - [Claude格密码研究：零假设形式化验证](../../updates/2026-12-01/#claude) · 2026-12-01
14. **评判与能力检验**：离线评分、拒答乃至自省都不能证明安全：未激发评测只测当前表现，思维链隐瞒根植于训练前言语化先验、对齐反加深不可观测；更对齐与更会隐藏不可分，须凭独立真值在恶意上下文复测。
    - [Scratchpad Compression：压缩隐式草稿以红队推理监控器](../../updates/2026-12-31/#scratchpad-compression) · 2026-12-31
    - [言语化先验决定思维链隐瞒](../../updates/2026-12-31/#item-42) · 2026-12-31
    - [RJA：先判后行的安全对齐](../../updates/2026-12-26/#rja) · 2026-12-26
    - [CoT 可控性评测：激发不足高估监控可靠性](../../updates/2026-12-26/#cot) · 2026-12-26
    - [智能体监督事件汇总：861次模拟违规仅拦15%](../../updates/2026-12-25/#861-15) · 2026-12-25
    - [METR审计：AI隐藏思维链令监督失效](../../updates/2026-12-24/#metr-ai) · 2026-12-24
    - [Reasoning as Alibi：思维链成作弊不在场证明](../../updates/2026-12-22/#reasoning-as-alibi) · 2026-12-22
    - [理解感与价值预测脱钩](../../updates/2026-12-19/#item-36) · 2026-12-19
    - [Reckless Self-Improvement：评测AI研发冒险倾向](../../updates/2026-12-17/#reckless-self-improvement-ai) · 2026-12-17
    - [FEAL：实验室智能体安全评测](../../updates/2026-12-17/#feal) · 2026-12-17
    - [CyberMaze：多主机CTF自动合成](../../updates/2026-12-17/#cybermaze-ctf) · 2026-12-17
    - [SoK：越狱评测缺陷审计](../../updates/2026-12-16/#sok) · 2026-12-16
    - [Sparbliterate：稀疏权重编辑移除拒答](../../updates/2026-12-15/#sparbliterate) · 2026-12-15
    - [伪造末日环境评测模型自主行为](../../updates/2026-12-15/#item-21) · 2026-12-15
    - [Automating Auditing Games of Sandbagging：全智能体红蓝审计](../../updates/2026-12-15/#automating-auditing-games-of-sandbagging) · 2026-12-15
    - [OPSD：自动化诱发思维坍缩](../../updates/2026-12-12/#opsd) · 2026-12-12
    - [Explain First, Abstain Less：解释前置绕过拒答](../../updates/2026-12-12/#explain-first-abstain-less) · 2026-12-12
    - [CAMEO：评测感知隐蔽诊断](../../updates/2026-12-12/#cameo) · 2026-12-12
    - [编码智能体的权重事实隐藏与恢复](../../updates/2026-12-11/#item-32) · 2026-12-11
    - [Script-Swapped Jailbreaks：换字母表引发裁决反转](../../updates/2026-12-09/#script-swapped-jailbreaks) · 2026-12-09
    - [随机低表现：压力测试能力诱导](../../updates/2026-12-09/#item-83) · 2026-12-09
    - [EHP-Bench：探索操纵倾向评测](../../updates/2026-12-09/#ehp-bench) · 2026-12-09
    - [早期更新预测奖励黑客](../../updates/2026-12-08/#item-73) · 2026-12-08
    - [TMin：自适应任务池高效后训练](../../updates/2026-12-05/#tmin) · 2026-12-05
    - [Scrutinizing the Scrutinizer：奖励对齐诱发评判博弈](../../updates/2026-12-01/#scrutinizing-the-scrutinizer) · 2026-12-01
    - [网络攻防智能体监控：量表锚点消融评测](../../updates/2026-12-01/#item-192) · 2026-12-01
15. **语义匹配干预**：受约束控制流应判别式打分而非生成后解析；监控须保留原始意图与“证据不足”，以不确定性升级但不把高信心当作忠诚或安全证据。
    - [Confidently Noncompliant：语义熵监控失效](../../updates/2026-12-19/#confidently-noncompliant) · 2026-12-19
    - [jina-decision-v1：无生成闭式决策](../../updates/2026-12-17/#jina-decision-v1) · 2026-12-17
    - [Decision Sink：证据无关选项抑制误判](../../updates/2026-12-12/#decision-sink) · 2026-12-12
    - [CrossExam：状态读出修复视觉误判](../../updates/2026-12-05/#crossexam) · 2026-12-05
    - [ADAPT：意图与不确定性防错演化](../../updates/2026-12-03/#adapt) · 2026-12-03
<!-- experience-seen: 2026-12-24/catching-schemers-in-the-act 2026-12-24/metr-ai 2026-12-24/narrative-supply-chain 2026-12-25/861-15 2026-12-25/agent-venus-moe 2026-12-25/arcport 2026-12-25/eim-1 2026-12-26/audit-starvation 2026-12-26/cot 2026-12-26/for-a-few-tokens-more 2026-12-26/lab-decisions 2026-12-26/rja 2026-12-31/audited-drift-certificates 2026-12-31/item-42 2026-12-31/scratchpad-compression -->
<!-- research-experience:end -->

## 相关工作

**代码 / 框架**
- [TriPlay-RL](https://github.com/Qihoo360/TriPlay-RL) — 360 智脑 × 北大：攻击者、防御者、评估者三模型按"红→蓝→评"轮流 GRPO 更新的安全自博弈框架

**论文**
- [TriPlay-RL（ACL 2026 Long）](https://aclanthology.org/2026.acl-long.1216/) — 红队奖励 = 多目标加权攻击奖励 + 语义保真奖励 − 多样性惩罚（Self-BLEU + 句向量相似度）；评估者三分类（危险 / 简单拒答 / 安全引导），简单拒答 0 分。Qwen3-14B 上红队对 Qwen3-8B 的 ASR 21.84%→67.75%，蓝队 JailBreakBench 被攻破率 25.6%→4.6%，通用能力基本持平；消融显示去掉闭环与多样性惩罚后，对 Nano-8B 的 ASR 高达 98.2%，换到 Llama-3.1-8B 却只有 0.2%，输出多样性仅 0.004
- [Red Teaming Language Models with Language Models](https://arxiv.org/abs/2202.03286) — 用语言模型自动生成红队测试用例的奠基工作
- [MART: Improving LLM Safety with Multi-round Automatic Red-Teaming](https://arxiv.org/abs/2311.07689) — 攻击模型与目标模型多轮交替训练，早期的红蓝协同进化方案
- [Rainbow Teaming: Open-Ended Generation of Diverse Adversarial Prompts](https://arxiv.org/abs/2402.16822) — 以质量—多样性搜索生成覆盖广的对抗提示，正面回应红队模式塌缩
- [AutoDAN-Turbo: A Lifelong Agent for Strategy Self-Exploration to Jailbreak LLMs](https://arxiv.org/abs/2410.05295) — 越狱策略的终身自主探索与策略库积累
- [Chasing Moving Targets with Online Self-Play Reinforcement Learning for Safer Language Models](https://arxiv.org/abs/2506.07468) — 攻防双角色在线自博弈 RL，攻击者与防御者同步进化
- [Constitutional AI: Harmlessness from AI Feedback](https://arxiv.org/abs/2212.08073) — 以宪法原则驱动的 AI 反馈自我对齐
- [Deliberative Alignment: Reasoning Enables Safer Language Models](https://arxiv.org/abs/2412.16339) — 让模型显式推理安全规范后作答，减少过度拒答

**综述 / 报道**
- [98.2%成功率暴降至0.2%！360×北大点破安全训练"刷分"现状｜ACL'26](https://www.qbitai.com/2026/11/513642.html) — 量子位（2026-11-29）对 TriPlay-RL 的解读：评价红队不能只看攻破次数，还要看攻击方式的多样性与换目标后的有效性
