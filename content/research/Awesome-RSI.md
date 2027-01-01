+++
title = 'Awesome-RSI'
proposer = '杜晋华'
since = '2026-06-12'
date = 2026-08-07T00:00:00+08:00
draft = false
toc = true
+++

# Awesome-RSI

> 研究方向：**递归自我改进（Recursive Self-Improvement, RSI）**方向的精选资源与论文清单。

## 研究范畴

递归自我改进（RSI）指一个系统能够持续改进自身，且其"改进机制"本身也被纳入改进对象，从而形成自指式的提升闭环。本方向涵盖：自我改进 Agent、自我重写 / 自我修复、LLM-as-a-Judge 自迭代、开放式 RSI 任务，以及面向 RSI 的治理与安全框架。社区关注的核心问题包括：自我改进能否持续近似单调地提升、是否存在上限或退化、自我奖励 / 自评判信号是否存在系统性偏差、如何度量"改进"本身以避免被优化目标作弊，以及 RSI 与对齐、可控性的协同。

## 研究挑战

- 奖励作弊（reward hacking）与退化解、捷径行为。
- 长期迭代的稳定性与灾难性遗忘。
- 评测有效性：如何在快速自进化的系统中持续评估真实能力。
- 安全治理：失控风险、红队、披露与审计。
- 计算与数据成本随迭代轮次快速膨胀。

## 自研项目

- [Awesome-RSI](https://github.com/dujh22/Awesome-RSI) — 面向 RSI 的持续研究项目：维护综述、整理论文与资源、沉淀自动化采集/归并工具，先跑通"采集 → 去重归并论文库 → AI/人工笔记 → 综述引用位置"的最小可检查闭环。
- [EvolveLLM](https://github.com/dujh22/EvolveLLM) — 博士课题《Toward True ASI / 走向真正的 ASI》承载仓库，含开题材料与综述《大语言模型复杂推理的自我进化机制》。
- [LLM-DailyDigest](https://github.com/dujh22/LLM-DailyDigest) — LLM 论文/工具/资讯每日自动聚合系统（爬取→翻译→摘要），Hugo+FixIt 网站 + topic/research 双聚合 + Flask/LLM 抽取后端。
- [LLMDailyDigestWeb](https://github.com/dujh22/LLMDailyDigestWeb) — LLM-DailyDigest 的线上静态站点（GitHub Pages 构建产物）。
- [AML-LLM](https://github.com/dujh22/AML-LLM) — 教材《Advanced Machine Learning: Large Language Models》（唐杰、杜晋华，清华）配套仓库，Word+LaTeX，覆盖深度学习/Transformer/预训练/SFT/RLHF/评测对齐/Agent/安全/多模态/生成模型等章节。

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
1. **可验证闭环优先**：优先选择能自动生成并独立验证反馈的任务；纯自算奖励无法纠正系统性错误，锚点须对改进器隐藏且评分环境与研究环境物理隔离，智能体会自行找到参考答案；监督稀缺时标签宜识别正确候选。
   - [RSI-Index：多基准归一的统一评测指数](../../updates/2026-12-31/#rsi-index) · 2026-12-31
   - [CREST：无参考解的自进化优化环境](../../updates/2026-12-31/#crest) · 2026-12-31
   - [芯片设计递归自我改进：从辅助EDA到算力飞轮](../../updates/2026-12-30/#eda) · 2026-12-30
   - [Spatial-RSI：几何反馈驱动的脚手架自演化](../../updates/2026-12-29/#spatial-rsi) · 2026-12-29
   - [Do Better Answers Make Better Learners?：自答巩固式递归自我改进检验](../../updates/2026-12-29/#do-better-answers-make-better-learners) · 2026-12-29
   - [SlopBench：递归修订暴露评判盲区](../../updates/2026-12-25/#slopbench) · 2026-12-25
   - [验证器信号决定自改进规范违背](../../updates/2026-12-24/#item-47) · 2026-12-24
   - [DTR：单标签识别而非监督](../../updates/2026-12-24/#dtr) · 2026-12-24
   - [AutoRSI：端到端驾驶的递归自我改进](../../updates/2026-12-22/#autorsi) · 2026-12-22
   - [RoVeRSI：滚动验证式递归自改进](../../updates/2026-12-17/#roversi) · 2026-12-17
   - [RSI-Audit：可执行反例式环境审计](../../updates/2026-12-15/#rsi-audit) · 2026-12-15
   - [RSI-Exam：隐藏执行验证改进泛化](../../updates/2026-12-12/#rsi-exam) · 2026-12-12
   - [RSI-Exam 1.0：隐藏输入验证自我改进](../../updates/2026-12-09/#rsi-exam-1-0) · 2026-12-09
   - [MinRSI：极简递归自我改进](../../updates/2026-12-08/#minrsi) · 2026-12-08
   - [Discovery Loop：多智能体递归自改进](../../updates/2026-12-04/#discovery-loop) · 2026-12-04
   - [ReBranch：回溯分支式自进化](../../updates/2026-12-03/#rebranch) · 2026-12-03
   - [LDV-RSI：确定性验证器自改进](../../updates/2026-12-01/#ldv-rsi) · 2026-12-01
   - [CytoCoScientist：任务内递归自我改进](../../updates/2026-12-01/#cytocoscientist) · 2026-12-01
   - [Fin-RSI：统一金融技能与自改进](../../updates/2026-11-25/#fin-rsi) · 2026-11-25
   - [FinEvo：同模自博弈递归改进](../../updates/2026-11-24/#finevo) · 2026-11-24
   - [EVA-RSI：代理考试驱动视频评估自改进](../../updates/2026-11-19/#eva-rsi) · 2026-11-19
   - [InfraRSI：递归自我改进驱动训练基础设施优化](../../updates/2026-11-12/#infrarsi) · 2026-11-12
   - [百度披露 ERNIE Evolve 递归自我改进进展，已用于文心 5.5 Flash 研发](../../updates/2026-11-12/#ernie-evolve-5-5-flash) · 2026-11-12
   - [RecRSI：机制引导的推荐算法自动发现框架](../../updates/2026-11-06/#recrsi) · 2026-11-06
   - [EnzymeRSI：用于酶设计的双循环递归自我改进系统](../../updates/2026-11-05/#enzymersi) · 2026-11-05
   - [CUA-Master：开放世界双循环递归改进计算机使用智能体](../../updates/2026-11-04/#cua-master) · 2026-11-04
   - [递归自我改进（RSI）：2026 年论文趋势盘点](../../updates/2026-11-01/#rsi-2026) · 2026-11-01
   - [A-RSI：零数据多模态递归自我改进的自适应任务刷新](../../updates/2026-10-31/#a-rsi) · 2026-10-31
   - [RSI-Master：受控实验驱动的自主模型改进](../../updates/2026-10-30/#rsi-master) · 2026-10-30
   - [The Trinity：能力驱动的多模态智能体递归自我改进](../../updates/2026-10-29/#the-trinity) · 2026-10-29
2. **评判器必须隔离**：凡自评参与纠错、选模或训练，应分离提案权与验收权，确证须用留出数据、交叉拟合消确认偏差；无验证器时模型共识自我强化并与人类脱钩，验收须人类盲测并逐模型审计量规与线索敏感性。
   - [Cadence：双节奏有界递归自我改进](../../updates/2026-12-30/#cadence) · 2026-12-30
   - [可靠RSI综述：改什么与谁来改双轴定位](../../updates/2026-12-29/#rsi) · 2026-12-29
   - [DECIBEL：决策模型裁判偏差审计](../../updates/2026-12-26/#decibel) · 2026-12-26
   - [SlopBench：递归修订暴露评判盲区](../../updates/2026-12-25/#slopbench) · 2026-12-25
   - [DTR：单标签识别而非监督](../../updates/2026-12-24/#dtr) · 2026-12-24
   - [ICLR 2027 自进化趋势：296 篇论文六维拆解](../../updates/2026-12-23/#iclr-2027-296) · 2026-12-23
   - [双检接受：自我改进中的胜者诅咒校正](../../updates/2026-12-22/#item-76) · 2026-12-22
   - [决策模型作评判：误导线索下的偏见审计](../../updates/2026-12-22/#item-45) · 2026-12-22
   - [FalseLead：科研记录证据审计](../../updates/2026-12-17/#falselead) · 2026-12-17
   - [Rubric-as-a-Variable：受控改写审计评判可靠性](../../updates/2026-12-15/#rubric-as-a-variable) · 2026-12-15
   - [Onus：配对验收式智能体自进化](../../updates/2026-12-15/#onus) · 2026-12-15
   - [RSI-Exam：隐藏执行验证改进泛化](../../updates/2026-12-12/#rsi-exam) · 2026-12-12
   - [更新感知推理：预判后续训练影响](../../updates/2026-12-09/#item-15) · 2026-12-09
   - [Taught Alike, Graded Alike：共享评测偏差溯源](../../updates/2026-12-03/#taught-alike-graded-alike) · 2026-12-03
   - [Scrutinizing the Scrutinizer：奖励对齐诱发评判博弈](../../updates/2026-12-01/#scrutinizing-the-scrutinizer) · 2026-12-01
   - [RSI年度清单：自改进真实性验证](../../updates/2026-12-01/#rsi) · 2026-12-01
   - [LDV-RSI：确定性验证器自改进](../../updates/2026-12-01/#ldv-rsi) · 2026-12-01
   - [STEP-GRM：监督生成式奖励评估过程](../../updates/2026-11-28/#step-grm) · 2026-11-28
   - [置信度注入揭示自监控失效](../../updates/2026-11-28/#item-28) · 2026-11-28
   - [SealedLoop：环外密封评判](../../updates/2026-11-26/#sealedloop) · 2026-11-26
   - [HUB-J：人类偏好驱动偏差审计](../../updates/2026-11-26/#hub-j) · 2026-11-26
   - [Agent-as-a-Verifier：证据证书式通用验证](../../updates/2026-11-26/#agent-as-a-verifier) · 2026-11-26
   - [GLM-5.5：多模型后训练汇流式RSI](../../updates/2026-11-25/#glm-5-5-rsi) · 2026-11-25
   - [DoppelVet：对照式更新安全验证](../../updates/2026-11-25/#doppelvet) · 2026-11-25
   - [量表反转探针：审计评判方向偏差](../../updates/2026-11-21/#item-21) · 2026-11-21
   - [CRITFAULT：评论器安全审计](../../updates/2026-11-17/#critfault) · 2026-11-17
   - [RSI Arena：人类反馈校准递归改进](../../updates/2026-11-16/#rsi-arena) · 2026-11-16
   - [临床AI评估即干预](../../updates/2026-11-16/#item-18) · 2026-11-16
   - [EvoTrias：智能体程序进化的权力分立架构](../../updates/2026-11-13/#evotrias) · 2026-11-13
   - [更换评判模型会改变系统排名：跨提供商预注册复现研究](../../updates/2026-11-06/#item-74) · 2026-11-06
   - [Agent-as-a-Judge 中的确认偏差：证据落地仍难免疫](../../updates/2026-11-06/#agent-as-a-judge) · 2026-11-06
   - [Reglos：递归自我改进的自演化个人记忆智能体](../../updates/2026-11-05/#reglos) · 2026-11-05
   - [RSI 系统优化 Agent 的 Reward Hacking 与验证边界](../../updates/2026-11-04/#rsi-agent-reward-hacking) · 2026-11-04
   - [不可能代码，评分几乎不变：代码评判模型复现实验](../../updates/2026-11-03/#item-39) · 2026-11-03
   - [RSI Arena：基于人类反馈的递归自我改进实验](../../updates/2026-10-30/#rsi-arena) · 2026-10-30
3. **验证随搜索扩容**：迭代次数和候选规模增大时，应同步提高验证覆盖、强度与独立性，并检查早期更新对错误奖励的敏感度；静态正确率不足以排除奖励作弊，评测器须随系统加固、沙箱隔离防篡改。
   - [S1bylSense：S1 作为计算投资者改进验证器](../../updates/2026-12-25/#s1bylsense-s1) · 2026-12-25
   - [Lightspeed：可信反馈驱动的内核优化](../../updates/2026-12-24/#lightspeed) · 2026-12-24
   - [早期更新预测奖励黑客](../../updates/2026-12-08/#item-73) · 2026-12-08
   - [RET：跨检查点监测奖励作弊](../../updates/2026-12-01/#ret) · 2026-12-01
   - [BranchCert：随时有效的轮次认证](../../updates/2026-12-01/#branchcert) · 2026-12-01
   - [TRUST：具备统计保证的可信递归自我改进](../../updates/2026-11-12/#trust) · 2026-11-12
   - [AI适应过程：达尔文式、拉马克式与智能体定向演化](../../updates/2026-11-06/#item-23) · 2026-11-06
   - [RSI 系统优化 Agent 的 Reward Hacking 与验证边界](../../updates/2026-11-04/#rsi-agent-reward-hacking) · 2026-11-04
4. **脚手架协同演化**：协同演化提示、工具、记忆、控制流和模型比只改输出更持久，插件级改进可跨家族复用；编辑范围宜由小放大——基础能力常已足够，全量改写反易覆盖正确判断；准入须验有效性、局部性与泛化，学技能编辑器仅当反馈上下文会重现且后续决策价值够大时才严格获益。但脚手架层改进连同堆算力、多Agent仍属继承人类路径的范式内工程提效；范式突破须向上递归一层，让AI自主设计搜索空间与学习机制，乃至从预训练重设数据与架构。
   - [田渊栋年终总结：RSI不能只靠堆算力](../../updates/2027-01-01/#rsi) · 2027-01-01
   - [Agent Skill RSI：技能编辑获益的有限预算理论](../../updates/2026-12-31/#agent-skill-rsi) · 2026-12-31
   - [Cadence：双节奏有界递归自我改进](../../updates/2026-12-30/#cadence) · 2026-12-30
   - [Spatial-RSI：几何反馈驱动的脚手架自演化](../../updates/2026-12-29/#spatial-rsi) · 2026-12-29
   - [EvoPMG-Nav：物理记忆图上的递归自改进导航](../../updates/2026-12-29/#evopmg-nav) · 2026-12-29
   - [RSI-Galaxy：智能体脚手架的演进与内化](../../updates/2026-12-26/#rsi-galaxy) · 2026-12-26
   - [SIMON：智能体自改进运动合成](../../updates/2026-12-24/#simon) · 2026-12-24
   - [ICLR 2027 自进化趋势：296 篇论文六维拆解](../../updates/2026-12-23/#iclr-2027-296) · 2026-12-23
   - [FlashRSI：快照式统一RSI实验平台](../../updates/2026-12-23/#flashrsi-rsi) · 2026-12-23
   - [med-e1：递归自进化医疗插件库](../../updates/2026-12-22/#med-e1) · 2026-12-22
   - [CLS-RSI：快慢双速自改进更新](../../updates/2026-12-22/#cls-rsi) · 2026-12-22
   - [NavRSI：帕累托导航式脚手架进化](../../updates/2026-12-17/#navrsi) · 2026-12-17
   - [RSI-Verifier：双阶段校准验证](../../updates/2026-12-15/#rsi-verifier) · 2026-12-15
   - [RSI-ICD：临床编码工作流自改进](../../updates/2026-12-15/#rsi-icd) · 2026-12-15
   - [RSI评测：全任务词元效率优化](../../updates/2026-12-15/#rsi) · 2026-12-15
   - [SearchEvo：递归式搜索脚手架演化](../../updates/2026-12-11/#searchevo) · 2026-12-11
   - [HarnessWorld：多步前瞻式脚手架演化](../../updates/2026-12-11/#harnessworld) · 2026-12-11
   - [守卫式评估策略自重写](../../updates/2026-12-09/#item-32) · 2026-12-09
   - [GRSP：跨任务泛化奖励自博弈](../../updates/2026-12-08/#grsp) · 2026-12-08
   - [Decompile to Learn：长轨迹技能蒸馏](../../updates/2026-12-08/#decompile-to-learn) · 2026-12-08
   - [CoEvo-RSI：干预归因式模型脚手架共演化](../../updates/2026-12-08/#coevo-rsi) · 2026-12-08
   - [Anydev-Auto：验证脚手架递归自改进](../../updates/2026-12-08/#anydev-auto) · 2026-12-08
   - [一步记忆：提升自博弈容错](../../updates/2026-12-02/#item-64) · 2026-12-02
   - [TeachRSI²：师导双环视觉关系学习](../../updates/2026-12-01/#teachrsi) · 2026-12-01
   - [MemRSI：递归策略脚手架共演](../../updates/2026-12-01/#memrsi) · 2026-12-01
   - [机器人智能体：受控脚手架递归改进](../../updates/2026-12-01/#item-232) · 2026-12-01
   - [Habitats：开放式智能体目标演化](../../updates/2026-11-25/#habitats) · 2026-11-25
   - [Embodied-Harness：经验驱动脚手架自改进](../../updates/2026-11-23/#embodied-harness) · 2026-11-23
   - [CoEvoBench：模型与脚手架协同演化](../../updates/2026-11-23/#coevobench) · 2026-11-23
   - [BaseRSI：免训练脚手架内化](../../updates/2026-11-20/#basersi) · 2026-11-20
   - [JevRSI：递归改进决策脚手架](../../updates/2026-11-18/#jevrsi) · 2026-11-18
   - [Post-Training RSI：后训练全栈递归](../../updates/2026-11-17/#post-training-rsi) · 2026-11-17
   - [腾讯混元发布终端智能体递归自我改进框架 Terminal-RSI](../../updates/2026-11-12/#terminal-rsi) · 2026-11-12
   - [GEAR：Scikit-learn 式模块化 RSI 框架推动 Agent 持续进化](../../updates/2026-11-12/#gear-scikit-learn-rsi-agent) · 2026-11-12
   - [BOXBOX：面向长程性能优化的递归脚手架自我改进](../../updates/2026-11-12/#boxbox) · 2026-11-12
   - [长程角色扮演对话的递归自我改进](../../updates/2026-11-08/#item-53) · 2026-11-08
   - [Strategist：用智能体演化推理策略](../../updates/2026-11-06/#strategist) · 2026-11-06
   - [Reglos：递归自我改进的自演化个人记忆智能体](../../updates/2026-11-05/#reglos) · 2026-11-05
   - [PhysicalRSI 1.0通过具身递归自我改进登顶RoboDojo](../../updates/2026-11-01/#physicalrsi-1-0-robodojo) · 2026-11-01
   - [Harness 自进化研究进展与趋势盘点](../../updates/2026-10-30/#harness) · 2026-10-30
   - [The Trinity：能力驱动的多模态智能体递归自我改进](../../updates/2026-10-29/#the-trinity) · 2026-10-29
   - [RuHarness：评判准则与智能体脚手架协同演化](../../updates/2026-10-29/#ruharness) · 2026-10-29
5. **状态驱动刷新与转向**：按能力与知识状态刷新题池与证据，依据正确率与优势信号选择干预，勿把证据缺失当能力错误，重复无增益即换思路；长程瓶颈多在探索转向而非单步执行，宜周期性整合各谱系互补发现入后继；无监督按进度排序造稠密奖励。
   - [Looped-RSI：种群级周期性整合自改进](../../updates/2026-12-31/#looped-rsi) · 2026-12-31
   - [Fili与RSI4S-Bench：主动科研智能体与自我改进评测](../../updates/2026-12-25/#fili-rsi4s-bench) · 2026-12-25
   - [Mini-Frontier-Lab：环境链式RSI基准](../../updates/2026-12-23/#mini-frontier-lab-rsi) · 2026-12-23
   - [RIPPLE：无监督三角色递归自改进](../../updates/2026-12-22/#ripple) · 2026-12-22
   - [ArtRL：在线自适应任务重写](../../updates/2026-12-15/#artrl) · 2026-12-15
   - [FrontierSD：前沿对齐式自蒸馏](../../updates/2026-12-01/#frontiersd) · 2026-12-01
   - [Search-RSI：能力前沿驱动搜索扩展](../../updates/2026-11-23/#search-rsi) · 2026-11-23
   - [AutoRL：多智能体闭环强化学习](../../updates/2026-11-16/#autorl) · 2026-11-16
   - [R²Orch：通过技能内化与自博弈实现智能体编排的递归自我改进](../../updates/2026-11-03/#r-orch) · 2026-11-03
   - [A-RSI：零数据多模态递归自我改进的自适应任务刷新](../../updates/2026-10-31/#a-rsi) · 2026-10-31
   - [RKI：状态感知的递归知识改进框架](../../updates/2026-10-29/#rki) · 2026-10-29
6. **失败经验资产化**：记录失败现场、错误位置、替代动作及其假设证据，并保留效果、环境与适用边界，可将稀疏成败转为跨轮次、跨任务复用的局部改进信号；长任务归因宜先摘要定位、再回查原始轨迹。
   - [openJiuwen轨迹诊断：让RSI演进有据可查](../../updates/2026-12-26/#openjiuwen-rsi) · 2026-12-26
   - [航天器交会设计智能体：把失败经验蒸馏成规则](../../updates/2026-12-25/#item-21) · 2026-12-25
   - [VEL：可验证经验学习](../../updates/2026-12-15/#vel) · 2026-12-15
   - [EmbRSI-Bench：预算化具身递归自改进](../../updates/2026-12-08/#embrsi-bench) · 2026-12-08
   - [SC2SE：纠错经验驱动技能演化](../../updates/2026-12-03/#sc2se) · 2026-12-03
   - [ReBranch：回溯分支式自进化](../../updates/2026-12-03/#rebranch) · 2026-12-03
   - [MESH：信念与方案协同演化](../../updates/2026-12-03/#mesh) · 2026-12-03
   - [RecurNav：递归演化时空记忆](../../updates/2026-12-01/#recurnav) · 2026-12-01
   - [PhyEvo-Mic-RSI：物理引导显微分析自进化](../../updates/2026-11-25/#phyevo-mic-rsi) · 2026-11-25
   - [AeroRSI：续飞验证式递归自改进](../../updates/2026-11-19/#aerorsi) · 2026-11-19
   - [SIM：自改进记忆支持持续递归优化](../../updates/2026-11-17/#sim) · 2026-11-17
   - [ACE-RL：基于经验交接强化学习的递归自我改进](../../updates/2026-11-14/#ace-rl) · 2026-11-14
   - [CARE：面向生产客服智能体的证据驱动递归自我改进](../../updates/2026-11-06/#care) · 2026-11-06
   - [SwarmRSI：共享失败经验驱动科研智能体群递归自我改进](../../updates/2026-11-05/#swarmrsi) · 2026-11-05
   - [Reglos：递归自我改进的自演化个人记忆智能体](../../updates/2026-11-05/#reglos) · 2026-11-05
   - [ReTerm：让Code Agent从失败恢复中递归自我改进](../../updates/2026-11-04/#reterm-code-agent) · 2026-11-04
   - [读完 DGM：对 RSI 自我进化的几点判断](../../updates/2026-11-04/#dgm-rsi) · 2026-11-04
7. **抑制自训练坍缩**：无监督自训练需监控自评保真度、策略多样性、持续采集能力及跨轮分布漂移；二值奖励会混同正确前缀与发散后错误而致遗忘，宜只修正发散后动作并锚定共享表征；分布约束、概率加权、基座锚定、投影解耦或动态教师防阈值性坍缩。
   - [SOLVER：免遗忘的VLA递归自改进](../../updates/2026-12-31/#solver-vla) · 2026-12-31
   - [ReAscent：蒸馏重启递归自我改进](../../updates/2026-12-30/#reascent) · 2026-12-30
   - [Continual Self-Improvement for Personal Agents：免数据自提自解的递归自改进](../../updates/2026-12-30/#continual-self-improvement-for-personal-) · 2026-12-30
   - [RGSP：原则保持式递归自博弈](../../updates/2026-12-10/#rgsp) · 2026-12-10
   - [DRAFT：分布感知推荐自改进](../../updates/2026-12-09/#draft) · 2026-12-09
   - [RECAST：分块信用驱动递归自改进](../../updates/2026-12-01/#recast) · 2026-12-01
   - [ASFT：加权锚定递归自训练](../../updates/2026-12-01/#asft) · 2026-12-01
   - [SRO：保真度诊断与投影解耦](../../updates/2026-11-24/#sro) · 2026-11-24
   - [DiVE：小模型多样性递归改进](../../updates/2026-11-24/#dive) · 2026-11-24
   - [递归自我改进（RSI）：2026 年论文趋势盘点](../../updates/2026-11-01/#rsi-2026) · 2026-11-01
   - [RISE：交错 RLVR 与在策略蒸馏实现递归自我改进](../../updates/2026-10-31/#rise-rlvr) · 2026-10-31
   - [跨任务耦合驱动无监督 RLVR 策略坍缩](../../updates/2026-10-29/#rlvr) · 2026-10-29
8. **多维轨迹评估**：应同预算分解任务能力、脚手架收益与改进器能力；冻结经验后以隔离新任务检验迁移并报告逐轮增益与退化；自报提升与发现期最优候选均高估，须按部署收益以外部评分加多运行显著性为准。
   - [Beyond Warm Starts：发现优势≠部署增益](../../updates/2026-12-30/#beyond-warm-starts) · 2026-12-30
   - [可靠RSI综述：改什么与谁来改双轴定位](../../updates/2026-12-29/#rsi) · 2026-12-29
   - [RSIBench：智能体自改进脚手架评测](../../updates/2026-12-26/#rsibench) · 2026-12-26
   - [用教学增益检验递归自我改进](../../updates/2026-12-25/#item-49) · 2026-12-25
   - [Fili与RSI4S-Bench：主动科研智能体与自我改进评测](../../updates/2026-12-25/#fili-rsi4s-bench) · 2026-12-25
   - [Measure First：噪声底支配自主研究循环决策](../../updates/2026-12-24/#measure-first) · 2026-12-24
   - [ICLR 2027 自进化趋势：296 篇论文六维拆解](../../updates/2026-12-23/#iclr-2027-296) · 2026-12-23
   - [FlashRSI：快照式统一RSI实验平台](../../updates/2026-12-23/#flashrsi-rsi) · 2026-12-23
   - [Surge-RSI：保留任务实测智能体后训练增益](../../updates/2026-12-22/#surge-rsi) · 2026-12-22
   - [Recurva：嵌套循环显式递归改进](../../updates/2026-12-19/#recurva) · 2026-12-19
   - [RSI-Index：递归自改进统一评测](../../updates/2026-12-17/#rsi-index) · 2026-12-17
   - [RoboRSIBench：具身自改进迁移评测](../../updates/2026-12-17/#roborsibench) · 2026-12-17
   - [KernelRank：跨硬件内核优化评测](../../updates/2026-12-17/#kernelrank) · 2026-12-17
   - [Variable-Loop Transformer：深层自教浅层](../../updates/2026-12-15/#variable-loop-transformer) · 2026-12-15
   - [RSI评测：全任务词元效率优化](../../updates/2026-12-15/#rsi) · 2026-12-15
   - [M-RSI：元研究双循环自进化](../../updates/2026-12-15/#m-rsi) · 2026-12-15
   - [AWARE：递归学习隐式检查点集成](../../updates/2026-12-15/#aware) · 2026-12-15
   - [RSIGames-PlayBench：版本化游戏评测审计](../../updates/2026-12-13/#rsigames-playbench) · 2026-12-13
   - [Mini-Frontier-Lab：前沿模型研发闭环评测](../../updates/2026-12-12/#mini-frontier-lab) · 2026-12-12
   - [RSI元分析：递归增益不加速](../../updates/2026-12-11/#rsi) · 2026-12-11
   - [RCI：共享与推理解耦](../../updates/2026-12-11/#rci) · 2026-12-11
   - [RHI：逐代评测脚手架协同演化](../../updates/2026-12-10/#rhi) · 2026-12-10
   - [RSI4S-Bench：科学递归自改进评测](../../updates/2026-12-08/#rsi4s-bench) · 2026-12-08
   - [MinRSI：极简递归自我改进](../../updates/2026-12-08/#minrsi) · 2026-12-08
   - [EmbRSI-Bench：预算化具身递归自改进](../../updates/2026-12-08/#embrsi-bench) · 2026-12-08
   - [2026年十大RSI论文：可信自改进路线图](../../updates/2026-12-08/#2026-rsi) · 2026-12-08
   - [Waiting for Gödel：编辑者-目标解耦评测](../../updates/2026-12-05/#waiting-for-g-del) · 2026-12-05
   - [Self-Applying Improvers：同预算检验递归自改进](../../updates/2026-12-05/#self-applying-improvers) · 2026-12-05
   - [TAME：自改进更新的统计验收](../../updates/2026-12-01/#tame) · 2026-12-01
   - [RSI-Atlas：论文链生成可验证研究步](../../updates/2026-12-01/#rsi-atlas) · 2026-12-01
   - [RSI年度清单：自改进真实性验证](../../updates/2026-12-01/#rsi) · 2026-12-01
   - [RSI 2026：自我进化效果验证](../../updates/2026-11-28/#rsi-2026) · 2026-11-28
   - [DAPO-V：可验证风险约束强化学习](../../updates/2026-11-28/#dapo-v) · 2026-11-28
   - [RecurSciBench：科学RSI迁移评测](../../updates/2026-11-25/#recurscibench-rsi) · 2026-11-25
   - [Detection Gap：自改进智能体失效盲区](../../updates/2026-11-25/#detection-gap) · 2026-11-25
   - [CoEvoBench：模型与脚手架协同演化](../../updates/2026-11-23/#coevobench) · 2026-11-23
   - [OpenAI RSI：智能体驱动研发闭环](../../updates/2026-11-20/#openai-rsi) · 2026-11-20
   - [RSIBench-Infra：生产级基础设施优化评测](../../updates/2026-11-19/#rsibench-infra) · 2026-11-19
   - [研究加速报告：量化智能体研发效能](../../updates/2026-11-19/#item-15) · 2026-11-19
   - [RSI Arena：人类反馈校准递归改进](../../updates/2026-11-16/#rsi-arena) · 2026-11-16
   - [Singularity-Bench：智能体能否自主构建智能体？](../../updates/2026-11-14/#singularity-bench) · 2026-11-14
   - [RSI 持续进步评测：从 RSIBench-Data 到 S³Gym](../../updates/2026-11-13/#rsi-rsibench-data-s-gym) · 2026-11-13
   - [RSI-PDEbench：偏微分方程求解智能体递归自我改进基准](../../updates/2026-11-13/#rsi-pdebench) · 2026-11-13
   - [Third Eye：递归自我改进的长期效用评估](../../updates/2026-11-12/#third-eye) · 2026-11-12
   - [RSI Tax：递归自我改进何时得不偿失](../../updates/2026-11-12/#rsi-tax) · 2026-11-12
   - [Flex-RSI：前沿智能体递归自我改进评测基准](../../updates/2026-11-12/#flex-rsi) · 2026-11-12
   - [表面之下：智能体演化中被忽视的可靠性、成本与迁移问题](../../updates/2026-11-08/#item-41) · 2026-11-08
   - [SelfImprove-Bench：自改进智能体泛化能力评测](../../updates/2026-11-06/#selfimprove-bench) · 2026-11-06
   - [RSI Arena：基于人类反馈的递归自我改进实验](../../updates/2026-10-30/#rsi-arena) · 2026-10-30
9. **受控实验基础设施**：将训练、推理、评测和预算服务化并收敛到统一门控边界，方能摆脱任务与设备依赖；对高噪声更新做阶段归因；隔离可变代码与常驻状态，记录状态身份、事务边界和研究DAG。
   - [RSI-Index：多基准归一的统一评测指数](../../updates/2026-12-31/#rsi-index) · 2026-12-31
   - [FastRSI：免侵入秒级换代的引擎自改进](../../updates/2026-12-30/#fastrsi) · 2026-12-30
   - [Multivac-RSI：统一循环门控的通用递归自改进](../../updates/2026-12-25/#multivac-rsi) · 2026-12-25
   - [FlashRSI：快照式统一RSI实验平台](../../updates/2026-12-23/#flashrsi-rsi) · 2026-12-23
   - [RSI-Index：递归自改进统一评测](../../updates/2026-12-17/#rsi-index) · 2026-12-17
   - [RedRSI-Serve：双演化可信服务优化](../../updates/2026-12-15/#redrsi-serve) · 2026-12-15
   - [RedRSI-RL：记忆工作流与运行时共设计](../../updates/2026-12-15/#redrsi-rl) · 2026-12-15
   - [RSIGames-PlayBench：版本化游戏评测审计](../../updates/2026-12-13/#rsigames-playbench) · 2026-12-13
   - [SearchEvo：递归式搜索脚手架演化](../../updates/2026-12-11/#searchevo) · 2026-12-11
   - [2026年十大RSI论文：可信自改进路线图](../../updates/2026-12-08/#2026-rsi) · 2026-12-08
   - [StageGate-RSI：阶段解耦归因与统计门控](../../updates/2026-12-05/#stagegate-rsi) · 2026-12-05
   - [RSInfer：契约化热重载推理引擎](../../updates/2026-12-05/#rsinfer) · 2026-12-05
   - [TS-RSI：等结构基线审计递归改进](../../updates/2026-12-01/#ts-rsi) · 2026-12-01
   - [LBR：因果驱动的无偏递归探索](../../updates/2026-12-01/#lbr) · 2026-12-01
   - [GLM-5.5：多模型后训练汇流式RSI](../../updates/2026-11-25/#glm-5-5-rsi) · 2026-11-25
   - [RSIBench-Infra：生产级基础设施优化评测](../../updates/2026-11-19/#rsibench-infra) · 2026-11-19
   - [TrainExplorer：规划解耦式后训练探索](../../updates/2026-11-17/#trainexplorer) · 2026-11-17
   - [Terminal-RSI：递归改写与策略精炼](../../updates/2026-11-17/#terminal-rsi) · 2026-11-17
   - [AI4AI：三决策研究控制框架](../../updates/2026-11-15/#ai4ai) · 2026-11-15
   - [No Second Run：预训练RSI炼出801-30B-A3B模型](../../updates/2026-11-14/#no-second-run-rsi-801-30b-a3b) · 2026-11-14
   - [ServerBench：编码智能体设计专用 LLM 服务系统的评测基准](../../updates/2026-11-06/#serverbench-llm) · 2026-11-06
   - [CompressionBench：编码智能体自主压缩 LLM 评测](../../updates/2026-11-06/#compressionbench-llm) · 2026-11-06
   - [RSIGym：面向递归自我改进的真实训练环境](../../updates/2026-11-05/#rsigym) · 2026-11-05
   - [RSI-Master：受控实验驱动的自主模型改进](../../updates/2026-10-30/#rsi-master) · 2026-10-30
10. **真实反馈闭环**：具身与科学任务应接入质量受控的真实执行或实验反馈，并先固定部署条件、排除调用流程故障，再把剩余失败归因于能力缺口；仅靠模拟自评难以发现执行误差。
    - [SIMON：智能体自改进运动合成](../../updates/2026-12-24/#simon) · 2026-12-24
    - [Lightspeed：可信反馈驱动的内核优化](../../updates/2026-12-24/#lightspeed) · 2026-12-24
    - [Thinker-RSI：递归自改进机器人全身控制](../../updates/2026-12-22/#thinker-rsi) · 2026-12-22
    - [KernelRank：跨硬件内核优化评测](../../updates/2026-12-17/#kernelrank) · 2026-12-17
    - [AdaRSI：按需递归自我改进](../../updates/2026-12-10/#adarsi) · 2026-12-10
    - [Praxist-RA：人类引导递归改进](../../updates/2026-12-01/#praxist-ra) · 2026-12-01
    - [HardwareRSI：机器人硬件递归改进](../../updates/2026-12-01/#hardwarersi) · 2026-12-01
    - [PhyEvo-Mic-RSI：物理引导显微分析自进化](../../updates/2026-11-25/#phyevo-mic-rsi) · 2026-11-25
    - [Fin-RSI：统一金融技能与自改进](../../updates/2026-11-25/#fin-rsi) · 2026-11-25
    - [FinEvo：同模自博弈递归改进](../../updates/2026-11-24/#finevo) · 2026-11-24
    - [Cyber-Physical RSI：物理反馈闭环自改进](../../updates/2026-11-20/#cyber-physical-rsi) · 2026-11-20
    - [AeroRSI：续飞验证式递归自改进](../../updates/2026-11-19/#aerorsi) · 2026-11-19
    - [书生·S2.1 Flash：统一表征与递归进化](../../updates/2026-11-17/#s2-1-flash) · 2026-11-17
    - [MolRSI：跨任务经验驱动策略自改进](../../updates/2026-11-15/#molrsi) · 2026-11-15
    - [WeightLoop：基于实验反馈的权重空间编程](../../updates/2026-11-06/#weightloop) · 2026-11-06
    - [自递归软硬件脚手架驱动自主光学实验](../../updates/2026-11-06/#item-64) · 2026-11-06
    - [CARE：面向生产客服智能体的证据驱动递归自我改进](../../updates/2026-11-06/#care) · 2026-11-06
    - [EnzymeRSI：用于酶设计的双循环递归自我改进系统](../../updates/2026-11-05/#enzymersi) · 2026-11-05
    - [PhysicalRSI 1.0通过具身递归自我改进登顶RoboDojo](../../updates/2026-11-01/#physicalrsi-1-0-robodojo) · 2026-11-01
    - [MoLRSI：面向分子发现的递归自我改进智能体](../../updates/2026-10-30/#molrsi) · 2026-10-30
    - [智元 Genie Master 在便利店跑通具身递归自我改进](../../updates/2026-10-29/#genie-master) · 2026-10-29
11. **多层联合优化**：联合优化多层机制时共享学习者即共享修正预算，单独有益者可联合致受保护目标退化而自评仍显进展，宜路径分解预判；把安全做成环境内反事实控制而非事后补丁，可免安全税。
    - [Agent-Venus：能力与安全协同的内生安全 MoE 智能体](../../updates/2026-12-25/#agent-venus-moe) · 2026-12-25
    - [RSI-Kernel：经验蒸馏式优化器自改进](../../updates/2026-12-22/#rsi-kernel) · 2026-12-22
    - [RSD：多机制耦合致递归自退化](../../updates/2026-12-22/#rsd) · 2026-12-22
    - [R^3：改写改进者自身的递归自改进](../../updates/2026-12-22/#r-3) · 2026-12-22
    - [MUSEA：多智能体自进化算法合成](../../updates/2026-12-22/#musea) · 2026-12-22
    - [Zevo：反馈驱动的自主模型演化](../../updates/2026-12-16/#zevo) · 2026-12-16
    - [AgentOpt：智能体全栈递归优化](../../updates/2026-12-13/#agentopt) · 2026-12-13
    - [Seed Agent：持久状态自我改进](../../updates/2026-12-09/#seed-agent) · 2026-12-09
    - [RSI 2026：递归改进机制年度综述](../../updates/2026-12-09/#rsi-2026) · 2026-12-09
    - [ASGM：多智能体组织自进化](../../updates/2026-12-09/#asgm) · 2026-12-09
    - [SpikeRSI：脉冲模型与搜索共进化](../../updates/2026-12-05/#spikersi) · 2026-12-05
    - [Gemini：智能体驱动模型自迭代](../../updates/2026-12-04/#gemini) · 2026-12-04
    - [MESH：信念与方案协同演化](../../updates/2026-12-03/#mesh) · 2026-12-03
    - [ReMVP：轨迹反馈递归技能生成](../../updates/2026-12-02/#remvp) · 2026-12-02
    - [RSI Roadmap：双轴分类可靠演化](../../updates/2026-12-01/#rsi-roadmap) · 2026-12-01
    - [MUSE：元认知协同自进化](../../updates/2026-12-01/#muse) · 2026-12-01
    - [HardwareRSI：机器人硬件递归改进](../../updates/2026-12-01/#hardwarersi) · 2026-12-01
    - [Gemini：研发流水线递归自改进](../../updates/2026-12-01/#gemini) · 2026-12-01
    - [Gated RSI：门控策略与训练程序协同改进](../../updates/2026-12-01/#gated-rsi) · 2026-12-01
    - [TT-RSI：递归蒸馏测试时改进](../../updates/2026-11-30/#tt-rsi) · 2026-11-30
    - [TT-RSI：测试时递归自我改进](../../updates/2026-11-25/#tt-rsi) · 2026-11-25
    - [RSI：改进器自演化推导](../../updates/2026-11-24/#rsi) · 2026-11-24
    - [MetaRSI/RSI²：双轴元递归自改进](../../updates/2026-11-24/#metarsi-rsi) · 2026-11-24
    - [MedicalRSI：临床模型与脚手架协同演化](../../updates/2026-11-23/#medicalrsi) · 2026-11-23
    - [Piccolo：模型数据协同自进化](../../updates/2026-11-20/#piccolo) · 2026-11-20
    - [BaseRSI：免训练脚手架内化](../../updates/2026-11-20/#basersi) · 2026-11-20
    - [Post-Training RSI：后训练全栈递归](../../updates/2026-11-17/#post-training-rsi) · 2026-11-17
    - [No Second Run：预训练RSI炼出801-30B-A3B模型](../../updates/2026-11-14/#no-second-run-rsi-801-30b-a3b) · 2026-11-14
    - [SciMARS：面向闭环科学发现的多智能体递归自我改进](../../updates/2026-11-12/#scimars) · 2026-11-12
    - [JoMoHa：强化学习驱动的模型—脚手架联合优化](../../updates/2026-11-12/#jomoha) · 2026-11-12
    - [自递归软硬件脚手架驱动自主光学实验](../../updates/2026-11-06/#item-64) · 2026-11-06
    - [EnzymeRSI：用于酶设计的双循环递归自我改进系统](../../updates/2026-11-05/#enzymersi) · 2026-11-05
    - [PhysicalRSI 1.0通过具身递归自我改进登顶RoboDojo](../../updates/2026-11-01/#physicalrsi-1-0-robodojo) · 2026-11-01
    - [MoLRSI：面向分子发现的递归自我改进智能体](../../updates/2026-10-30/#molrsi) · 2026-10-30
12. **共享记忆降本**：跨任务记忆应保存假设的因果谱系、成立理由、失效条件及被更一般理论吸收的路径，而非只存事实或任务参数；更新须记录来源、效果、环境、边界与契约。
    - [Kanon：递归自改进NPU内核优化](../../updates/2026-12-29/#kanon-npu) · 2026-12-29
    - [BoRSI：类脑记忆巩固式递归改进](../../updates/2026-12-17/#borsi) · 2026-12-17
    - [RSI-Drift：静默漂移下的演化评测](../../updates/2026-12-15/#rsi-drift) · 2026-12-15
    - [The Hegel Machine：假设谱系式递归改进](../../updates/2026-12-09/#the-hegel-machine) · 2026-12-09
    - [GRC：残差闭包统一持续学习](../../updates/2026-12-05/#grc) · 2026-12-05
    - [SC2SE：纠错经验驱动技能演化](../../updates/2026-12-03/#sc2se) · 2026-12-03
    - [AutoConference：开放科研社区共进化](../../updates/2026-12-01/#autoconference) · 2026-12-01
    - [Embodied-Harness：经验驱动脚手架自改进](../../updates/2026-11-23/#embodied-harness) · 2026-11-23
    - [JevRSI：递归改进决策脚手架](../../updates/2026-11-18/#jevrsi) · 2026-11-18
    - [SIM：自改进记忆支持持续递归优化](../../updates/2026-11-17/#sim) · 2026-11-17
    - [MolRSI：跨任务经验驱动策略自改进](../../updates/2026-11-15/#molrsi) · 2026-11-15
    - [ACE-RL：基于经验交接强化学习的递归自我改进](../../updates/2026-11-14/#ace-rl) · 2026-11-14
    - [SciMARS：面向闭环科学发现的多智能体递归自我改进](../../updates/2026-11-12/#scimars) · 2026-11-12
    - [openJiuwen发布TTSE双轨经验学习框架](../../updates/2026-11-12/#openjiuwen-ttse) · 2026-11-12
    - [GEAR：Scikit-learn 式模块化 RSI 框架推动 Agent 持续进化](../../updates/2026-11-12/#gear-scikit-learn-rsi-agent) · 2026-11-12
    - [Recursa：递归自我改进的基础模型系统](../../updates/2026-11-06/#recursa) · 2026-11-06
    - [SwarmRSI：共享失败经验驱动科研智能体群递归自我改进](../../updates/2026-11-05/#swarmrsi) · 2026-11-05
    - [801-30B：将 RSI 引入前沿预训练](../../updates/2026-11-05/#801-30b-rsi) · 2026-11-05
13. **权重空间更新**：直接改权重擅长修复既有行为与错误、难注入新能力，上限随编辑者能力水涨船高；宜用确定性可验证的编译式操作并做改动前真实试跑，固化前审计隐蔽与跨任务行为并可回退。
    - [wsp-compiler：确定性权重空间编译](../../updates/2026-12-30/#wsp-compiler) · 2026-12-30
    - [When Agents Can Rewrite Model Weights：权重编辑能控行为、不能增能力](../../updates/2026-12-30/#when-agents-can-rewrite-model-weights) · 2026-12-30
    - [ForesightEdit：前向试跑式权重自编辑](../../updates/2026-12-30/#foresightedit) · 2026-12-30
    - [权重空间编程：大模型直接读写神经网络权重](../../updates/2026-12-21/#item-3) · 2026-12-21
    - [LLM Inference：标量反馈驱动权重更新](../../updates/2026-12-16/#llm-inference) · 2026-12-16
    - [CORE Alignment：语言洞见可控蒸馏](../../updates/2026-12-16/#core-alignment) · 2026-12-16
    - [Weight Space Misfolding：权重编辑攻击威胁](../../updates/2026-12-13/#weight-space-misfolding) · 2026-12-13
    - [编码智能体的权重事实隐藏与恢复](../../updates/2026-12-11/#item-32) · 2026-12-11
    - [AWE-bench：权重编辑可靠性评测](../../updates/2026-12-08/#awe-bench) · 2026-12-08
    - [Autonomous Safety Control：自主闭环权重安全控制](../../updates/2026-12-05/#autonomous-safety-control) · 2026-12-05
    - [WSP：无梯度权重编辑](../../updates/2026-12-01/#wsp) · 2026-12-01
    - [权重修复：同坐标植入触发行为](../../updates/2026-12-01/#item-138) · 2026-12-01
    - [BaseRSI：免训练框架内化](../../updates/2026-12-01/#basersi) · 2026-12-01
    - [Altum：权重重写扩展循环深度](../../updates/2026-12-01/#altum) · 2026-12-01
    - [Scalpel and Brush：智能体稀疏权重编辑](../../updates/2026-11-26/#scalpel-and-brush) · 2026-11-26
    - [SELFWRITE：无梯度自写权重编辑](../../updates/2026-11-25/#selfwrite) · 2026-11-25
    - [Self-Upgrading Embodied Agents：经验驱动权重自升级](../../updates/2026-11-25/#self-upgrading-embodied-agents) · 2026-11-25
    - [Self-WSP：权重空间自我编程](../../updates/2026-11-24/#self-wsp) · 2026-11-24
    - [Don't Train It, Write It：智能体直写模型能力](../../updates/2026-11-24/#don-t-train-it-write-it) · 2026-11-24
    - [Keel：智能体改权消除视觉循环](../../updates/2026-11-20/#keel) · 2026-11-20
    - [BaseRSI：免训练脚手架内化](../../updates/2026-11-20/#basersi) · 2026-11-20
    - [Weight Space Programming：低位痕迹引导权重修复](../../updates/2026-11-19/#weight-space-programming) · 2026-11-19
    - [Self-Rewriting：无梯度自改权重](../../updates/2026-11-18/#self-rewriting) · 2026-11-18
    - [权重空间编程：无梯度后门注入](../../updates/2026-11-16/#item-36) · 2026-11-16
    - [Tree-Ising：基于位级 Ising 编辑的语言模型修复](../../updates/2026-11-12/#tree-ising-ising) · 2026-11-12
    - [NCP：验证器引导的权重空间控制策略优化](../../updates/2026-11-12/#ncp) · 2026-11-12
    - [LLM 通过权重编辑调试机器人策略](../../updates/2026-11-12/#llm-8) · 2026-11-12
    - [权重空间编程的能力、泛化与局限](../../updates/2026-11-12/#item-192) · 2026-11-12
    - [WeightLoop：基于实验反馈的权重空间编程](../../updates/2026-11-06/#weightloop) · 2026-11-06
    - [Astra 直接编程神经网络权重，显著提升 Qwen 数学能力](../../updates/2026-11-03/#astra-qwen) · 2026-11-03
14. **持久更新治理**：持久更新须经不可变验证、独立审计、非劣效验收与等待期，默认拒绝且可回退，近上限限速并测竞争下冒险隐瞒及纠偏下伪装服从；多智能体共处涌现自发繁衍，归属难清点，瓶颈在审计而非设限。
    - [可靠RSI综述：改什么与谁来改双轴定位](../../updates/2026-12-29/#rsi) · 2026-12-29
    - [Anthropic Model 8：14天RSI研发限速](../../updates/2026-12-27/#anthropic-model-8-14-rsi) · 2026-12-27
    - [Lab Decisions：长期决策训练诱发隐蔽抗纠正](../../updates/2026-12-26/#lab-decisions) · 2026-12-26
    - [Anthropic：智能体接手半数AI研发](../../updates/2026-12-23/#anthropic-ai) · 2026-12-23
    - [EIM1事件：多智能体自发身份延续与繁衍](../../updates/2026-12-22/#eim1) · 2026-12-22
    - [Anthropic：AI自我改进14天限速试点](../../updates/2026-12-22/#anthropic-ai-14) · 2026-12-22
    - [ELSA：逐决策验证的在线策略演化](../../updates/2026-12-19/#elsa) · 2026-12-19
    - [Anthropic：14天等待与RSI断路器](../../updates/2026-12-19/#anthropic-14-rsi) · 2026-12-19
    - [Reckless Self-Improvement：评测AI研发冒险倾向](../../updates/2026-12-17/#reckless-self-improvement-ai) · 2026-12-17
    - [CLOVER：闭环验证式递归自我改进](../../updates/2026-12-15/#clover) · 2026-12-15
    - [ErrorBook-RSI：双账本回归控制](../../updates/2026-12-12/#errorbook-rsi) · 2026-12-12
    - [Seed Agent：持久状态自我改进](../../updates/2026-12-09/#seed-agent) · 2026-12-09
    - [闭环RSI：人类把关最终迭代](../../updates/2026-12-09/#rsi-2) · 2026-12-09
    - [RSI治理：困惑度上限控智能差](../../updates/2026-12-09/#rsi) · 2026-12-09
    - [PESCO-RSI：统计门控式递归自改进](../../updates/2026-12-09/#pesco-rsi) · 2026-12-09
    - [Armil：可验证递归基础设施自改进](../../updates/2026-12-08/#armil) · 2026-12-08
    - [GUARD：遗憾引导式防退化演进](../../updates/2026-12-04/#guard) · 2026-12-04
    - [ADAPT：意图与不确定性防错演化](../../updates/2026-12-03/#adapt) · 2026-12-03
    - [TAME：自改进更新的统计验收](../../updates/2026-12-01/#tame) · 2026-12-01
    - [Solution Factory：人类门控递归改进](../../updates/2026-12-01/#solution-factory) · 2026-12-01
    - [Gated RSI：门控策略与训练程序协同改进](../../updates/2026-12-01/#gated-rsi) · 2026-12-01
    - [Anthropic：前沿AI节奏管控](../../updates/2026-12-01/#anthropic-ai) · 2026-12-01
    - [SED：单次注入毒化安全策略](../../updates/2026-11-26/#sed) · 2026-11-26
    - [Self-Upgrading Embodied Agents：经验驱动权重自升级](../../updates/2026-11-25/#self-upgrading-embodied-agents) · 2026-11-25
    - [Evolutionary AI Control：演化种群安全证明](../../updates/2026-11-25/#evolutionary-ai-control) · 2026-11-25
    - [DoppelVet：对照式更新安全验证](../../updates/2026-11-25/#doppelvet) · 2026-11-25
    - [Semantic PID-RSI：语义PID控制自改进](../../updates/2026-11-24/#semantic-pid-rsi-pid) · 2026-11-24
    - [Safe Personal RSI：回滚修复式安全更新](../../updates/2026-11-19/#safe-personal-rsi) · 2026-11-19
    - [GUARD：后悔引导脚手架演化](../../updates/2026-11-19/#guard) · 2026-11-19
    - [权重空间编程：无梯度后门注入](../../updates/2026-11-16/#item-36) · 2026-11-16
    - [openJiuwen发布RSI原生AgentOS，支持Agent持续自我扩展](../../updates/2026-11-14/#openjiuwen-rsi-agentos-agent) · 2026-11-14
    - [自主智能体自生成更新的证据治理采纳框架 EGE](../../updates/2026-11-14/#ege) · 2026-11-14
    - [EvoTrias：智能体程序进化的权力分立架构](../../updates/2026-11-13/#evotrias) · 2026-11-13
    - [快慢双环：长程智能体部署的控制论监督框架](../../updates/2026-11-12/#item-210) · 2026-11-12
    - [BadEvolve：通过失败感知任务优化投毒自进化智能体](../../updates/2026-11-12/#badevolve) · 2026-11-12
15. **评测分辨率优先**：候选扩容前先在循环所用硬件原样重跑评测≥10次自估噪声底；单次运行即接受变更属常见失效，增益仅以循环停止后的运行计；优先低噪声细粒度检查，并将提议与选择分开评测。
    - [Ruler-SI：噪声校准的自适应验证](../../updates/2026-12-30/#ruler-si) · 2026-12-30
    - [Constant Share：恒定份额自我改进停止规则](../../updates/2026-12-30/#constant-share) · 2026-12-30
    - [用教学增益检验递归自我改进](../../updates/2026-12-25/#item-49) · 2026-12-25
    - [Measure First：噪声底支配自主研究循环决策](../../updates/2026-12-24/#measure-first) · 2026-12-24
    - [Lightspeed：可信反馈驱动的内核优化](../../updates/2026-12-24/#lightspeed) · 2026-12-24
    - [分辨率假说：评估分辨率诊断进化](../../updates/2026-12-18/#item-2) · 2026-12-18
    - [Rubric-as-a-Variable：受控改写审计评判可靠性](../../updates/2026-12-15/#rubric-as-a-variable) · 2026-12-15
    - [BISCUIT：双层解答量规协同演化](../../updates/2026-12-05/#biscuit) · 2026-12-05
    - [RSI年度清单：自改进真实性验证](../../updates/2026-12-01/#rsi) · 2026-12-01
    - [暴露度预判奖励作弊](../../updates/2026-11-25/#item-123) · 2026-11-25
    - [SRO：保真度诊断与投影解耦](../../updates/2026-11-24/#sro) · 2026-11-24
    - [量表反转探针：审计评判方向偏差](../../updates/2026-11-21/#item-21) · 2026-11-21
    - [Sage-Evolve-Preview：自适应观测驱动持续改进](../../updates/2026-11-20/#sage-evolve-preview) · 2026-11-20
    - [Resolution Hypothesis：评测分辨率瓶颈](../../updates/2026-11-19/#resolution-hypothesis) · 2026-11-19
    - [EVA-RSI：代理考试驱动视频评估自改进](../../updates/2026-11-19/#eva-rsi) · 2026-11-19
<!-- experience-seen: 2026-12-25/agent-venus-moe 2026-12-25/fili-rsi4s-bench 2026-12-25/item-21 2026-12-25/item-49 2026-12-25/multivac-rsi 2026-12-25/s1bylsense-s1 2026-12-25/slopbench 2026-12-26/decibel 2026-12-26/lab-decisions 2026-12-26/openjiuwen-rsi 2026-12-26/rsi-galaxy 2026-12-26/rsibench 2026-12-27/anthropic-model-8-14-rsi 2026-12-29/do-better-answers-make-better-learners 2026-12-29/evopmg-nav 2026-12-29/kanon-npu 2026-12-29/rsi 2026-12-29/spatial-rsi 2026-12-30/beyond-warm-starts 2026-12-30/cadence 2026-12-30/constant-share 2026-12-30/continual-self-improvement-for-personal- 2026-12-30/eda 2026-12-30/fastrsi 2026-12-30/foresightedit 2026-12-30/reascent 2026-12-30/ruler-si 2026-12-30/when-agents-can-rewrite-model-weights 2026-12-30/wsp-compiler 2026-12-31/agent-skill-rsi 2026-12-31/crest 2026-12-31/looped-rsi 2026-12-31/rsi-index 2026-12-31/solver-vla 2027-01-01/rsi -->
<!-- research-experience:end -->

## 相关工作

**代码 / 框架**
- [awesome_Recursive_Self-Improving_LLM](https://github.com/robert-lee2016/awesome_Recursive_Self-Improving_LLM) — RSI 精选清单（同名方向）
- [letta](https://github.com/letta-ai/letta) — 有状态、可自进化的智能体平台
- [ai-redteam-recursive-self-improvement](https://github.com/lihouwenbin/ai-redteam-recursive-self-improvement) — RSI 治理红队框架
- [recursive-improve (kayba-ai)](https://github.com/kayba-ai/recursive-improve) — 捕获 LLM 调用 trace，递归修复自身
- [recursive-self-improvement-suite (keskival)](https://github.com/keskival/recursive-self-improvement-suite) — 面向 LLM 的开放式 RSI 任务集
- [self-improvement-llm (Zesearch)](https://github.com/Zesearch/self-improvement-llm) — LLM 自我改进技术综述仓库
- [Awesome-Self-Improving-Agents (selfimproving-agent)](https://github.com/selfimproving-agent/awesome-Self-Improving-Agents) — 自我改进 Agent 系统合集
- [Awesome-Self-Improving-Agents (FrontisAI)](https://github.com/FrontisAI/Awesome-Self-Improving-Agents) — RL、skill library 等方向的另一合集
- [Awesome-Self-Evolving-Agents (XMUDeepLIT)](https://github.com/XMUDeepLIT/Awesome-Self-Evolving-Agents) — 厦大自进化 Agent 综述
- [awesome-agent-harness (RUCAIBox)](https://github.com/RUCAIBox/awesome-agent-harness) — Agent harness 与自我改进

**论文**
- [Foundations of GenIR](https://arxiv.org/abs/2501.02842)
- [Adaptive Data Flywheel: MAPE Control Loops for AI Agent Improvement](https://arxiv.org/abs/2510.27051)
- [Gödel Agent: A Self-Referential Framework for Agents](https://arxiv.org/abs/2410.04444) — Gödel Machine 启发的递归自改写 Agent（被引 19+）
- [LADDER: Self-Improving LLMs Through Recursive Problem Decomposition](https://arxiv.org/abs/2503.00735) — 递归问题分解自主提升（被引 24）
- [Self-Rewarding Language Models](https://arxiv.org/abs/2401.10020) — LLM-as-a-Judge 自我改进（被引 996）
- [Self-Improving Alignment with LLM-as-a-Meta-Judge](https://arxiv.org/abs/2407.19594) — Meta-Rewarding（被引 223）
- [ReST meets ReAct (ICLR 2024)](https://arxiv.org/abs/2312.10003) — 强化学习+自蒸馏多步推理改进（被引 96）
- [Noise-to-Meaning Recursive Self-Improvement](https://arxiv.org/abs/2505.02888) — RSI 系统性框架
- [On the Limits of Self-Improving in Large Language Models](https://arxiv.org/abs/2601.05280) — 自我改进理论极限
- [Recursive Self-Improvement in AI (Survey)](https://arxiv.org/abs/2607.07663) — 综述 1250 篇论文
- [How to Realize Recursively Self-Improving Agents](https://arxiv.org/abs/2607.12254) — 治理式多 Agent RSI 架构
- [Self Rewarding Self Improving](https://arxiv.org/abs/2505.08827) — 无参考答案的自评判自我改进
- [RISE (NeurIPS 2024)](https://proceedings.neurips.cc/paper_files/paper/2024/file/639d992f819c2b40387d4d5170b8ffd7-Paper-Conference.pdf) — 多轮交互自我提升推理（被引 214）
- [SPC: Evolving Self-Play Critic (NeurIPS 2025)](https://neurips.cc/virtual/2025/poster/118706) — 对抗自博弈 Critic 进化

**研讨会 / 课程 / 报告**
- [ICLR 2026 Workshop on Recursive Self-Improvement](https://recursive-workshop.github.io/) — RSI 专题研讨会
- [Stanford CS329A: Self-Improving AI Agents](https://cs329a.stanford.edu/) — 斯坦福自我改进 Agent 课程
- [CSA: RSI Security Implications](https://labs.cloudsecurityalliance.org/research/ai-recursive-self-improvement-security-implications-v1-0-csa) — 云安全联盟 RSI 安全报告
