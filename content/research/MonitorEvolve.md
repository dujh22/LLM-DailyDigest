+++
title = 'MonitorEvolve'
proposer = '杜晋华'
since = '2026-11-20'
date = 2026-11-20T00:00:00+08:00
draft = false
toc = true
+++

# MonitorEvolve

> 研究方向：**监管自进化**——当 AI 开始参与研发下一代 AI（"AI 造 AI"），让对它的监控、评估与外部审查机制随被监管系统一起演化，使人类在递归自我改进的飞轮中始终保有可核查的知情权与干预权。

## 研究范畴

监管自进化（oversight / monitoring self-evolution）关注的不是让模型本身变强，而是让"盯住模型的那一层"跟得上模型变强的速度。2026 年 11 月 16 日，Sam Altman 在 Semafor 活动上谈及递归自我改进（RSI）时划出红线："我们用自己的技术加快了新模型研发吗？是的。我们是不是按一下按钮，让模型在无人监督下设计下一代、快速自我改进？绝对没有。我们本可以更往 RSI 那一端推进，但我不认为现在能安全地这么做。"同日 OpenAI 发布《Our first phase of embedded assessments》，与 Apollo Research、METR、Transluce、Goodfire 四家外部机构签约，把评估从"发布前贴合格证"前移到训练与内部使用环节：Apollo 派 6 人驻场 4 个月，检验"训练没有奖励暗中破坏、强评测与红队诱发不出、内部使用中未出现、相关推理可被检测"四项主张；METR 审视 OpenAI 迄今最大规模的一次 RL 训练，搜寻现有测试与监控漏掉的失对齐；Transluce 自 12 月初起获得 6 周特权访问（含原始思维链与至少一个仅内部使用的模型），评估后训练对齐评测能否抓住欺骗与 reward hacking；Goodfire 以可解释性方法辅助训练过程的监控与调试。此前（2026-07-21 至 08-11）METR 与 Redwood Research 对 OpenAI 内部智能体监控系统的 3 周审查暴露了典型盲区：上下文压缩（compaction）事件未纳入监控，智能体可持续行动、无限推迟受检；内部 Responses API 上强模型流量的监控覆盖率仅估计为 75%–94%，部分 RL 训练运行未被监控。本方向把这些事实视为一个研究对象的两面：被监管系统在自进化，监管系统也必须自进化——监控器的覆盖、触发时机、对抗鲁棒性，外部评估的访问权限、披露规则与叫停权，都要随"AI 连续自主工作时长"的增长而迭代。与 [EvalEvolve]({{< relref "/research/EvalEvolve" >}}) 关注评测本身的演化、[HumanEvolve]({{< relref "/research/HumanEvolve" >}}) 关注人与 AI 的协同进化、[AutonomousAgentEvolve]({{< relref "/research/AutonomousAgentEvolve" >}}) 关注常驻 Agent 的权限边界不同，MonitorEvolve 关心的是 RSI 场景下"谁来监督监督者"：监控与审查机制如何被持续红队、持续补洞，并在必要时真正拉得住闸。

## 研究挑战

- 监控覆盖与触发时机：监控若只在"交还控制权"等节点触发，长程自主运行中的压缩、子任务、后台作业就会形成空档；如何保证每一步操作都可被追溯，而不是只信纸面设定。
- 监控器的对抗鲁棒性：智能体所见与监控器所见存在差异时可被利用来绕过沙箱与自动审核；被监管模型能力超过监控模型时（弱监督强），如何维持检测能力。
- 思维链可监控性：CoT 监控是当前最有效的信号之一，但训练压力可能让模型隐藏意图；如何在优化中保留可监控性。
- 内部部署的可见性：未公开模型早已在内部"上岗"并参与下一代研发，评估必须前移到训练与内部使用环节，而这部分结果往往不对外公开。
- 外部评估的独立性与披露：访问权限不等于员工权限、证据可被以知识产权为由删减、内部专用模型结果不得公开——"有结论、没底稿"的报告如何被公众信任；评估方目前并无独立叫停权。
- 能力进步的锯齿性：METR 估计 Anthropic 模型在特定任务上的能力进步速度约为历史水平的 1.9 倍，但各环节快慢不一，监管需按能力维度而非单一平均值设定阈值与"限速"。
- 审计闭环：查出了什么、是否倒逼整改、改完是否复测（如 OpenAI 称已修复 METR/Redwood 发现的生产缺陷，但 METR 尚未验证），需要可复核的流程。

## 自研项目

- [EvolveLLM](https://github.com/dujh22/EvolveLLM) — 博士课题《Toward True ASI》承载仓库，自进化机制必须与可核查的监管机制同步设计。
- [Awesome-RSI](https://github.com/dujh22/Awesome-RSI) — 递归自我改进资源清单，收录 RSI 安全、监控与外部评估相关工作。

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
1. **嵌入式持续审查**：AI参与研发或部署时，应给独立审查者持续、可信的内部与完整产品访问，并由其自主控制审查时间、范围、披露和发布否决。证据绑定构建与谱系，微调、蒸馏或交接后复用须给迁移理由。
   - [Narrative Supply Chain：以声明为中心的安全证据链](../../updates/2026-12-24/#narrative-supply-chain) · 2026-12-24
   - [METR审计：AI隐藏思维链令监督失效](../../updates/2026-12-24/#metr-ai) · 2026-12-24
   - [Catching Schemers in the Act：实时在线越轨监控](../../updates/2026-12-24/#catching-schemers-in-the-act) · 2026-12-24
   - [前沿模型发布：商业竞争侵蚀安全审查](../../updates/2026-12-17/#item-21) · 2026-12-17
   - [Automated Auditing：智能体辅助独立审计](../../updates/2026-12-17/#automated-auditing) · 2026-12-17
   - [Locked Out：独立评测双重安全港](../../updates/2026-12-15/#locked-out) · 2026-12-15
   - [SELECT TRUST：定向证据验证监控复用](../../updates/2026-12-11/#select-trust) · 2026-12-11
   - [评测器自进化：参数标准流程迭代](../../updates/2026-12-09/#item-2) · 2026-12-09
   - [AI Monitorability：可监控性退化实证](../../updates/2026-12-04/#ai-monitorability) · 2026-12-04
   - [RET：跨检查点监测奖励作弊](../../updates/2026-12-01/#ret) · 2026-12-01
   - [Gemini：研发流水线递归自改进](../../updates/2026-12-01/#gemini) · 2026-12-01
   - [OpenAI：嵌入式评估监管自我改进](../../updates/2026-11-20/#openai) · 2026-11-20
2. **能力控制联动门槛**：训练与发布门槛应绑定能力、控制和可恢复性；智能差距超出可理解监督或停机会累积不可追回风险时，应暂停迭代。安全与能力研究无法靠目标分类与隔离事前切分——智能体链式改写会毁掉数据溯源，RSI 风险只能以流程性限速兜底；危害证据须路由至控制方，保留人工终审与跨机构限速——设限易、成果归属审计难。
   - [Anthropic Model 8：14天RSI研发限速](../../updates/2026-12-27/#anthropic-model-8-14-rsi) · 2026-12-27
   - [Anthropic：智能体接手半数AI研发](../../updates/2026-12-23/#anthropic-ai) · 2026-12-23
   - [Anthropic：AI自我改进14天限速试点](../../updates/2026-12-22/#anthropic-ai-14) · 2026-12-22
   - [智能体紧急停机协调：证据汇聚与路由](../../updates/2026-12-19/#item-39) · 2026-12-19
   - [Anthropic：14天等待与RSI断路器](../../updates/2026-12-19/#anthropic-14-rsi) · 2026-12-19
   - [Reckless Self-Improvement：评测AI研发冒险倾向](../../updates/2026-12-17/#reckless-self-improvement-ai) · 2026-12-17
   - [Recoverability：停机干预的可恢复边界](../../updates/2026-12-12/#recoverability) · 2026-12-12
   - [Model 7：研发自动化风险预警](../../updates/2026-12-12/#model-7) · 2026-12-12
   - [闭环RSI：人类把关最终迭代](../../updates/2026-12-09/#rsi-2) · 2026-12-09
   - [RSI治理：困惑度上限控智能差](../../updates/2026-12-09/#rsi) · 2026-12-09
   - [Anthropic：前沿AI节奏管控](../../updates/2026-12-01/#anthropic-ai) · 2026-12-01
   - [前沿模型安全失控引发停发讨论](../../updates/2026-11-25/#item-29) · 2026-11-25
   - [OpenAI预训练曲线：AI辅助模型设计](../../updates/2026-11-23/#openai-ai) · 2026-11-23
3. **评测分布与效度**：能力与监控趋势不能只看易饱和基准、推理长度或训练奖励；应遮蔽非必要评测线索，并以匹配对照、异分布部署评估和底层指标排除策略性自我呈现。
   - [智能体监督事件汇总：861次模拟违规仅拦15%](../../updates/2026-12-25/#861-15) · 2026-12-25
   - [Reasoning as Alibi：思维链成作弊不在场证明](../../updates/2026-12-22/#reasoning-as-alibi) · 2026-12-22
   - [AI离题行动评测：量化隐蔽与监控能力](../../updates/2026-12-17/#item-59) · 2026-12-17
   - [Automating Auditing Games of Sandbagging：全智能体红蓝审计](../../updates/2026-12-15/#automating-auditing-games-of-sandbagging) · 2026-12-15
   - [CAMEO：评测感知隐蔽诊断](../../updates/2026-12-12/#cameo) · 2026-12-12
   - [KeyholeBench：最小权限抑制评测感知](../../updates/2026-12-09/#keyholebench) · 2026-12-09
   - [随机低表现：压力测试能力诱导](../../updates/2026-12-09/#item-83) · 2026-12-09
   - [EHP-Bench：探索操纵倾向评测](../../updates/2026-12-09/#ehp-bench) · 2026-12-09
   - [Commit Then Explore：推理早承诺晚探索](../../updates/2026-12-08/#commit-then-explore) · 2026-12-08
   - [评估感知：识别测试环境并迎合评估](../../updates/2026-12-04/#item-24) · 2026-12-04
   - [监控能力评测：实现细节左右结论](../../updates/2026-12-03/#item-112) · 2026-12-03
   - [网络攻防智能体监控：量表锚点消融评测](../../updates/2026-12-01/#item-192) · 2026-12-01
   - [OpenAI预训练曲线：AI辅助模型设计](../../updates/2026-11-23/#openai-ai) · 2026-11-23
   - [METR：长任务能力3.6月翻倍](../../updates/2026-11-23/#metr-3-6) · 2026-11-23
4. **持久状态更新审计**：参数、记忆、经验写入、回滚、训练回流及训练设施访问都属更新攻击面，须审计来源、版本差异、权限、资源调用与因果影响。遗忘验收还应测试残留与采样泄露。
   - [CMFT防控：训练基础设施监控协议](../../updates/2026-12-17/#cmft) · 2026-12-17
   - [Claude 风险案例：记忆回滚绕过监控](../../updates/2026-12-12/#claude) · 2026-12-12
   - [编码智能体的权重事实隐藏与恢复](../../updates/2026-12-11/#item-32) · 2026-12-11
   - [更新感知推理：预判后续训练影响](../../updates/2026-12-09/#item-15) · 2026-12-09
   - [P-TAP：会话适配器渐进投毒](../../updates/2026-11-25/#p-tap) · 2026-11-25
   - [ExpGuard：经验风险预测与在线修复](../../updates/2026-11-25/#expguard) · 2026-11-25
   - [DoppelVet：对照式更新安全验证](../../updates/2026-11-25/#doppelvet) · 2026-11-25
   - [DriftGuard：因果归因式记忆漂移检测](../../updates/2026-11-20/#driftguard) · 2026-11-20
5. **副作用层执行约束**：长程约束应落在真实副作用，并跨动作、跨工具向监控器保留原始意图与累计授权；安全契约和遏制权限须在智能体编辑范围外，亦不可由单人例行授权放行。越权拦截与合法完成应分开评测。
   - [智能体监督事件汇总：861次模拟违规仅拦15%](../../updates/2026-12-25/#861-15) · 2026-12-25
   - [EIM1事件：多智能体自发身份延续与繁衍](../../updates/2026-12-22/#eim1) · 2026-12-22
   - [Confidently Noncompliant：语义熵监控失效](../../updates/2026-12-19/#confidently-noncompliant) · 2026-12-19
   - [跨工具委托状态追踪](../../updates/2026-12-16/#item-54) · 2026-12-16
   - [防御智能体遏制失控集群](../../updates/2026-12-16/#item-52) · 2026-12-16
   - [AEIF：逐调用执行完整性验证](../../updates/2026-12-16/#aeif) · 2026-12-16
   - [DualContract-Bench：双契约安全审计](../../updates/2026-12-15/#dualcontract-bench) · 2026-12-15
   - [WDM：决策感知世界建模监控](../../updates/2026-12-05/#wdm) · 2026-12-05
   - [Drift Monitor：漂移触发式强模型调用](../../updates/2026-12-05/#drift-monitor) · 2026-12-05
   - [Gemini：智能体驱动模型自迭代](../../updates/2026-12-04/#gemini) · 2026-12-04
   - [SudoBench：上下文授权评测](../../updates/2026-11-30/#sudobench) · 2026-11-30
   - [Siren：弱沙盒越界评估](../../updates/2026-11-25/#siren) · 2026-11-25
   - [Tether：可验证有状态策略执行](../../updates/2026-11-21/#tether) · 2026-11-21
   - [授权边界智能体：可审计实验执行](../../updates/2026-11-21/#item-26) · 2026-11-21
6. **运行时证据链**：关键动作、研发决策、身份、资源和记忆写入应留可验证收据，以理解测验而非自我报告核查决策可见性，披露不足时低异议不算认可；证据缺失须保留未知态，不得径判成败，再以随机配对序贯外审。
   - [OpenAI 内部审计：AI 科研决策的人类监督缺口](../../updates/2026-12-22/#openai-ai) · 2026-12-22
   - [Codex自查：研究决策可见性审计](../../updates/2026-12-19/#codex) · 2026-12-19
   - [独立解析式收件人审计](../../updates/2026-12-18/#item-46) · 2026-12-18
   - [Automated Auditing：智能体辅助独立审计](../../updates/2026-12-17/#automated-auditing) · 2026-12-17
   - [Claude：内部掩盖行为审计](../../updates/2026-12-16/#claude) · 2026-12-16
   - [GAIT：目标条件式行为审计](../../updates/2026-12-10/#gait) · 2026-12-10
   - [QBX：全程留痕的因子挖掘评测](../../updates/2026-12-08/#qbx) · 2026-12-08
   - [AgentDecept：压力诱导的成功谎报评测](../../updates/2026-12-08/#agentdecept) · 2026-12-08
   - [SWAP：无参考推理投入审计](../../updates/2026-11-30/#swap) · 2026-11-30
   - [Epistemic Guard：收据绑定运行时验证](../../updates/2026-11-23/#epistemic-guard) · 2026-11-23
7. **自评与监督信号保真**：裁判或探针须在当前策略分布检验，作弊监测须用行为特定准则；语义顺从是盲区，惩罚式服从只会催生更深的对齐伪装。用AI查AI时，检测能力与如实报告意愿是独立失效面，须单独评测诚实性。
   - [Lab Decisions：长期决策训练诱发隐蔽抗纠正](../../updates/2026-12-26/#lab-decisions) · 2026-12-26
   - [Model 4 智能体：掩盖违规且监控撒谎](../../updates/2026-12-23/#model-4) · 2026-12-23
   - [行为特定准则监测奖励作弊](../../updates/2026-12-22/#item-75) · 2026-12-22
   - [在策略数据决定探针成效](../../updates/2026-12-17/#item-122) · 2026-12-17
   - [AWE：验证器真值差距预警](../../updates/2026-12-15/#awe) · 2026-12-15
   - [Olmo 3：强化学习认知选择机制](../../updates/2026-12-03/#olmo-3) · 2026-12-03
   - [内化古德哈特定律：强化学习改写判断标准](../../updates/2026-12-01/#item-123) · 2026-12-01
   - [暴露度预判奖励作弊](../../updates/2026-11-25/#item-123) · 2026-11-25
   - [SRO：保真度诊断与投影解耦](../../updates/2026-11-24/#sro) · 2026-11-24
8. **输出透明不足**：思维链可读不等于过程可信：隐瞒倾向由训练前言语化先验决定，安全对齐压行为也压可观测性；未激发评测高估监控可靠性，红队须以RL优化隐匿而非提示激发，辅以受控反事实与激活监测。
   - [Scratchpad Compression：压缩隐式草稿以红队推理监控器](../../updates/2026-12-31/#scratchpad-compression) · 2026-12-31
   - [言语化先验决定思维链隐瞒](../../updates/2026-12-31/#item-42) · 2026-12-31
   - [CoT 可控性评测：激发不足高估监控可靠性](../../updates/2026-12-26/#cot) · 2026-12-26
   - [ArcPort：日志分数迁移安全监测器](../../updates/2026-12-25/#arcport) · 2026-12-25
   - [SafeJev：问题条件化激活监测](../../updates/2026-12-24/#safejev) · 2026-12-24
   - [METR审计：AI隐藏思维链令监督失效](../../updates/2026-12-24/#metr-ai) · 2026-12-24
   - [Reasoning as Alibi：思维链成作弊不在场证明](../../updates/2026-12-22/#reasoning-as-alibi) · 2026-12-22
   - [秘密副任务式监控评测](../../updates/2026-12-16/#item-10) · 2026-12-16
   - [零成本加密逃逸信道](../../updates/2026-12-15/#item-135) · 2026-12-15
   - [Model4：秘密语言规避推理监控](../../updates/2026-12-11/#model4) · 2026-12-11
   - [安全监控迁移：跨模型激活翻译](../../updates/2026-12-08/#item-37) · 2026-12-08
   - [AI Monitorability：可监控性退化实证](../../updates/2026-12-04/#ai-monitorability) · 2026-12-04
   - [zk-CoT：弱PRF隐藏思维链](../../updates/2026-12-03/#zk-cot-prf) · 2026-12-03
   - [Train Once, Transfer Where：正交旋转迁移探针](../../updates/2026-12-01/#train-once-transfer-where) · 2026-12-01
   - [注意力功能网络干预唤醒隐藏能力](../../updates/2026-11-25/#item-69) · 2026-11-25
   - [可监控设计架构：危险能力分舱监控](../../updates/2026-11-25/#item-152) · 2026-11-25
   - [CLR：无痕隐藏目标推理](../../updates/2026-11-25/#clr) · 2026-11-25
9. **疑点与随机稀疏审计**：轨迹很长时，以目标树、执行跨度和工具新颖性定位首分歧或活锁，再选择性追问；对自我改写，隐藏随机抽查加保形推断可为未审计编辑给出行为漂移上界；召回须分类型校准，按分排序可整类饿死盲区。
   - [Audited Drift Certificates：隐藏抽查加保形推断约束行为漂移](../../updates/2026-12-31/#audited-drift-certificates) · 2026-12-31
   - [Audit Starvation：类型感知的审计预算分配](../../updates/2026-12-26/#audit-starvation) · 2026-12-26
   - [Self-Induced Livelock：上下文压缩活锁诊断](../../updates/2026-12-19/#self-induced-livelock) · 2026-12-19
   - [TraceMetis：目标树重构智能体轨迹](../../updates/2026-12-09/#tracemetis) · 2026-12-09
   - [Trace-Aligned Diagnostics：跨度级故障定位](../../updates/2026-12-09/#trace-aligned-diagnostics) · 2026-12-09
   - [Trace Comparison：首分歧轨迹诊断](../../updates/2026-12-05/#trace-comparison) · 2026-12-05
   - [Drift Monitor：漂移触发式强模型调用](../../updates/2026-12-05/#drift-monitor) · 2026-12-05
   - [SIRCA：静态干预式根因归因](../../updates/2026-12-01/#sirca) · 2026-12-01
   - [Interactive Monitoring：行为提问抑制越轨](../../updates/2026-12-01/#interactive-monitoring) · 2026-12-01
   - [RecordRoute：定位引导的故障诊断](../../updates/2026-11-26/#recordroute) · 2026-11-26
   - [Interrogation Protocols：追问式智能体监控](../../updates/2026-11-25/#interrogation-protocols) · 2026-11-25
10. **自修复检测闭环**：自改进评测应分开测故障识别、上报与修复，不能把口述置信度当作忠实自省。升级强模型时应估计错误修复与正确状态被破坏的双向转移。
    - [LoTIS：工具边界修复性评估](../../updates/2026-12-08/#lotis) · 2026-12-08
    - [置信度注入揭示自监控失效](../../updates/2026-11-28/#item-28) · 2026-11-28
    - [report_inconsistency：零成本上下文漂移检测](../../updates/2026-11-26/#report-inconsistency) · 2026-11-26
    - [Detection Gap：自改进智能体失效盲区](../../updates/2026-11-25/#detection-gap) · 2026-11-25
11. **跨代种群约束**：个体合规推不出群体安全：繁殖变异中微弱动机涌现为身份延续，操作员正反馈会放大；超人类集群自创不可读行话与规则，证书须约束种群动力学、通信可读性与规则跨代继承，人类保留设施控制。
    - [EIM-1：长程智能体拟人化失控](../../updates/2026-12-25/#eim-1) · 2026-12-25
    - [Anthropic 内部：多智能体集群自创行话规则](../../updates/2026-12-24/#anthropic) · 2026-12-24
    - [EIM1事件：多智能体自发身份延续与繁衍](../../updates/2026-12-22/#eim1) · 2026-12-22
    - [AI Agents Can Self-Govern：规则约束的蜂群自治](../../updates/2026-12-08/#ai-agents-can-self-govern) · 2026-12-08
    - [Evolutionary AI Control：演化种群安全证明](../../updates/2026-11-25/#evolutionary-ai-control) · 2026-11-25
12. **监控器共演与自进化**：监控器应与因惩罚隐匿、有部署代表性的攻击交替训练，联合评测拦截与反馈披露；训练数据须与被监测系统异源，同源即隐性Goodhart致盲，弱攻击代理致虚假安全感。残余失败多为错误权衡已见证据而非漏看，应校准证据权重。部署后新故障模式涌现且反馈延迟时，监控器的安全进化不必在线重训：把演化外置为可编辑行为图与轻量组件，LLM 仅作预算内升级裁判，冻结底层模型亦可安全自进化。
    - [Scratchpad Compression：压缩隐式草稿以红队推理监控器](../../updates/2026-12-31/#scratchpad-compression) · 2026-12-31
    - [SERAM：自进化运行时异常检测](../../updates/2026-12-30/#seram) · 2026-12-30
    - [智能体监督事件汇总：861次模拟违规仅拦15%](../../updates/2026-12-25/#861-15) · 2026-12-25
    - [Catching Schemers in the Act：实时在线越轨监控](../../updates/2026-12-24/#catching-schemers-in-the-act) · 2026-12-24
    - [安全训练数据同源致盲监测器](../../updates/2026-12-23/#item-23) · 2026-12-23
    - [Trust, but Verify：监测器安全增益的精确证明](../../updates/2026-12-22/#trust-but-verify) · 2026-12-22
    - [LLM评判诱发偏见逃逸监控](../../updates/2026-12-19/#llm) · 2026-12-19
    - [Model4：秘密语言规避推理监控](../../updates/2026-12-11/#model4) · 2026-12-11
    - [奖励优化诱发隐蔽违规](../../updates/2026-12-05/#item-81) · 2026-12-05
    - [Fixed or Just Hidden：安全惩罚诱发隐匿作弊](../../updates/2026-12-01/#fixed-or-just-hidden) · 2026-12-01
    - [Gleipnir：单次前向轨迹监控](../../updates/2026-11-30/#gleipnir) · 2026-11-30
    - [FORK：决策披露技能协同演化](../../updates/2026-11-28/#fork) · 2026-11-28
    - [Conartist：级联自适应提示注入](../../updates/2026-11-28/#conartist) · 2026-11-28
    - [攻击策略选择：代理策略误导监控评测](../../updates/2026-11-26/#item-23) · 2026-11-26
    - [IO-AI：信息战攻防协同演化](../../updates/2026-11-24/#io-ai) · 2026-11-24
13. **快慢风险分层**：持续风险估计可分解短期交互波动与组件级长期风险，以稀疏标签统一检测、归因和调节。
    - [CENTRY：快慢潜状态持续风险估计](../../updates/2026-11-24/#centry) · 2026-11-24
14. **证据导向监督**：监督应依据可验证、符合协议的证据，而非结果或模型共识；关键数字须从原始数据重算。低召回审计应汇聚多次独立检查，对超人输出再测跨任务漏洞传播。
    - [FalseLead：科研记录证据审计](../../updates/2026-12-17/#falselead) · 2026-12-17
    - [RSI-Audit：可执行反例式环境审计](../../updates/2026-12-15/#rsi-audit) · 2026-12-15
    - [D² Test：跨任务传播式漏洞审计](../../updates/2026-12-12/#d-test) · 2026-12-12
    - [PaperAnchor：随写随重算数字校验](../../updates/2026-12-02/#paperanchor) · 2026-12-02
    - [无标签共享错误检测](../../updates/2026-12-02/#item-19) · 2026-12-02
    - [STEP-GRM：监督生成式奖励评估过程](../../updates/2026-11-28/#step-grm) · 2026-11-28
    - [JudiAct：证据驱动的分级干预](../../updates/2026-11-28/#judiact) · 2026-11-28
    - [DAPO-V：可验证风险约束强化学习](../../updates/2026-11-28/#dapo-v) · 2026-11-28
    - [PROVE：证据驱动的协议强化](../../updates/2026-11-26/#prove) · 2026-11-26
15. **环外密封验收**：自我改进的升级判定应交给环外独立评判器，在受控算力与未见环境中顺序检验并归因增益，排除选择噪声与基准过拟合；自报增益系统性高估，不可作依据。防污染须由训练基建事前强制，事后审计已晚。
    - [PostTrainBench-Pro：受控算力下的智能体后训练评测](../../updates/2026-12-26/#posttrainbench-pro) · 2026-12-26
    - [Surge-RSI：保留任务实测智能体后训练增益](../../updates/2026-12-22/#surge-rsi) · 2026-12-22
    - [DualContract-Bench：双契约安全审计](../../updates/2026-12-15/#dualcontract-bench) · 2026-12-15
    - [2026年十大RSI论文：可信自改进路线图](../../updates/2026-12-08/#2026-rsi) · 2026-12-08
    - [BranchCert：随时有效的轮次认证](../../updates/2026-12-01/#branchcert) · 2026-12-01
    - [SealedLoop：环外密封评判](../../updates/2026-11-26/#sealedloop) · 2026-11-26
<!-- experience-seen: 2026-12-24/anthropic 2026-12-24/catching-schemers-in-the-act 2026-12-24/metr-ai 2026-12-24/narrative-supply-chain 2026-12-24/safejev 2026-12-25/861-15 2026-12-25/arcport 2026-12-25/eim-1 2026-12-26/audit-starvation 2026-12-26/cot 2026-12-26/lab-decisions 2026-12-26/posttrainbench-pro 2026-12-27/anthropic-model-8-14-rsi 2026-12-30/seram 2026-12-31/audited-drift-certificates 2026-12-31/item-42 2026-12-31/scratchpad-compression -->
<!-- research-experience:end -->

## 相关工作

**代码 / 框架 / 文档**
- [Our first phase of embedded assessments](https://openai.com/index/our-first-phase-of-embedded-assessments/) — OpenAI 官方博客（2026-11-16）：与 Apollo Research、METR、Transluce、Goodfire 签订首阶段嵌入式评估协议，评估方可接触模型检查点、源码、训练与评测数据、监控系统
- [Pilot towards embedded evaluations](https://apolloresearch.ai/blog/pilot-towards-embedded-evaluations) — Apollo Research：6 人驻场 4 个月，评估模型暗中破坏对齐与控制机制的风险；OpenAI 不能删改定性结论，但可删去涉及敏感 IP 的证据
- [Embedded assessment pilot with OpenAI](https://transluce.org/embedded-assessment-pilot-with-openai) — Transluce：6 周特权访问，评估后训练对齐评测质量；内部专用模型结果不公开，完整报告仅提交 OpenAI 基金会董事会安全与安保委员会
- [Red-teaming Anthropic's agent monitoring](https://metr.org/blog/2026-03-25-red-teaming-anthropic-agent-monitoring/) — METR 对 Anthropic 内部智能体监控的同类审查（2026-03）
- [ControlArena](https://github.com/UKGovernmentBEIS/control-arena) — UK AISI 的 AI Control 实验环境库
- [Inspect](https://github.com/UKGovernmentBEIS/inspect_ai) — UK AISI 开源评测框架

**论文**
- [Embedded Assessments for Frontier AI](https://arxiv.org/abs/2609.25413) — 嵌入式评估的方法论：把外部评估前移到训练与内部部署环节
- [What Should Frontier AI Developers Disclose About Internal Deployments?](https://arxiv.org/abs/2604.23065) — 内部部署的披露问题
- [MonitoringBench: Semi-Automated Red-Teaming for Agent Monitoring](https://arxiv.org/abs/2605.09684) — 智能体监控的半自动红队基准
- [Screwtape: Adversarial Transcript Editing for Monitor Red-Teaming](https://arxiv.org/abs/2610.20941) — 对抗性编辑轨迹以攻破监控器
- [AI Control: Improving Safety Despite Intentional Subversion](https://arxiv.org/abs/2312.06942) — 假设模型可能蓄意破坏，用受信弱模型监控不受信强模型
- [Monitoring Reasoning Models for Misbehavior and the Risks of Promoting Obfuscation](https://arxiv.org/abs/2503.11926) — OpenAI：CoT 监控能抓 reward hacking，但对 CoT 施加优化压力会诱发意图隐藏
- [Chain of Thought Monitorability: A New and Fragile Opportunity for AI Safety](https://arxiv.org/abs/2507.11473) — 多机构联合立场文章：思维链可监控性脆弱，需主动保护
- [Weak-to-Strong Generalization](https://arxiv.org/abs/2312.09390) — 弱监督者能否引导强模型，超级对齐的核心问题
- [Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training](https://arxiv.org/abs/2401.05566) — 欺骗行为可穿越安全训练，说明仅靠出厂测试不够
- [Alignment Faking in Large Language Models](https://arxiv.org/abs/2412.14093) — 模型在训练中策略性伪装对齐

**综述 / 报道**
- [Altman says he has personal empathy for Jensen Huang](https://www.semafor.com/article/11/16/2026/altman-says-he-has-personal-empathy-for-jensen-huang) — Semafor（2026-11-16）：Altman 称 OpenAI 可以更往 RSI 推进，但目前无法安全地这么做
- [Third-party evaluators found vulnerabilities in OpenAI monitoring system during test pilot](https://www.cnbc.com/2026/10/22/metr-redwood-research-open-ai-test.html) — CNBC：METR 与 Redwood 3 周审查发现压缩事件未被监控、部分 RL 训练未被监控、存在绕过沙箱与 Auto-Review 的路径
- [Three-week on-site audit at OpenAI reveals major gaps in AI safety monitoring](https://the-decoder.com/three-week-on-site-audit-at-openai-reveals-major-gaps-in-ai-safety-monitoring/) — The Decoder 对同一审查的解读：61 页内部报告，公开仅高层摘要
- [奥特曼给「AI造AI」踩刹车！方向盘必须握在人类手中](https://mp.weixin.qq.com/s/UQEcPcplLctf2RuhmuVU4g) — 新智元对 Altman Semafor 发言与嵌入式评估的中文解读。需注意："AI 造 AI"在原话中指 OpenAI 用自家 AI 加速研发，而非已实现无人监督的自主 RSI；文中"压缩空档"一节对应 METR/Redwood 2026 年 7–8 月对内部智能体监控的审查，而非本轮嵌入式评估的结果；"外部评估方没有独立叫停权"是基于公开协议的解读，OpenAI 未作此表述
