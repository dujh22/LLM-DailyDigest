+++
title = 'RobotEvolve'
proposer = '杜晋华'
since = '2026-10-18'
date = 2026-10-18T00:00:00+08:00
draft = false
toc = true
+++

# RobotEvolve

> 研究方向：**具身智能自进化**——机器人 / 具身 Agent 在仿真与真实环境中通过自主数据采集、自动奖励设计与 sim-to-real 迭代持续提升。

## 研究范畴

具身智能自进化（embodied self-evolution）关注机器人与具身 Agent 如何在与物理（或高保真仿真）世界的交互中自主改进：由模型自己提出任务、生成场景与资产、设计奖励函数、采集与筛选轨迹，再回灌到视觉-语言-动作（VLA）基础模型的训练中，形成"任务生成 → 仿真执行 → 数据回灌 → 模型更新 → sim-to-real 验证"的闭环。本方向涵盖：VLA / 通用机器人基础模型、跨本体（cross-embodiment）数据与迁移、LLM 驱动的奖励与课程自动设计（Eureka 类）、生成式仿真与自动场景合成（RoboGen 类）、世界模型驱动的想象训练，以及具身 Agent 的技能库积累与长程规划。社区关注的核心问题包括：真实交互数据昂贵且不可无限扩展时如何让自进化闭环"跑得起"、仿真进化出的能力能否稳定迁移到真实机器人、自动奖励与自评是否会被策略作弊，以及如何度量具身能力的真实泛化而非在固定基准上过拟合。

## 研究挑战

- 真实世界数据采集成本高、不可逆风险大，自进化闭环难以高频迭代。
- sim-to-real 差距：仿真中进化出的策略在真实环境中退化。
- 自动奖励设计与自评信号的作弊与误导（reward hacking）。
- 跨本体、跨任务的泛化度量缺乏统一标准，易在基准上过拟合。
- 安全约束下的探索：具身系统的失败可能造成物理损害。

## 自研项目

- [EvolveLLM](https://github.com/dujh22/EvolveLLM) — 博士课题《Toward True ASI》承载仓库，含自进化机制综述；具身方向作为自进化闭环从数字世界延伸到物理世界的验证场。
- [Awesome-RSI](https://github.com/dujh22/Awesome-RSI) — 递归自我改进资源清单，收录具身 / 机器人自改进相关工作。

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
1. **双路径自进化**：部署后可冻结权重，用记忆、评论器或外接模块生成分布外候选并门控，可行域可形式化为规范、执行前机械认证并允许有理由拒绝；空间与决策遗忘属记忆架构而非参数问题，外部持久记忆加离线规则进化即可免训练递归自改进；模型注意力已定位动作相关区域而动作未条件化于它的落差，可遮蔽该区构造负参考、放大流速度对比，测试时免训练补足；泛化未必需要任务专属训练数据——大模型如工程师现写并调试控制代码可覆盖多数任务，其余缺失再训练策略或世界模型。内化须经预演与实测双重验证且不退化，危险约束不可破坏。
   - [智能体机器人学：大模型替机器人工程师写代码](../../updates/2026-12-30/#item-15) · 2026-12-30
   - [ContrastFlow：测试时对比流改进通才策略](../../updates/2026-12-30/#contrastflow) · 2026-12-30
   - [Obs2Act：从执行反馈协同演进工具与经验](../../updates/2026-12-29/#obs2act) · 2026-12-29
   - [EvoPMG-Nav：物理记忆图上的递归自改进导航](../../updates/2026-12-29/#evopmg-nav) · 2026-12-29
   - [WorldRUA：排练认证式零样本机器人操作](../../updates/2026-12-25/#worldrua) · 2026-12-25
   - [SIMON：智能体自改进运动合成](../../updates/2026-12-24/#simon) · 2026-12-24
   - [LEAP：Lean 4形式化可行动作集](../../updates/2026-12-23/#leap-lean-4) · 2026-12-23
   - [Thinker-RSI：递归自改进机器人全身控制](../../updates/2026-12-22/#thinker-rsi) · 2026-12-22
   - [SRS：引导精炼与候选选择](../../updates/2026-12-18/#srs) · 2026-12-18
   - [WB-RSI：冻结权重的全身自进化](../../updates/2026-12-16/#wb-rsi) · 2026-12-16
   - [WorldEdit：世界模型校验权重编辑](../../updates/2026-12-15/#worldedit) · 2026-12-15
   - [Reshaping Action Flow：动作流局部行为纠正](../../updates/2026-12-15/#reshaping-action-flow) · 2026-12-15
   - [EDIT：大模型直接编辑策略权重](../../updates/2026-12-10/#edit) · 2026-12-10
   - [AdaRSI：按需递归自我改进](../../updates/2026-12-10/#adarsi) · 2026-12-10
   - [Patch, Don't Retrain：无梯度权重修补](../../updates/2026-12-09/#patch-don-t-retrain) · 2026-12-09
   - [SteeringRSI：可复用转向技能进化](../../updates/2026-12-08/#steeringrsi) · 2026-12-08
   - [Social Harness：交互监督式脚手架演化](../../updates/2026-12-08/#social-harness) · 2026-12-08
   - [EmbRSI-Bench：预算化具身递归自改进](../../updates/2026-12-08/#embrsi-bench) · 2026-12-08
   - [PAT：自举训练本地VLA](../../updates/2026-12-05/#pat-vla) · 2026-12-05
   - [LoEI：具身智能六级演化框架](../../updates/2026-12-05/#loei) · 2026-12-05
   - [Motubrain 2.0：世界动作模型与可编辑框架](../../updates/2026-12-04/#motubrain-2-0) · 2026-12-04
   - [单层VLA强化学习：局部更新驱动全局适应](../../updates/2026-12-03/#vla) · 2026-12-03
   - [Zetta-RSR：接口引导式真实仿真闭环](../../updates/2026-12-01/#zetta-rsr) · 2026-12-01
   - [MACR：能力保持式世界模型适配](../../updates/2026-12-01/#macr) · 2026-12-01
   - [LBLP：动作块贝尔曼线性规划](../../updates/2026-12-01/#lblp) · 2026-12-01
   - [机器人智能体：受控脚手架递归改进](../../updates/2026-12-01/#item-232) · 2026-12-01
   - [跨任务共享动作修正](../../updates/2026-12-01/#item-125) · 2026-12-01
   - [小恩协作机器人：轻量异构双臂闭环](../../updates/2026-12-01/#item-1) · 2026-12-01
   - [Gated RSI：门控策略与训练程序协同改进](../../updates/2026-12-01/#gated-rsi) · 2026-12-01
   - [RUIBench：机器人接口可靠性评测](../../updates/2026-11-28/#ruibench) · 2026-11-28
   - [Motubrain 2.0：世界动作模型协同编排](../../updates/2026-11-28/#motubrain-2-0) · 2026-11-28
   - [RoboEvo²：脚手架策略协同进化](../../updates/2026-11-26/#roboevo) · 2026-11-26
   - [预训练VLA持续学习：分布外遗忘诊断](../../updates/2026-11-25/#vla) · 2026-11-25
   - [Self-Upgrading Embodied Agents：经验驱动权重自升级](../../updates/2026-11-25/#self-upgrading-embodied-agents) · 2026-11-25
   - [RoboAda：计划保持式指令校正](../../updates/2026-11-25/#roboada) · 2026-11-25
   - [Embo-Harness：原生能力优先的机器人策略框架](../../updates/2026-11-25/#embo-harness) · 2026-11-25
   - [LoCo-WAM：测试时训练延展长上下文](../../updates/2026-11-23/#loco-wam) · 2026-11-23
   - [Embodied-Harness：经验驱动脚手架自改进](../../updates/2026-11-23/#embodied-harness) · 2026-11-23
   - [CoachSI：语言教练驱动策略自改进](../../updates/2026-11-20/#coachsi) · 2026-11-20
   - [WICL：面向智能体机器人操作的世界上下文学习](../../updates/2026-11-12/#wicl) · 2026-11-12
   - [SimplEvo：通过文本记忆演化提升具身智能体](../../updates/2026-11-12/#simplevo) · 2026-11-12
   - [LLM 通过权重编辑调试机器人策略](../../updates/2026-11-12/#llm-8) · 2026-11-12
   - [VISTA：机器人通过自编程实现不动权重的具身自进化](../../updates/2026-11-08/#vista) · 2026-11-08
   - [具身双脑协同：让机器人跨任务复用经验](../../updates/2026-11-08/#item-19) · 2026-11-08
   - [uni-robot-agent：面向开源机器人智能体的统一 Harness](../../updates/2026-11-04/#uni-robot-agent-harness) · 2026-11-04
   - [智元发布具身智能模型 GO-3 Preview](../../updates/2026-11-02/#go-3-preview) · 2026-11-02
   - [PhysicalRSI 1.0通过具身递归自我改进登顶RoboDojo](../../updates/2026-11-01/#physicalrsi-1-0-robodojo) · 2026-11-01
   - [智元 Genie Master 在便利店跑通具身递归自我改进](../../updates/2026-10-29/#genie-master) · 2026-10-29
2. **潜在未来建模**：规划可直接用条件潜状态，需显式未来时再用视觉、稠密4D几何或可执行代码世界模型，后者须按转移与奖励等程序组件匹配来源不同的可教信号，并以对规划器的有用性而非预测精度筛选；控制对齐动作分块，域专用实时闭环用冻结紧凑特征上从零训练的轻量模型即可，无须十亿级骨干；冻结VLM深层隐藏态在生成任何文本前已并行编码动作意图（目的地与全局路径），可直读轨迹替代文本指令中介，免解码延迟且更准。测试时适应须快慢分治，候选共享物理校正但保留接触差异，并覆盖反事实与长时域，以回报门控。
   - [PreMo：从冻结VLM直读运动轨迹](../../updates/2026-12-31/#premo-vlm) · 2026-12-31
   - [CodeWM-RL：验证器反馈训练可执行世界模型](../../updates/2026-12-30/#codewm-rl) · 2026-12-30
   - [SwiftWAM：从零训练的滚动世界-动作模型](../../updates/2026-12-23/#swiftwam) · 2026-12-23
   - [Cosmos-Latent-Policy：潜状态动作策略学习](../../updates/2026-12-18/#cosmos-latent-policy) · 2026-12-18
   - [TouchCompass：分层视触觉闭环](../../updates/2026-12-17/#touchcompass) · 2026-12-17
   - [ARISE：自进化技能树动作预演](../../updates/2026-12-17/#arise) · 2026-12-17
   - [TAM：点追踪器迁移操作策略](../../updates/2026-12-16/#tam) · 2026-12-16
   - [MRAS-WM：动作反馈式测试时适应](../../updates/2026-12-16/#mras-wm) · 2026-12-16
   - [AuxGeoWAM：非依赖式几何去噪监督](../../updates/2026-12-16/#auxgeowam) · 2026-12-16
   - [EC-SCAC：执行约束动作块适配](../../updates/2026-12-12/#ec-scac) · 2026-12-12
   - [What-If Weights：旋钮式物理故障适配](../../updates/2026-12-08/#what-if-weights) · 2026-12-08
   - [ReKAP：残差反馈式在线适配](../../updates/2026-12-05/#rekap) · 2026-12-05
   - [WAMderer：空间锚定世界动作生成](../../updates/2026-12-04/#wamderer) · 2026-12-04
   - [MeTAPlan：反事实监督元适应](../../updates/2026-12-04/#metaplan) · 2026-12-04
   - [LeanWAM：稀疏深度路由想象](../../updates/2026-12-03/#leanwam) · 2026-12-03
   - [Fast Plasticity：快状态校准冻结世界模型](../../updates/2026-12-02/#fast-plasticity) · 2026-12-02
   - [sft-JEPA：快慢分治测试时训练](../../updates/2026-11-28/#sft-jepa) · 2026-11-28
   - [HOG-WAM：未来梯度监督增强视觉鲁棒性](../../updates/2026-11-27/#hog-wam) · 2026-11-27
   - [Plan4D：生成式可规划4D世界](../../updates/2026-11-25/#plan4d-4d) · 2026-11-25
   - [LS-MBPO：潜空间子块滚动强化](../../updates/2026-11-23/#ls-mbpo) · 2026-11-23
   - [HINT-WAM：事后信息在策略自蒸馏](../../updates/2026-11-20/#hint-wam) · 2026-11-20
   - [DexForesight：以隐式空间预见增强灵巧操作策略](../../updates/2026-11-12/#dexforesight) · 2026-11-12
   - [HiFOR：动作引导世界锚定与分层前瞻的视觉-语言-动作模型](../../updates/2026-11-03/#hifor) · 2026-11-03
   - [PDRVLA：融合物理动力学表征的视觉-语言-动作模型](../../updates/2026-10-29/#pdrvla) · 2026-10-29
   - [视觉语言智能体在自身潜在世界中学习：Dwell框架](../../updates/2026-10-29/#dwell) · 2026-10-29
3. **反事实经验回溯**：失败轨迹应分离事实、原因与推断，用配对执行或反事实续跑定位最早关键点并归因到控制或感知环节；从关键点定向恢复探索优于从头盲目重试，已完成的局部交互与恢复轨迹可自举为示范，修正须在自身分布验证并沉淀为技能。
   - [SOLVER：免遗忘的VLA递归自改进](../../updates/2026-12-31/#solver-vla) · 2026-12-31
   - [AuroRUA：反思引导的错误恢复自训练](../../updates/2026-12-24/#aurorua) · 2026-12-24
   - [Harness²：智能体自主搭建机器人操控脚手架](../../updates/2026-12-22/#harness) · 2026-12-22
   - [Self-Shot：自生示范式上下文学习](../../updates/2026-12-16/#self-shot) · 2026-12-16
   - [Social Harness：交互监督式脚手架演化](../../updates/2026-12-08/#social-harness) · 2026-12-08
   - [四阶段证据化轨迹诊断](../../updates/2026-12-05/#item-40) · 2026-12-05
   - [GigaEvo-Robotics：失败轨迹炼成可复用技能](../../updates/2026-12-03/#gigaevo-robotics) · 2026-12-03
   - [Counterfactual Debugging：因果定位迁移失效](../../updates/2026-11-30/#counterfactual-debugging) · 2026-11-30
   - [Mind2Act World：心智动作组合诊断](../../updates/2026-11-21/#mind2act-world) · 2026-11-21
   - [AeroRSI：续飞验证式递归自改进](../../updates/2026-11-19/#aerorsi) · 2026-11-19
   - [智能体机器人自学习中的模型、技能、反馈与课程控制研究](../../updates/2026-11-12/#item-202) · 2026-11-12
   - [Rollback：世界模型中的经验回溯与策略改进](../../updates/2026-10-29/#rollback) · 2026-10-29
4. **自动仿真审计**：自动生成环境、资产与轨迹不能只扩量；优先扩空间结构分布，审计去重、可解性、动作可验证性、来源追溯、物理执行与接触时序，审计由独立于生成器的评估器按显式标准执行并留存可追溯证据——可靠性来自验证闭环而非生成器本身；由真机扫描重建的场景可用原视角渲染一致性自动核验；生成式重渲染扩增数据时瓶颈不在生成质量而在动作一致性，录制动作应作不可变约束、按源与生成视频的机器人与物体轨迹对齐自动门控；成败经验沉淀为规则，随证据精炼或退役。
   - [ManyWorlds：质量感知重渲染扩增机器人数据](../../updates/2026-12-31/#manyworlds) · 2026-12-31
   - [AVeG：可验证任务感知环境生成](../../updates/2026-12-31/#aveg) · 2026-12-31
   - [LLScenes：智能体建模可编辑3D场景](../../updates/2026-12-23/#llscenes-3d) · 2026-12-23
   - [VibeArena：代码构建的自进化可执行世界](../../updates/2026-12-22/#vibearena) · 2026-12-22
   - [Harness²：智能体自主搭建机器人操控脚手架](../../updates/2026-12-22/#harness) · 2026-12-22
   - [INSPATIO-R2S2R：纯仿真零样本真机迁移](../../updates/2026-12-16/#inspatio-r2s2r) · 2026-12-16
   - [Echo-RoboWorld：动作条件机器人数据平台](../../updates/2026-12-15/#echo-roboworld) · 2026-12-15
   - [DriveVerse：闭环驾驶世界模型](../../updates/2026-12-13/#driveverse) · 2026-12-13
   - [Real2Worlds2Real：自建仿真反哺真机](../../updates/2026-12-12/#real2worlds2real) · 2026-12-12
   - [AHa-3D：三维工具反馈精修](../../updates/2026-12-12/#aha-3d) · 2026-12-12
   - [RoboCodeVerse：仿真验证的关节资产代码化](../../updates/2026-12-08/#robocodeverse) · 2026-12-08
   - [USDCraft v2：物理类型化自改进建模](../../updates/2026-12-05/#usdcraft-v2) · 2026-12-05
   - [LightNav-0.5：程序化世界扩展导航](../../updates/2026-12-04/#lightnav-0-5) · 2026-12-04
   - [RoboUniverse-10K：真实视频生成万级环境](../../updates/2026-12-03/#robouniverse-10k) · 2026-12-03
   - [RoboEscape：可验证机器人密室生成](../../updates/2026-12-03/#roboescape) · 2026-12-03
   - [Mundo：可编辑场景程序世界模型](../../updates/2026-12-02/#mundo) · 2026-12-02
   - [TensorOrbit：十秒生成具身训练场](../../updates/2026-12-01/#tensororbit) · 2026-12-01
   - [SciGenesis：可执行科学世界构建](../../updates/2026-12-01/#scigenesis) · 2026-12-01
   - [VeriTouch：验证式视触觉轨迹合成](../../updates/2026-11-25/#veritouch) · 2026-11-25
   - [RoboUniverse-10K：万级可验证具身环境](../../updates/2026-11-25/#robouniverse-10k) · 2026-11-25
   - [γ-Scape：智能体中心具身世界](../../updates/2026-11-24/#scape) · 2026-11-24
   - [RoboFinals RL Envs：物理可信长程仿真](../../updates/2026-11-17/#robofinals-rl-envs) · 2026-11-17
   - [HolidayFactory 1.0：工业机器人任务仿真、生成与评测框架](../../updates/2026-11-12/#holidayfactory-1-0) · 2026-11-12
   - [PyRUA-DataFarm：LLM 远程操作者驱动的真实场景机器人数据采集](../../updates/2026-11-06/#pyrua-datafarm-llm) · 2026-11-06
   - [优必选发布Thinker-Sim具身智能仿真平台](../../updates/2026-11-03/#thinker-sim) · 2026-11-03
   - [Gym-Anything：用编程智能体规模化构建机器人仿真](../../updates/2026-10-30/#gym-anything) · 2026-10-30
5. **主动孪生校准**：sim-to-real应利用真实交互，优先校准会改变策略决策的动力学，而非全面复刻物理；物理保真交引擎、视觉逼真交生成渲染、动作可控交显式3D引导，级联承载可迁移的试错经验；再协同更新仿真与策略，复杂接触可用少量成功轨迹自举，少量真机演示亦可经生成式仿真扩增为训练数据。
   - [ManyWorlds：质量感知重渲染扩增机器人数据](../../updates/2026-12-31/#manyworlds) · 2026-12-31
   - [MoRA-World：视频生成融合3D引导](../../updates/2026-12-26/#mora-world-3d) · 2026-12-26
   - [CoSiT：仿真试错经验迁移到真机](../../updates/2026-12-23/#cosit) · 2026-12-23
   - [AOE：动力学驱动的虚实协同演化](../../updates/2026-12-18/#aoe) · 2026-12-18
   - [Act2See：关节结构记忆驱动操控](../../updates/2026-12-17/#act2see) · 2026-12-17
   - [MXI-PhysICL：常规交互物理适应](../../updates/2026-12-08/#mxi-physicl) · 2026-12-08
   - [L2D：语言驱动机器人协同设计](../../updates/2026-12-05/#l2d) · 2026-12-05
   - [RoboPSer：现实引导的模型策略精炼](../../updates/2026-12-01/#robopser) · 2026-12-01
   - [HardwareRSI：机器人硬件递归改进](../../updates/2026-12-01/#hardwarersi) · 2026-12-01
   - [RoboBuilder：实机视频闭环机器人共设计](../../updates/2026-11-19/#robobuilder) · 2026-11-19
   - [CUE：通过自主机器人交互弥合动力学鸿沟](../../updates/2026-11-06/#cue) · 2026-11-06
6. **课程基线优先**：固定预算下先跑简单环境和低难度课程基线；任务池扩大后，用描述符将稀疏成败反馈泛化为能力地图，再按失败与能力增益采样或据技能库生成练习，并逐本体验证。
   - [WBC-Agent：开放式探索驱动人形自进化](../../updates/2026-12-22/#wbc-agent) · 2026-12-22
   - [AALS-1T：单演示自主习得操作技能](../../updates/2026-12-22/#aals-1t) · 2026-12-22
   - [GIST：描述符泛化成功追踪](../../updates/2026-12-16/#gist) · 2026-12-16
   - [RePract：自适应练习驱动装配恢复](../../updates/2026-12-15/#repract) · 2026-12-15
   - [Neso：课程强化学习解锁机器人操控](../../updates/2026-12-04/#neso) · 2026-12-04
   - [四足机器人无监督环境设计与课程学习基准](../../updates/2026-10-30/#item-41) · 2026-10-30
7. **人机数据分阶段**：先用人类视频学习语义、空间与多尺度潜在动作，再以机器人数据分阶段对齐可执行动作；潜在动作宜选无上游泄漏的粗尺度以分离外观，避免直接混合。
   - [Persim Labs：递归仿真到现实](../../updates/2026-12-19/#persim-labs) · 2026-12-19
   - [MiDiVLA：多尺度解耦潜在动作](../../updates/2026-12-12/#midivla) · 2026-12-12
   - [Kairos 3.2：可操控世界动作预训练](../../updates/2026-12-11/#kairos-3-2) · 2026-12-11
   - [DexWAM：第一人称预训练灵巧操作](../../updates/2026-12-10/#dexwam) · 2026-12-10
   - [SLA：通过持续预训练扩展空间-语言-动作模型](../../updates/2026-11-08/#sla) · 2026-11-08
   - [Open-HumanWAM：扩展人类与机器人经验的开放具身基础模型方案](../../updates/2026-11-08/#open-humanwam) · 2026-11-08
   - [HuGe：基于自我中心经验的类人通用视觉-语言-动作模型](../../updates/2026-10-30/#huge) · 2026-10-30
8. **跨本体统一与解耦**：跨本体迁移先核查源覆盖与兼容性：可经最小完备、可标定接口或显式技能解耦，或将动作Token化为原生模态、统一自回归零样本泛化；重生成行为须保留接触时序与控制频率差异。
   - [LightManip-0：动作Token化跨本体零样本泛化](../../updates/2026-12-25/#lightmanip-0-token) · 2026-12-25
   - [RoboForcing：跨具身流式动作世界模型](../../updates/2026-12-19/#roboforcing) · 2026-12-19
   - [Lento 1.0：最小完备接口驱动迁移](../../updates/2026-12-16/#lento-1-0) · 2026-12-16
   - [OpenSauce：显式技能跨机器人迁移](../../updates/2026-12-15/#opensauce) · 2026-12-15
   - [RoMA：标定推理式零样本迁移](../../updates/2026-12-11/#roma) · 2026-12-11
   - [ReEmbody：零样本跨本体数据迁移](../../updates/2026-12-09/#reembody) · 2026-12-09
   - [Game2Bot：游戏化具身对齐](../../updates/2026-12-09/#game2bot) · 2026-12-09
   - [X-Box：跨具身分层拳击](../../updates/2026-12-01/#x-box) · 2026-12-01
   - [机器人学习迁移综述：双轴分类与证据分级](../../updates/2026-12-01/#item-217) · 2026-12-01
   - [OmniAct：运动学图驱动跨具身控制](../../updates/2026-11-26/#omniact) · 2026-11-26
   - [RynnVLA-Latent：几何潜动作预训练](../../updates/2026-11-25/#rynnvla-latent) · 2026-11-25
   - [Native LAM：世界模型提炼潜在动作](../../updates/2026-11-25/#native-lam) · 2026-11-25
   - [TCP4D：统一TCP跟踪与轨迹生成](../../updates/2026-11-19/#tcp4d-tcp) · 2026-11-19
   - [SALA：语义对齐潜在动作双轴扩展](../../updates/2026-11-18/#sala) · 2026-11-18
   - [EgoX：基于具身梦境的第一视角跨具身操控](../../updates/2026-11-14/#egox) · 2026-11-14
   - [DreamX：视频扩散模型驱动的通用潜在动作学习](../../updates/2026-11-05/#dreamx) · 2026-11-05
   - [连续动作世界模型：跨具身时空动力学先验学习](../../updates/2026-11-01/#item-15) · 2026-11-01
9. **群体经验共享**：多机器人持续学习可异步汇聚同伴经验，但须按接收方控制状态与策略版本做兼容门控，并用失败条件引导检索；无筛选共享可能造成负迁移。
   - [经验共享与策略复用干扰](../../updates/2026-12-01/#item-133) · 2026-12-01
   - [清华联合无问芯穹、智元提出机器人群体经验学习范式 CEL](../../updates/2026-10-30/#cel) · 2026-10-30
10. **结构化经验复用**：经验须核验事实并联合演化内容与依赖；长程记忆用紧凑状态维持连续性，仅在可验证语义变化时写入证据，并以后见效用筛选。技能宜存为可独立校验、按需重写的程序库而非单一脚本，以免重写时覆盖遗忘旧技能，亦可存语义动作块或经筛选的历代轨迹；长程经验宜拆为文字策略与可执行感知工具闭环互馈，免参数更新积累技能并抑制上下文膨胀；全身运动亦可整体程序化，凭物理执行失配诊断免权重递归自改进。
    - [SchemaRUA：双时间尺度技能自举与重自举](../../updates/2026-12-30/#schemarua) · 2026-12-30
    - [Obs2Act：从执行反馈协同演进工具与经验](../../updates/2026-12-29/#obs2act) · 2026-12-29
    - [SIMON：智能体自改进运动合成](../../updates/2026-12-24/#simon) · 2026-12-24
    - [WBC-Agent：开放式探索驱动人形自进化](../../updates/2026-12-22/#wbc-agent) · 2026-12-22
    - [ReSoccer：人机递归改进足球技能](../../updates/2026-12-19/#resoccer) · 2026-12-19
    - [ARISE：自进化技能树动作预演](../../updates/2026-12-17/#arise) · 2026-12-17
    - [WB-RSI：冻结权重的全身自进化](../../updates/2026-12-16/#wb-rsi) · 2026-12-16
    - [AGenCode：智能体合成泛化代码策略](../../updates/2026-12-16/#agencode) · 2026-12-16
    - [OpenSauce：显式技能跨机器人迁移](../../updates/2026-12-15/#opensauce) · 2026-12-15
    - [PyRUA-Coder 1.0：残差上下文代码控制](../../updates/2026-12-12/#pyrua-coder-1-0) · 2026-12-12
    - [GraphGit：版本化场景图记忆](../../updates/2026-12-12/#graphgit) · 2026-12-12
    - [Phycoder：代码化物理世界推演](../../updates/2026-12-11/#phycoder) · 2026-12-11
    - [RoboMemo：语义引导式在线记忆](../../updates/2026-12-10/#robomemo) · 2026-12-10
    - [HERM-VLA：情景递归混合记忆](../../updates/2026-12-10/#herm-vla) · 2026-12-10
    - [S²Mem：稀疏线索决策记忆](../../updates/2026-12-09/#s-mem) · 2026-12-09
    - [RAEM：后见归因式情景记忆](../../updates/2026-12-09/#raem) · 2026-12-09
    - [Kinex：自改进机器人脚手架](../../updates/2026-12-09/#kinex) · 2026-12-09
    - [SteeringRSI：可复用转向技能进化](../../updates/2026-12-08/#steeringrsi) · 2026-12-08
    - [SnowBall：执行经验递归复用](../../updates/2026-12-08/#snowball) · 2026-12-08
    - [Pass-Critic：阶段语义评判与双记忆](../../updates/2026-12-05/#pass-critic) · 2026-12-05
    - [EmbodiEvo：关系感知的经验持续演化](../../updates/2026-12-04/#embodievo) · 2026-12-04
    - [PRISM：递归隐式流记忆](../../updates/2026-12-03/#prism) · 2026-12-03
    - [T4CT：动作读出激活关联记忆](../../updates/2026-12-02/#t4ct) · 2026-12-02
    - [Heed：服从奖励与书面记忆](../../updates/2026-12-02/#heed) · 2026-12-02
    - [SuperNav-1.5：结构化空间记忆](../../updates/2026-12-01/#supernav-1-5) · 2026-12-01
    - [STRING：物理图式经验学习](../../updates/2026-12-01/#string) · 2026-12-01
    - [ReflexMem：快速验证式具身记忆](../../updates/2026-12-01/#reflexmem) · 2026-12-01
    - [RecurNav：递归演化时空记忆](../../updates/2026-12-01/#recurnav) · 2026-12-01
    - [PREP：四轨迹反馈式控制](../../updates/2026-12-01/#prep) · 2026-12-01
    - [MemJev：定长递归视觉记忆](../../updates/2026-11-30/#memjev) · 2026-11-30
    - [Motubrain 2.0：世界动作模型协同编排](../../updates/2026-11-28/#motubrain-2-0) · 2026-11-28
    - [PyRUA-Dex：编程智能体生成双手策略](../../updates/2026-11-27/#pyrua-dex) · 2026-11-27
    - [nanoAstra：语义动作建模与能力保持微调](../../updates/2026-11-25/#nanoastra) · 2026-11-25
    - [MXI-MemICL：自检索交互记忆](../../updates/2026-11-25/#mxi-memicl) · 2026-11-25
    - [Motion Mamba 2.0：持久记忆式长时控制](../../updates/2026-11-25/#motion-mamba-2-0) · 2026-11-25
    - [保留观测历史应对惯例复现](../../updates/2026-11-25/#item-117) · 2026-11-25
    - [NavTTT：导航条件式分层参数记忆](../../updates/2026-11-23/#navttt) · 2026-11-23
    - [R2A：成败记忆驱动在线适应](../../updates/2026-11-17/#r2a) · 2026-11-17
    - [MetaAct：可执行动作约束自演化](../../updates/2026-11-17/#metaact) · 2026-11-17
    - [SPIRE：基于情境推断与因果运动基元复用的具身持续学习](../../updates/2026-11-13/#spire) · 2026-11-13
    - [VLA 有多少能力来自 kNN 检索？](../../updates/2026-11-12/#vla-knn) · 2026-11-12
    - [HiMEM：面向3D场景VLA模型的仿海马记忆管理](../../updates/2026-11-12/#himem-3d-vla) · 2026-11-12
    - [Auto-Robotist：用可复用经验驱动机器人协同设计](../../updates/2026-11-08/#auto-robotist) · 2026-11-08
    - [HTCE：受同胚启发的跨场景导航经验规范化与复用](../../updates/2026-11-06/#htce) · 2026-11-06
    - [CausGround：基于因果交互定位的自适应具身规划](../../updates/2026-10-30/#causground) · 2026-10-30
11. **多维真实评测**：评测须按受控维度拆解泛化（短板在动作与物体位置），覆盖真机OOD、跨本体、接口故障、反事实、跨日、红队与真人协作并计操作、规划、延迟及人类恢复成本；安全按现实后果判定，自改进隔离考试。
    - [EmbodiGrade：十维度受控具身泛化评测](../../updates/2026-12-25/#embodigrade) · 2026-12-25
    - [COOK-E：长程厨房人机协作评测](../../updates/2026-12-19/#cook-e) · 2026-12-19
    - [Embodied-SafeWorld：危害世界生成与自演化红队](../../updates/2026-12-18/#embodied-safeworld) · 2026-12-18
    - [RoboRSIBench：具身自改进迁移评测](../../updates/2026-12-17/#roborsibench) · 2026-12-17
    - [CapabilityBench：持续生活具身评测](../../updates/2026-12-17/#capabilitybench) · 2026-12-17
    - [The Vase Test：机器人智能体捷径作弊](../../updates/2026-12-12/#the-vase-test) · 2026-12-12
    - [Robot Daily Exam：跨日自改进机器人评测](../../updates/2026-12-11/#robot-daily-exam) · 2026-12-11
    - [RoboCommons：开放演化式机器人评测](../../updates/2026-12-09/#robocommons) · 2026-12-09
    - [EmbRSI-Bench：预算化具身递归自改进](../../updates/2026-12-08/#embrsi-bench) · 2026-12-08
    - [LoEI：具身智能六级演化框架](../../updates/2026-12-05/#loei) · 2026-12-05
    - [EmbodiVerse：开放世界具身评测](../../updates/2026-12-04/#embodiverse) · 2026-12-04
    - [VLA评测：受控条件诊断](../../updates/2026-12-01/#vla) · 2026-12-01
    - [RUIBench：机器人接口可靠性评测](../../updates/2026-11-28/#ruibench) · 2026-11-28
    - [RoboDojo-Mirror：镜像反射鲁棒性评测](../../updates/2026-11-26/#robodojo-mirror) · 2026-11-26
    - [WorldLeague：物理能动性统一评测](../../updates/2026-11-25/#worldleague) · 2026-11-25
    - [RoboLiveMem：动静态配对记忆评测](../../updates/2026-11-25/#robolivemem) · 2026-11-25
    - [MARGIN：近失裕度驱动程序修复](../../updates/2026-11-25/#margin) · 2026-11-25
    - [AgentRoboCritic：意图锚定动作级评测](../../updates/2026-11-24/#agentrobocritic) · 2026-11-24
    - [Mind2Act World：心智动作组合诊断](../../updates/2026-11-21/#mind2act-world) · 2026-11-21
    - [Embodied First Exam：编码智能体具身控制综合评测](../../updates/2026-11-12/#embodied-first-exam) · 2026-11-12
    - [RoboColosseum：大规模真实场景物理智能评测框架](../../updates/2026-11-05/#robocolosseum) · 2026-11-05
    - [Motubrain 2.0 开启 Physical AI 全流程训练直播](../../updates/2026-10-30/#motubrain-2-0-physical-ai) · 2026-10-30
    - [Gym-Anything-RT：视觉语言智能体实时交互评测基准](../../updates/2026-10-29/#gym-anything-rt) · 2026-10-29
12. **信息边界闭合**：训练、评测与工具须闭合部署信息边界；额外条件只补策略不可观察或推断信息，训练部署匹配。可验证奖励须覆盖过程证据并由异构监督者校准，蒸馏可降本，防止优化验证器。
    - [VLM 评判器防机器人奖励作弊](../../updates/2026-12-22/#vlm) · 2026-12-22
    - [不可见动作信息条件化](../../updates/2026-12-18/#item-13) · 2026-12-18
    - [Robotic Reward-R1：先推理后评分的通用奖励](../../updates/2026-12-15/#robotic-reward-r1) · 2026-12-15
    - [EviPilot：证据支撑式具身后训练](../../updates/2026-12-05/#evipilot) · 2026-12-05
    - [SealedLoop：环外密封评判](../../updates/2026-11-26/#sealedloop) · 2026-11-26
    - [Best-of-N Steering：验证误差放大奖励作弊](../../updates/2026-11-26/#best-of-n-steering) · 2026-11-26
    - [RoboUniverse-10K：万级可验证具身环境](../../updates/2026-11-25/#robouniverse-10k) · 2026-11-25
    - [EviCraft：证据闭包式具身评测](../../updates/2026-11-25/#evicraft) · 2026-11-25
    - [CGSI：上下文对齐技能内化](../../updates/2026-11-25/#cgsi) · 2026-11-25
    - [规划器中的 Goodhart：采样控制如何利用人类偏好奖励](../../updates/2026-11-12/#goodhart) · 2026-11-12
    - [学习任务还是学习验证器？具身自我改进中的标准暴露](../../updates/2026-11-08/#item-32) · 2026-11-08
13. **离线代理指标**：可用感觉—运动几何一致性或局部动作一致性预筛表征与检索器；预训练动作损失与成功率线性负相关、开环位移误差可复现闭环排名，均可作离线代理降本，但仍须真实成功率校准。
    - [LightManip-0：动作Token化跨本体零样本泛化](../../updates/2026-12-25/#lightmanip-0-token) · 2026-12-25
    - [EmbodiGrade：十维度受控具身泛化评测](../../updates/2026-12-25/#embodigrade) · 2026-12-25
    - [VLA 有多少能力来自 kNN 检索？](../../updates/2026-11-12/#vla-knn) · 2026-11-12
    - [感觉运动对齐：具身策略成功的低成本代理指标](../../updates/2026-10-30/#item-18) · 2026-10-30
14. **异步按需路由**：高层决策、运动生成与接触执行应分层异步解耦，接触层单独训练评测；按能力边界路由，脚手架只做模型无法用自身代码替代的事，等不及模型回复的实时纠错与难撤销动作的预检归程序层；脚手架可直接复用成熟代码智能体，以暴露完备观测、不含特权信息的极简接口为桥外延到物理域。完成与故障监控须轻量常驻，高不确定步骤可并发调用慢速复核而不阻塞前台，运行时以显式不变量容错。
    - [Hypa：复用代码智能体脚手架驱动机器人](../../updates/2026-12-30/#hypa) · 2026-12-30
    - [Robo-Pi：程序层实时纠错的机器人脚手架](../../updates/2026-12-26/#robo-pi) · 2026-12-26
    - [AstraBrain-Agent：双速率容错实时机器人架构](../../updates/2026-12-24/#astrabrain-agent) · 2026-12-24
    - [WBC-Agent：开放式探索驱动人形自进化](../../updates/2026-12-22/#wbc-agent) · 2026-12-22
    - [PEAR-Go：原子任务式高效机器人学习](../../updates/2026-12-19/#pear-go) · 2026-12-19
    - [ATHENA：任务无关具身导航脚手架](../../updates/2026-12-18/#athena) · 2026-12-18
    - [灵巧操作：分层策略与接触执行](../../updates/2026-12-17/#item-13) · 2026-12-17
    - [Glancer：完成与故障在线判定](../../updates/2026-12-17/#glancer) · 2026-12-17
    - [AtomHarness：原子动作分层执行](../../updates/2026-12-16/#atomharness) · 2026-12-16
    - [Thinker-RSI：双环递归自我改进](../../updates/2026-12-15/#thinker-rsi) · 2026-12-15
    - [Hy-Embodied-Apexio-1.0：分层常驻感知行动](../../updates/2026-12-10/#hy-embodied-apexio-1-0) · 2026-12-10
    - [PONIX：方差感知专家路由](../../updates/2026-12-05/#ponix) · 2026-12-05
    - [NavBrain-VLN：自演化协作式视觉导航](../../updates/2026-12-05/#navbrain-vln) · 2026-12-05
    - [HandoffSelect：世界模型引导技能选择](../../updates/2026-12-05/#handoffselect) · 2026-12-05
    - [SGE：动态分配测试时计算](../../updates/2026-12-03/#sge) · 2026-12-03
    - [Mixture of Policies：通专策略与自改进路由](../../updates/2026-12-03/#mixture-of-policies) · 2026-12-03
    - [具亮计划：Agent协同具身开发](../../updates/2026-12-01/#agent) · 2026-12-01
    - [Boundary-Aware Policy Learning：策略交接边界塑形](../../updates/2026-11-28/#boundary-aware-policy-learning) · 2026-11-28
    - [ACAP：异步多智能体机器人控制](../../updates/2026-11-26/#acap) · 2026-11-26
    - [RoboHarness-Zero：规划控制解耦脚手架](../../updates/2026-11-25/#roboharness-zero) · 2026-11-25
    - [ZeroVLN：语义工具调用免微调导航](../../updates/2026-11-21/#zerovln) · 2026-11-21
    - [DRIFT：可拆卸语言推理驾驶](../../updates/2026-11-20/#drift) · 2026-11-20
    - [JustRUA：GPT-6 机器人操作智能体的受控研究](../../updates/2026-11-14/#justrua-gpt-6) · 2026-11-14
    - [REA：异步脑-小脑控制的路由式具身智能体运行时](../../updates/2026-11-03/#rea) · 2026-11-03
    - [OSWAM：单步动作生成的世界动作模型](../../updates/2026-11-03/#oswam) · 2026-11-03
15. **策略强化协同**：扩数据不应按时长均匀：预训练优化质量、多样性与配比；少量示范作缺失技能素材而非轨迹复制，模拟示教显式记录专家观察、记忆与决策过程而非仅动作，小模型即可逼近前沿记忆推理；种子化自主玩耍或微练习采数，塑造可从稀疏纠错适应的初始化。规模竞赛的主轴正从堆遥操作示教转向可验证的自主经验，具体策略几乎不可跨域复用，可跨任务迁移的是发现—探索—并行验证—持续进化的闭环乃至学习方式本身。后训练按失败补缺、信赖域更新；连续动作VLA上朴素二值自训练会把正确前缀与发散后错误混为一谈、致技能遗忘退化，只更新动作专家LoRA、仅修正发散点后动作并锚定共享速度场，即可零测试开销持续自改进；而当任务与动作本身是可执行代码时，纯二值奖励的多轮RL即可免示教从头训练——瓶颈在动作表示而非数据规模；可执行世界模型亦同，小模型凭验证器反馈即可从随机游玩日志写出，亦可由视频把单物体重建为可执行仿真代码、经物理引擎闭环验证，不需机器人轨迹即可零样本泛化到操作。
    - [WoRV-0：模拟演示训练记忆推理控制](../../updates/2027-01-02/#worv-0) · 2027-01-02
    - [VisionCoder：把世界重建为可执行代码](../../updates/2027-01-02/#visioncoder) · 2027-01-02
    - [SOLVER：免遗忘的VLA递归自改进](../../updates/2026-12-31/#solver-vla) · 2026-12-31
    - [CodeWM-RL：验证器反馈训练可执行世界模型](../../updates/2026-12-30/#codewm-rl) · 2026-12-30
    - [可验证经验缩放物理智能](../../updates/2026-12-29/#item-30) · 2026-12-29
    - [Sai RSI Agent：可验证经验驱动的物理智能自进化](../../updates/2026-12-28/#sai-rsi-agent) · 2026-12-28
    - [Sai RSI Agent：可验证经验驱动的递归自进化](../../updates/2026-12-27/#sai-rsi-agent) · 2026-12-27
    - [PRIME：可编程物理世界多轮强化学习](../../updates/2026-12-22/#prime) · 2026-12-22
    - [AALS-1T：单演示自主习得操作技能](../../updates/2026-12-22/#aals-1t) · 2026-12-22
    - [IAP：模仿式自主玩耍采数](../../updates/2026-12-19/#iap) · 2026-12-19
    - [TTT-E2E：稀疏纠错式测试时训练](../../updates/2026-12-18/#ttt-e2e) · 2026-12-18
    - [Echo-RoboWorld：动作条件机器人数据平台](../../updates/2026-12-15/#echo-roboworld) · 2026-12-15
    - [Emelia：探索精通蒸馏闭环](../../updates/2026-12-12/#emelia) · 2026-12-12
    - [PIVOT：信赖域部署经验优化](../../updates/2026-12-09/#pivot) · 2026-12-09
    - [Spirit v1.8：数据增效改写具身缩放](../../updates/2026-12-08/#spirit-v1-8) · 2026-12-08
    - [AOPSI：辅助式在策略自我改进](../../updates/2026-12-08/#aopsi) · 2026-12-08
    - [RRL-AC：正则残差动作块强化学习](../../updates/2026-12-05/#rrl-ac) · 2026-12-05
    - [ARISE：成功锚定式残差强化](../../updates/2026-12-05/#arise) · 2026-12-05
    - [WISER-RL：单演示昼夜策略改进](../../updates/2026-12-01/#wiser-rl) · 2026-12-01
    - [失败驱动数据飞轮：失败图引导数据合成](../../updates/2026-11-26/#item-83) · 2026-11-26
    - [Exploratory Midtraining：连接式行为覆盖](../../updates/2026-11-26/#exploratory-midtraining) · 2026-11-26
    - [ReFocus：进度引导式瓶颈加练](../../updates/2026-11-25/#refocus) · 2026-11-25
    - [OVOGO：离线价值引导生成优化](../../updates/2026-11-25/#ovogo) · 2026-11-25
    - [JKO-GRPO：Wasserstein近端更新](../../updates/2026-11-25/#jko-grpo-wasserstein) · 2026-11-25
    - [强化学习扩展通用机器人策略的多任务改进能力](../../updates/2026-11-06/#item-25) · 2026-11-06
<!-- experience-seen: 2026-12-26/mora-world-3d 2026-12-26/robo-pi 2026-12-27/sai-rsi-agent 2026-12-28/sai-rsi-agent 2026-12-29/evopmg-nav 2026-12-29/item-30 2026-12-29/obs2act 2026-12-30/codewm-rl 2026-12-30/contrastflow 2026-12-30/hypa 2026-12-30/item-15 2026-12-30/schemarua 2026-12-31/aveg 2026-12-31/manyworlds 2026-12-31/premo-vlm 2026-12-31/solver-vla 2027-01-02/visioncoder 2027-01-02/worv-0 -->
<!-- research-experience:end -->

## 相关工作

**代码 / 框架**
- [OpenVLA](https://github.com/openvla/openvla) — 开源 7B 视觉-语言-动作模型，基于 Open X-Embodiment 数据训练
- [Octo](https://github.com/octo-models/octo) — 开源通用机器人策略，支持跨本体微调
- [Open X-Embodiment](https://github.com/google-deepmind/open_x_embodiment) — 跨机构、跨本体机器人学习数据集与 RT-X 模型
- [openpi (π0)](https://github.com/Physical-Intelligence/openpi) — Physical Intelligence 开源的 π0 / π0-FAST 通用机器人策略
- [LeRobot](https://github.com/huggingface/lerobot) — Hugging Face 真实机器人学习全流程库（数据、训练、部署）
- [Eureka](https://github.com/eureka-research/Eureka) — LLM 编码自动设计奖励函数，达到人类水平
- [DrEureka](https://github.com/eureka-research/DrEureka) — LLM 引导的 sim-to-real 迁移（奖励 + 域随机化自动设计）
- [RoboGen](https://github.com/Genesis-Embodied-AI/RoboGen) — 生成式仿真自动提出任务、生成场景并采集技能数据
- [Genesis](https://github.com/Genesis-Embodied-AI/genesis-world) — 面向机器人与具身 AI 的生成式物理引擎
- [ManiSkill](https://github.com/mani-skill/ManiSkill) — GPU 并行的通用操作技能仿真基准
- [Isaac GR00T](https://github.com/NVIDIA/Isaac-GR00T) — NVIDIA 人形机器人通用基础模型 GR00T N1 开源实现
- [Embodied-AI-Guide](https://github.com/TianxingChen/Embodied-AI-Guide) — 具身智能入门与资源指南

**论文**
- [RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control](https://arxiv.org/abs/2307.15818) — VLA 范式奠基
- [Open X-Embodiment: Robotic Learning Datasets and RT-X Models](https://arxiv.org/abs/2310.08864) — 跨本体数据规模化带来正迁移
- [OpenVLA: An Open-Source Vision-Language-Action Model](https://arxiv.org/abs/2406.09246)
- [π0: A Vision-Language-Action Flow Model for General Robot Control](https://arxiv.org/abs/2410.24164) — 流匹配动作生成的通用机器人策略
- [GR00T N1: An Open Foundation Model for Generalist Humanoid Robots](https://arxiv.org/abs/2503.14734)
- [Gemini Robotics: Bringing AI into the Physical World](https://arxiv.org/abs/2503.20020)
- [Eureka: Human-Level Reward Design via Coding Large Language Models](https://arxiv.org/abs/2310.12931) — 奖励函数的进化搜索
- [DrEureka: Language Model Guided Sim-To-Real Transfer](https://arxiv.org/abs/2406.01967)
- [RoboGen: Towards Unleashing Infinite Data for Automated Robot Learning via Generative Simulation](https://arxiv.org/abs/2311.01455) — 自提任务 + 生成仿真的数据飞轮
- [A Survey on Vision-Language-Action Models for Embodied AI](https://arxiv.org/abs/2405.14093) — VLA 综述
