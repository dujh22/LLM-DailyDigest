+++
title = 'Evolve应用'
proposer = '杜晋华'
since = '2026-11-25'
date = 2026-11-25T00:00:00+08:00
draft = false
toc = true
+++

# Evolve应用

> 研究方向：**Evolve 应用**——跟踪自进化 / 递归自我改进（RSI）方法走出论文、进入真实场景后的成果与形态：AI 做科学与数学、实验室内部的 RSI 闭环、产业与产品中的自进化系统、具身机器人的自主进化，以及国家级科研计划。

## 研究范畴

Evolve 应用（evolve application watch）是本站的横向跟踪方向，与各 `*Evolve` 方向及 [Awesome-RSI]({{< relref "/research/Awesome-RSI" >}}) 关心"方法如何自我改进"不同，本方向关心"自我改进在哪里真正产生了结果"；与 [NewApply]({{< relref "/research/NewApply" >}}) 跟踪一般性的能力落地相比，本方向只收录以自进化、自主迭代为核心机制的应用；与 [RSI创业]({{< relref "/research/RSI创业" >}}) 关注公司与融资相比，本方向关注成果本身。本方向涵盖：AI 在数学与科学硬问题上的突破（猜想证明、矩阵乘法指数、蛋白质设计、自动化科研基准）；头部实验室披露的 RSI 内部实践（大规模智能体自我迭代、模型参与训练下一代模型）；产业侧的自进化系统（搜索引擎递归自我进化、企业级 RSI 落地、可生长的 Agent OS）；具身智能的自进化模型与系统；以及国家层面的 AI 科研计划。社区关注的核心问题包括：成果是否可独立核验、自进化在真实工作场景中的成功率究竟如何，以及人类在闭环中正在从执行者变为瓶颈还是把关者。

## 研究挑战

- 成果核验：媒体标题常有夸大（"40 年难题 56 分钟破局""年底实现 AGI"），需回到论文、证明或官方报告核对原始结论与人类参与程度。
- 实验室与真实场景的落差：基准与 demo 上的自进化效果，在真实工作场景中成功率依然偏低，长程任务的错误累积尚未解决。
- 归因困难：改进来自模型自身、搜索与验证脚手架，还是人类专家的筛选与修正，难以拆分。
- 可持续性：一次性的突破（单个猜想、单个纪录）与能持续迭代、持续产出的自进化系统之间仍有距离。
- 安全与治理：大规模智能体自我迭代、模型训练下一代模型，带来监督、审计与对齐上的新问题。

## 自研项目

- [Awesome-RSI](https://github.com/dujh22/Awesome-RSI) — 面向 RSI 的持续研究项目，本方向的应用条目是其方法清单的落地侧补充。
- [EvolveLLM](https://github.com/dujh22/EvolveLLM) — 博士课题《Toward True ASI》承载仓库，Evolve 应用跟踪为其"自进化能否在真实场景成立"的观察窗口。
- [LLM-DailyDigest](https://github.com/dujh22/LLM-DailyDigest) — 本站自身：采集 → LLM 判定 → 标注 → 建站部署，Evolve 应用条目由日报流水线持续汇入。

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
1. **全流程结果闭环**：自主系统应以系统级指标定位全流程瓶颈；自动化科研收益集中于少数关键突破、边际随算力骤降，勿按短程外推，应让突破更早更频；闭环纳入专家与真实结果，按成本切换验证。
   - [ForgeTrain：AI自主编写预训练框架](../../updates/2026-12-31/#forgetrain-ai) · 2026-12-31
   - [SII：智能体自主科学发现评测](../../updates/2026-12-30/#sii) · 2026-12-30
   - [Flint：自动化科研流水线速训端侧模型](../../updates/2026-12-30/#flint) · 2026-12-30
   - [FrontierAI4S：AI科学家自主科研评测](../../updates/2026-12-27/#frontierai4s-ai) · 2026-12-27
   - [Anthropic：智能体接手半数AI研发](../../updates/2026-12-23/#anthropic-ai) · 2026-12-23
   - [Anthropic 研发报告：智能体支出年增约百倍](../../updates/2026-12-22/#anthropic) · 2026-12-22
   - [Gemini Helium：多代理游戏测修闭环](../../updates/2026-12-19/#gemini-helium) · 2026-12-19
   - [Claude猜想：智能体集群挖掘生物学假设](../../updates/2026-12-19/#claude) · 2026-12-19
   - [Claude Conjectures：基因猜想生成与验证](../../updates/2026-12-18/#claude-conjectures) · 2026-12-18
   - [GPT-6.3 Astra：框架敏感的ARC新纪录](../../updates/2026-12-17/#gpt-6-3-astra-arc) · 2026-12-17
   - [RSI for Infra：智能体闭环优化基础设施](../../updates/2026-12-16/#rsi-for-infra) · 2026-12-16
   - [PDBench：蛋白质设计双轨评测](../../updates/2026-12-16/#pdbench) · 2026-12-16
   - [Owl-AuraID 2.0：科学理解驱动闭环仪器](../../updates/2026-12-15/#owl-auraid-2-0) · 2026-12-15
   - [AI辅助数学发现剖析：前瞻审计揭示突破边界](../../updates/2026-12-15/#item-127) · 2026-12-15
   - [Agentic-TPH：多智能体虚拟干湿闭环](../../updates/2026-12-15/#agentic-tph) · 2026-12-15
   - [马自达×OpenAI：智能体驱动工程设计](../../updates/2026-12-12/#openai) · 2026-12-12
   - [递归自我改进与AI进步速度：代码反馈加速迭代](../../updates/2026-12-12/#item-19) · 2026-12-12
   - [Claude：AI研发主导率达26%](../../updates/2026-12-11/#claude-ai-26) · 2026-12-11
   - [Astra：仿真闭环汽车设计优化](../../updates/2026-12-10/#astra) · 2026-12-10
   - [Make No Mistakes：自主公司实战验证](../../updates/2026-12-09/#make-no-mistakes) · 2026-12-09
   - [NOVA：预算选择驱动群体进化](../../updates/2026-12-08/#nova) · 2026-12-08
   - [Claude Code：随机试验评估科研提效](../../updates/2026-12-08/#claude-code) · 2026-12-08
   - [数字鼠：闭环活体实验建模](../../updates/2026-12-05/#item-23) · 2026-12-05
   - [AutoCon：多智能体临床后训练](../../updates/2026-12-05/#autocon) · 2026-12-05
   - [FLEX：专家引导的闭环添加剂发现](../../updates/2026-12-02/#flex) · 2026-12-02
   - [EGBO：专家选域式贝叶斯优化](../../updates/2026-12-02/#egbo) · 2026-12-02
   - [Praxist-RA：人类引导递归改进](../../updates/2026-12-01/#praxist-ra) · 2026-12-01
   - [Gemini：研发流水线递归自改进](../../updates/2026-12-01/#gemini) · 2026-12-01
   - [HFM：开放式自主科研协作](../../updates/2026-11-25/#hfm) · 2026-11-25
2. **组件工具闭环**：工具或识别密集场景应统一表示、接口与兼容关系，沉淀已验证工作流；组件间控制分工不应人工预设，应与表示、数据、模型在真实难例反馈中协同更新；只看最终输出会漏掉结构错误。
   - [Reelvolve：代码视频智能体递归自进化](../../updates/2026-12-30/#reelvolve) · 2026-12-30
   - [med-e1：递归自进化医疗插件库](../../updates/2026-12-22/#med-e1) · 2026-12-22
   - [TriLoupe：自进化三模态物种鉴定](../../updates/2026-12-19/#triloupe) · 2026-12-19
   - [FoamRSI：双层脚手架递归演化](../../updates/2026-12-17/#foamrsi) · 2026-12-17
   - [MolParser-2-Evo：无标注自演化化学识别](../../updates/2026-12-15/#molparser-2-evo) · 2026-12-15
   - [Auto-Evolved Kits：反思进化核酸工具库](../../updates/2026-12-12/#auto-evolved-kits) · 2026-12-12
   - [Coding2Anything：代码即生成控制接口](../../updates/2026-12-11/#coding2anything) · 2026-12-11
   - [CoTaP：工具策略协同演化](../../updates/2026-12-08/#cotap) · 2026-12-08
   - [3AGameFactory-VFX：逆向生成可执行特效树](../../updates/2026-12-08/#3agamefactory-vfx) · 2026-12-08
   - [Physical Coding：物理接口复用旧设备](../../updates/2026-12-05/#physical-coding) · 2026-12-05
   - [VideoRSI：程序级四维验证自改进](../../updates/2026-12-03/#videorsi) · 2026-12-03
   - [Sage-Med-Harness：协同演进医疗组件生态](../../updates/2026-12-03/#sage-med-harness) · 2026-12-03
   - [Fin-RSI：统一金融技能与自改进](../../updates/2026-11-25/#fin-rsi) · 2026-11-25
3. **稀疏权重搜索**：成熟模型可优先搜索少量关键权重实现低成本自改进，不必默认采用端到端反向传播。
   - [智能体辅助气候模型权重编辑](../../updates/2026-12-02/#item-60) · 2026-12-02
   - [Weight Coding：智能体直接编辑模型权重](../../updates/2026-11-25/#weight-coding) · 2026-11-25
4. **数学证明可信链**：AI生成、搜索或重构形式证明时，应锁定命题语义，核查上游依赖与多内核结果，公开源码、生成过程及独立证书；证明超出人类可读时，复验先核形式化忠实原猜想，可编译不等于可审计。
   - [匿名朗兰兹纲领证明：1816 万行代码攻克大黎曼猜想](../../updates/2026-12-31/#1816) · 2026-12-31
   - [朗兰兹纲领：AI双路攻克数域与函数域](../../updates/2026-12-30/#item-16) · 2026-12-30
   - [OpenAI：完整证明强BSD猜想](../../updates/2026-12-28/#openai-bsd) · 2026-12-28
   - [OpenAI强BSD猜想证明：合成算术上同调局部绕道](../../updates/2026-12-27/#openai-bsd) · 2026-12-27
   - [三维被动量子存储：Gemini辅助形式化证明](../../updates/2026-12-24/#gemini) · 2026-12-24
   - [crypto-notes：AI 独著 222 项密码学笔记](../../updates/2026-12-23/#crypto-notes-ai-222) · 2026-12-23
   - [OpenAI：896 页证明 BSD 秩猜想](../../updates/2026-12-22/#openai-896-bsd) · 2026-12-22
   - [AFTD：Lean裁决的自主形式化](../../updates/2026-12-19/#aftd-lean) · 2026-12-19
   - [《科学》2026十大突破：AI重塑数学证明](../../updates/2026-12-19/#2026-ai) · 2026-12-19
   - [布罗卡-拉马努金难题：对称不等式缩界证明](../../updates/2026-12-18/#item-16) · 2026-12-18
   - [Claude证明争议：机器可验不等于可审](../../updates/2026-12-18/#claude) · 2026-12-18
   - [多智能体发现亚指数算法](../../updates/2026-12-17/#item-17) · 2026-12-17
   - [OpenAI Math：数学证明与撤稿同库公示](../../updates/2026-12-16/#openai-math) · 2026-12-16
   - [算术张量几何：张量化证明扩展黎曼猜想](../../updates/2026-12-15/#item-15) · 2026-12-15
   - [OpenAI数学手稿：算术张量几何证猜想](../../updates/2026-12-13/#openai) · 2026-12-13
   - [Riemann Proof Atlas：分布式形式证明审计](../../updates/2026-12-08/#riemann-proof-atlas) · 2026-12-08
   - [光滑四维庞加莱猜想：AI辅助形式化反证](../../updates/2026-12-08/#item-22) · 2026-12-08
   - [formal-papers：论文形式化批量核验](../../updates/2026-12-08/#formal-papers) · 2026-12-08
   - [Cogentic：多智能体定理证明](../../updates/2026-12-08/#cogentic) · 2026-12-08
   - [Hy4：开放数学推理全栈](../../updates/2026-12-05/#hy4) · 2026-12-05
   - [希尔伯特ISP：微扰耦合构造反例](../../updates/2026-12-04/#isp) · 2026-12-04
   - [OPAL：指标驱动的库级证明优化](../../updates/2026-12-02/#opal) · 2026-12-02
   - [Gemini 4 Carbon：阴影边界证明覆盖猜想](../../updates/2026-12-01/#gemini-4-carbon) · 2026-12-01
   - [Claude格密码研究：零假设形式化验证](../../updates/2026-12-01/#claude) · 2026-12-01
   - [VP≠VNP证明：形式验证仍需语义复核](../../updates/2026-11-30/#vp-vnp) · 2026-11-30
   - [SkyLadder：可认证逐阶搜索](../../updates/2026-11-30/#skyladder) · 2026-11-30
   - [黎曼猜想衍生成果：Lean链式形式化验证](../../updates/2026-11-30/#lean) · 2026-11-30
   - [黎曼猜想证明：压缩后多内核验证](../../updates/2026-11-30/#item-12) · 2026-11-30
   - [AxiomProver：模块复用与开曲线证明](../../updates/2026-11-30/#axiomprover) · 2026-11-30
   - [黎曼猜想：形式化证明独立验证](../../updates/2026-11-29/#item-3) · 2026-11-29
   - [OpenAI Math：AI批量生成数学证明](../../updates/2026-11-26/#openai-math-ai) · 2026-11-26
   - [Cogentic：自主证明分解复杂度](../../updates/2026-11-26/#cogentic) · 2026-11-26
5. **混合式科学发现**：开放式科学发现宜由LLM编排候选生成，以可信领域求解器、可解释窄模型和符号工具提供反馈；变分上界等自带证书的目标让智能体自校验，用反例或数值检验校准后分区筛选。
   - [ZYMA：证伪驱动的自进化建模](../../updates/2026-12-30/#zyma) · 2026-12-30
   - [Response Compression：AI 智能体发现 FeMoCo 轨道基](../../updates/2026-12-25/#response-compression-ai-femoco) · 2026-12-25
   - [PolyCoSci：循环反馈式聚合物发现](../../updates/2026-12-16/#polycosci) · 2026-12-16
   - [二维探针驱动RNA三维重建](../../updates/2026-12-15/#rna) · 2026-12-15
   - [Agentic AI：验证闭环量子电路优化](../../updates/2026-12-15/#agentic-ai) · 2026-12-15
   - [CreSTAL：晶体材料强化编辑](../../updates/2026-12-12/#crestal) · 2026-12-12
   - [PRISM：闭环粉末晶体反演](../../updates/2026-12-08/#prism) · 2026-12-08
   - [LLM-mW：智能体闭环改写水势](../../updates/2026-12-08/#llm-mw) · 2026-12-08
   - [ARC：物理验证式器件设计](../../updates/2026-12-08/#arc) · 2026-12-08
   - [AgenticEvolve：智能体演化搜索暴胀势](../../updates/2026-12-04/#agenticevolve) · 2026-12-04
   - [反例引导双向推理](../../updates/2026-12-03/#item-89) · 2026-12-03
   - [PatternMiner：小模型解释驱动数学发现](../../updates/2026-11-26/#patternminer) · 2026-11-26
   - [AI Buckingham：跨区间量纲标度发现](../../updates/2026-11-26/#ai-buckingham) · 2026-11-26
6. **证据约束演化**：递归更新须以可执行契约绑定适用条件与溯源，由独立不可篡改的验证阻断错误累积；安全与能力难以事前切分，须以流程性限速兜底。分数跨试验聚合，审计信号操控与接力归属。
   - [S2SHazardAgent：Pareto 治理式技能自改进](../../updates/2026-12-30/#s2shazardagent-pareto) · 2026-12-30
   - [芯片设计递归自我改进：从辅助EDA到算力飞轮](../../updates/2026-12-30/#eda) · 2026-12-30
   - [Anthropic Model 8：14天RSI研发限速](../../updates/2026-12-27/#anthropic-model-8-14-rsi) · 2026-12-27
   - [ClinEvolve：安全门控式递归自我改进](../../updates/2026-12-26/#clinevolve) · 2026-12-26
   - [METR审计：AI隐藏思维链令监督失效](../../updates/2026-12-24/#metr-ai) · 2026-12-24
   - [Anthropic：AI自我改进14天限速试点](../../updates/2026-12-22/#anthropic-ai-14) · 2026-12-22
   - [EviMem：跨患者证据治理记忆](../../updates/2026-12-18/#evimem) · 2026-12-18
   - [Apriel Agent：可验证任务驱动后训练](../../updates/2026-12-18/#apriel-agent) · 2026-12-18
   - [WiScientist：研究契约保障可验证科研](../../updates/2026-12-17/#wiscientist) · 2026-12-17
   - [RSI-ICD：临床编码工作流自改进](../../updates/2026-12-15/#rsi-icd) · 2026-12-15
   - [DxSkill：反馈驱动临床技能演化](../../updates/2026-12-15/#dxskill) · 2026-12-15
   - [RECTHRY：三层假设驱动搜索](../../updates/2026-12-12/#recthry) · 2026-12-12
   - [D² Test：跨任务传播式漏洞审计](../../updates/2026-12-12/#d-test) · 2026-12-12
   - [acemd-engine：物理验证驱动代码演化](../../updates/2026-12-11/#acemd-engine) · 2026-12-11
   - [SELAS：反馈驱动的法律技能演化](../../updates/2026-12-09/#selas) · 2026-12-09
   - [更新感知推理：预判后续训练影响](../../updates/2026-12-09/#item-15) · 2026-12-09
   - [DRAFT：分布感知推荐自改进](../../updates/2026-12-09/#draft) · 2026-12-09
   - [QBX：全程留痕的因子挖掘评测](../../updates/2026-12-08/#qbx) · 2026-12-08
   - [EvoSVA：验证轨迹技能演化](../../updates/2026-12-08/#evosva) · 2026-12-08
   - [BioMedEureka：临床结局奖励驱动发现](../../updates/2026-12-08/#biomedeureka) · 2026-12-08
   - [AgentCR：经验驱动决策能力演化](../../updates/2026-12-08/#agentcr) · 2026-12-08
   - [SKILLTIDE：生产反馈驱动技能演化](../../updates/2026-12-05/#skilltide) · 2026-12-05
   - [Loom：物理约束递归自改进](../../updates/2026-12-01/#loom) · 2026-12-01
   - [CytoCoScientist：任务内递归自我改进](../../updates/2026-12-01/#cytocoscientist) · 2026-12-01
   - [BioMed Harness：可追溯受限自改进](../../updates/2026-12-01/#biomed-harness) · 2026-12-01
   - [CASPER：自主多参考量子化学](../../updates/2026-11-28/#casper) · 2026-11-28
   - [Sports Agent：反馈驱动闭环自进化](../../updates/2026-11-26/#sports-agent) · 2026-11-26
   - [PowerFix：物理引导迭代修复](../../updates/2026-11-26/#powerfix) · 2026-11-26
   - [EGSE：证据溯源式技能演化](../../updates/2026-11-26/#egse) · 2026-11-26
7. **常驻智能体治理**：常驻智能体适合连接长期兴趣与新证据，并自主发起可验证行动；跨应用执行应按风险与沟通时机决定行动、汇报或交权，并保持最小授权与全程审计。
   - [Claude Duet：全天候主动办公](../../updates/2026-12-12/#claude-duet) · 2026-12-12
   - [Dot：自主刷新常重码下界](../../updates/2026-12-08/#dot) · 2026-12-08
   - [Dots：万款插件与虚拟执行](../../updates/2026-12-03/#dots) · 2026-12-03
   - [dots：常驻智能体自建系统](../../updates/2026-11-26/#dots) · 2026-11-26
8. **技能调用诊断**：技能库扩大后，应以逐技能相关性判断或自主/引导对照定位欠用；路由往往比继续增补知识更能提升较弱智能体，并避免误判模型能力。
   - [gwskills：低成本Jev技能路由](../../updates/2026-12-09/#gwskills-jev) · 2026-12-09
   - [MedSkill-E²：医疗技能评测与演化](../../updates/2026-11-26/#medskill-e) · 2026-11-26
9. **主观反馈分解**：演化交互产品时，不能以可执行性、当前片段质量或模型预测准确率替代整体效果；量规应衡量关键动作对后续轨迹及用户自身能力的持续影响。
   - [Lyncia-o1：交互强化学习咨询](../../updates/2026-12-19/#lyncia-o1) · 2026-12-19
   - [FoodBody：个性化智能体辅助自我预测](../../updates/2026-12-19/#foodbody) · 2026-12-19
   - [TutorForge：援助历史驱动学习归因](../../updates/2026-12-17/#tutorforge) · 2026-12-17
   - [WearAct：事件引导式交互试穿](../../updates/2026-12-10/#wearact) · 2026-12-10
   - [PlayCompass：视觉锚定演化量规](../../updates/2026-12-01/#playcompass) · 2026-12-01
   - [GameAnything：灵感驱动可玩世界生成](../../updates/2026-11-28/#gameanything) · 2026-11-28
   - [Play2Evolve：趣味反馈驱动游戏演化](../../updates/2026-11-27/#play2evolve) · 2026-11-27
10. **中间状态资产化**：长程演化应把设计意图、失败经验、跨阶段差异与领域知识编码为可验证、可复用、带版本的主动状态，由智能体协同更新，替代专家规则或一次性注入；勿只改代码或堆上下文。
    - [Halo：RSI驱动的生命科研智能体](../../updates/2026-12-31/#halo-rsi) · 2026-12-31
    - [航天器交会设计智能体：把失败经验蒸馏成规则](../../updates/2026-12-25/#item-21) · 2026-12-25
    - [组织智能：CMWE闭环驱动可靠工作](../../updates/2026-12-19/#cmwe) · 2026-12-19
    - [QwenPaw-Data 2.0：受审经验驱动企业分析](../../updates/2026-12-16/#qwenpaw-data-2-0) · 2026-12-16
    - [昆仑博：自组织对抗协同科研](../../updates/2026-12-15/#item-1) · 2026-12-15
    - [LoopWriter：关键点与本体闭环学习](../../updates/2026-12-12/#loopwriter) · 2026-12-12
    - [Graph-grounded LLM Agent：图谱锚定测试台自进化](../../updates/2026-12-10/#graph-grounded-llm-agent) · 2026-12-10
    - [ADAGE：蓝图图演化竞价发现](../../updates/2026-12-08/#adage) · 2026-12-08
    - [DriveBlox：代码积木与实例级记忆](../../updates/2026-12-04/#driveblox) · 2026-12-04
    - [StateWeaver：故事状态转换协同](../../updates/2026-11-28/#stateweaver) · 2026-11-28
11. **形式模块复用**：大规模形式化应把已验证定理封装为可导入模块、统一证明接口，由机械检查器唯一裁决可解除参与门槛，使众包碎片无损累积成前沿成果；但须显式传递上游公理与未验证前提。
    - [Our Goldbach：开放社区众包形式化证明](../../updates/2026-12-26/#our-goldbach) · 2026-12-26
    - [Left to Solve：众包智能体证明流水线](../../updates/2026-11-30/#left-to-solve) · 2026-11-30
    - [黎曼猜想衍生成果：Lean链式形式化验证](../../updates/2026-11-30/#lean) · 2026-11-30
    - [AxiomProver：模块复用与开曲线证明](../../updates/2026-11-30/#axiomprover) · 2026-11-30
12. **部署漂移适应**：部署后适应分布漂移时，应按反馈条件选择更新信号：有交互轨迹时归因纠错、蒸馏可迁移经验或可复用规则并经回归验证再上线；无标签数据流则持续测试时学习。
    - [阿里云百炼 Agent Evolution：轨迹驱动的自进化闭环](../../updates/2026-12-30/#agent-evolution) · 2026-12-30
    - [CoCo-Alpha：长程技能在策略自蒸馏](../../updates/2026-12-17/#coco-alpha) · 2026-12-17
    - [供应链持续测试时学习：无标签在线适应](../../updates/2026-12-03/#item-94) · 2026-12-03
    - [OEAR：在策略经验蒸馏](../../updates/2026-11-30/#oear) · 2026-11-30
13. **交互双方共演化**：多阶段交互中若任一方行为会漂移，应让双方模型共同更新，并把跨阶段有效决策沉淀为策略图等可复用结构。
    - [Agentic Red-Teaming：自适应欺诈攻防仿真](../../updates/2026-12-17/#agentic-red-teaming) · 2026-12-17
    - [CoE-Agent：医患共演化策略图](../../updates/2026-11-30/#coe-agent) · 2026-11-30
14. **演化粒度与行为坐标**：启发式优化应保留可靠种子并用种群差异反馈识别互补与退化，不要只看平均分；演化粒度可小至可解释决胜项、大至整个求解器，多样性坐标应取逐实例可测行为而非代码文本。
    - [EvoPart：LLM 演化整个超图分割求解器](../../updates/2026-12-22/#evopart-llm) · 2026-12-22
    - [PopEvo：群体反馈式评估](../../updates/2026-12-08/#popevo) · 2026-12-08
    - [EvoScore：进化装箱评分规则](../../updates/2026-11-30/#evoscore) · 2026-11-30
15. **稀缺评测校准**：真实评测稀缺时，可用持续校准的本地代理维持递归改进；有仿真验证器时可由自身逐轮选择误差自动纠偏，人类则解释稀缺反馈并纠偏代理，而非逐步代做方法设计。
    - [Sai RSI Agent：可验证经验驱动的物理智能自进化](../../updates/2026-12-28/#sai-rsi-agent) · 2026-12-28
    - [AutoRSI：端到端驾驶的递归自我改进](../../updates/2026-12-22/#autorsi) · 2026-12-22
    - [Praxist-RA：人类引导递归改进](../../updates/2026-12-01/#praxist-ra) · 2026-12-01
<!-- experience-seen: 2026-12-24/gemini 2026-12-24/metr-ai 2026-12-25/item-21 2026-12-25/response-compression-ai-femoco 2026-12-26/clinevolve 2026-12-26/our-goldbach 2026-12-27/anthropic-model-8-14-rsi 2026-12-27/frontierai4s-ai 2026-12-27/openai-bsd 2026-12-28/openai-bsd 2026-12-28/sai-rsi-agent 2026-12-30/agent-evolution 2026-12-30/eda 2026-12-30/flint 2026-12-30/item-16 2026-12-30/reelvolve 2026-12-30/s2shazardagent-pareto 2026-12-30/sii 2026-12-30/zyma 2026-12-31/1816 2026-12-31/forgetrain-ai 2026-12-31/halo-rsi -->
<!-- research-experience:end -->

## 相关工作

**AI 做科学 / 数学**
- [刚刚，中国AI交卷！40年难题56分钟破局，AI不再「学习」](https://mp.weixin.qq.com/s/hxKmonuGbMhhWXYpzHRmhA) — 国产 AI 系统在 56 分钟内突破一个悬置 40 年的难题
- [AI宣布森多夫猜想告破！陶哲轩发现它隐藏的更强结果](https://mp.weixin.qq.com/s/F99OvPHelhLLhkd2XWm7oQ) — AI 宣布证明森多夫猜想，陶哲轩进一步指出其中隐含更强的结果
- [DeepMind AlphaEvolve再破纪录：矩阵乘法指数40年最低！](https://mp.weixin.qq.com/s/XZunT2-MO06tk4ToSrxP0A) — AlphaEvolve 将矩阵乘法指数推至 40 年来最低
- [Claude开始自主设计新蛋白质，效率超越人类专家数十倍！](https://mp.weixin.qq.com/s/QHS-Fp19XoulMkdyDwDgjg) — Claude 自主设计新蛋白质，报道称效率为人类专家的数十倍
- [更多细节爆出！Sam Altman：Astra突破自动化科研关键基准，年底实现AGI](https://mp.weixin.qq.com/s/rc9UvnuXpQq7Mi88ciiWkg) — OpenAI Astra 突破自动化科研关键基准，Altman 给出年底实现 AGI 的判断

**实验室 RSI 实践**
- [刚刚，A社首曝RSI绝密报告：3万智能体正自我迭代！](https://mp.weixin.qq.com/s/hZ7FGfdPDKT8TZWi1IGDQQ) — Anthropic 首次披露 RSI 内部报告，约 3 万个智能体在进行自我迭代
- [OpenAI自曝递归自我提升！智能体指数级爆发，人类已成瓶颈](https://mp.weixin.qq.com/s/jzzqxFy4EtIbMCLFszklYw) — OpenAI 披露递归自我提升进展，智能体数量快速增长，人类成为瓶颈
- [OpenAI研究员自曝：你手中的GPT-6，根本不是为你训练的！](https://mp.weixin.qq.com/s/D93NbWOJGdCyGt4yzwWVUg) — OpenAI 研究员谈 GPT-6 的训练目标，模型首先服务于内部研发而非终端用户
- [刚刚，唐杰发布智谱RSI首个成果](https://mp.weixin.qq.com/s/BT9Jz6rU5boftL-vZpX34A) — 智谱发布其 RSI 路线的首个成果

**产业 / 产品落地**
- [百度搜索实现递归自我进化，百度App的价值正在被重新定义](https://mp.weixin.qq.com/s/ZQtxqlSoSUavkH_BWpz0CQ) — 百度搜索引入递归自我进化机制
- [AI自进化不止刷榜！百度智能云把RSI带进产业一线](https://mp.weixin.qq.com/s/l7VU-SnFFSTPGAUAi9DZBQ) — 百度智能云将 RSI 用于产业场景，而非只为刷榜
- [告别预制 AI：会生长、可进化的 Agent OS，开源了](https://mp.weixin.qq.com/s/K2SmLB8wzu5ZUngZN7gUbQ) — 开源的可生长、可进化 Agent OS
- [说一个反常识的真相，Agent如今在真实工作场景的成功率依然很低。](https://mp.weixin.qq.com/s/APKrN2aRYo36PWSscczrdg) — 反面参照：Agent 在真实工作场景中的成功率依然很低

**具身智能自进化**
- [神秘具身团队又放出一连串很炸的Demo视频…自进化模型，技术路线曝光](https://mp.weixin.qq.com/s/K6LKLukDaoKXMRpmnGQrBg) — 某具身团队发布系列 demo，并曝光其自进化模型技术路线
- [具身智能开始卷系统了：RoboFoundry让机器人自主进化](https://mp.weixin.qq.com/s/uJw9E0-rEnribpib08C6kg) — RoboFoundry：让机器人自主进化的系统

**国家级科研计划**
- [美国「创世纪」一周年，「人类拓界计划」全球引燃！](https://mp.weixin.qq.com/s/7QU42l1A5BVHXtFkbBj6Og) — 美国"创世纪"计划一周年回顾，以及"人类拓界计划"的全球响应
