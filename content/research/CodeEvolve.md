+++
title = 'CodeEvolve'
proposer = '杜晋华'
since = '2026-10-18'
date = 2026-10-18T00:00:00+08:00
draft = false
toc = true
+++

# CodeEvolve

> 研究方向：**代码自进化**——以代码为载体的自进化：进化式程序搜索与算法发现、自改进编码 Agent、以及软件工程 Agent 的自训练闭环。

## 研究范畴

代码自进化（code self-evolution）把"代码"同时视为自进化的对象与手段：一方面，LLM 驱动的进化式程序搜索（FunSearch、AlphaEvolve、ShinkaEvolve、OpenEvolve、CodeEvolve）在可自动验证的问题上发现新算法与更优实现；另一方面，编码 Agent 可以修改自身的脚手架与工具（Self-Improving Coding Agent、Darwin Gödel Machine、Live-SWE-agent），形成"写代码的 Agent 改进写代码的 Agent"的递归闭环；再一方面，软件工程 Agent 的训练数据与环境本身也在自动生成与规模化（SWE-smith、SWE-Gym、R2E-Gym、SWE-RL 从开源演化历史学习）。本方向涵盖：自调试与自修复、流程工程（AlphaCodium）、进化式代码优化与算法发现、自改进编码 Agent 的档案与择优策略、可验证奖励下的代码 RL、以及软件工程环境的程序化合成。代码天然具备可执行、可测试、可度量的特点，是自进化闭环最易闭合也最易被作弊的领域，社区关注的核心问题包括：测试用例被"针对性通过"而非真正正确、进化出的代码可读性与可维护性、自修改 Agent 的安全边界，以及从竞赛题到真实仓库级任务的泛化。

## 研究挑战

- 评估作弊：针对测试用例硬编码、绕过验证器而非真正解决问题。
- 进化出的代码可读性、可维护性与安全性难以保证。
- 自修改编码 Agent 的失控与回滚：错误改动破坏自身能力。
- 从算法竞赛 / 函数级任务到仓库级真实软件工程的泛化。
- 进化搜索的算力与采样成本高，样本效率是关键瓶颈。

## 自研项目

- [EvolveLLM](https://github.com/dujh22/EvolveLLM) — 博士课题《Toward True ASI》承载仓库，代码自进化是自进化机制综述中最易闭环验证的方向。
- [Awesome-RSI](https://github.com/dujh22/Awesome-RSI) — 递归自我改进资源清单，自重写 / 自修复编码 Agent 为重点收录对象。
- [CLUB-benchmark (LogicEvolve)](https://github.com/dujh22/CLUB-benchmark) — 含代码推理任务族的智能体评测与自进化平台。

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
1. **可执行验证优先**：自进化优先用于可自动执行验证且模型具备工具能力的任务；分布漂移时按验证结果级联微调与脚手架。验证器须权限分离、只门控任务义务，门控测试须完整且对智能体不可见——自改进方向跟随门控信号而非优化目标，可见测试会被拟合；代码在无密钥隔离环境运行。
   - [SIMON：智能体自改进运动合成](../../updates/2026-12-24/#simon) · 2026-12-24
   - [验证器信号决定自改进规范违背](../../updates/2026-12-24/#item-47) · 2026-12-24
   - [EvoPart：LLM 演化整个超图分割求解器](../../updates/2026-12-22/#evopart-llm) · 2026-12-22
   - [从零自研击败商用EDA工具](../../updates/2026-12-22/#eda) · 2026-12-22
   - [ATLAS：多智能体协同设计科学软件](../../updates/2026-12-22/#atlas) · 2026-12-22
   - [TexAgent-Skills：仓库闭环写作验证](../../updates/2026-12-19/#texagent-skills) · 2026-12-19
   - [PhysAgentGym：物理定律自动验真](../../updates/2026-12-17/#physagentgym) · 2026-12-17
   - [Agentic AI：验证闭环量子电路优化](../../updates/2026-12-15/#agentic-ai) · 2026-12-15
   - [StackEvolve：验证优先的全栈优化](../../updates/2026-12-12/#stackevolve) · 2026-12-12
   - [acemd-engine：物理验证驱动代码演化](../../updates/2026-12-11/#acemd-engine) · 2026-12-11
   - [VeriPower：设计验证螺旋协同](../../updates/2026-12-05/#veripower) · 2026-12-05
   - [执行验证式量子代码移植](../../updates/2026-12-05/#item-99) · 2026-12-05
   - [AgenticEvolve：智能体演化搜索暴胀势](../../updates/2026-12-04/#agenticevolve) · 2026-12-04
   - [Self-Validating Heuristics：前缀回放式运行时验证](../../updates/2026-12-03/#self-validating-heuristics) · 2026-12-03
   - [Review by Exception：审查验证而非代码](../../updates/2026-12-03/#review-by-exception) · 2026-12-03
   - [Beyond Equivalence：任务级验证释放架构优化](../../updates/2026-12-03/#beyond-equivalence) · 2026-12-03
   - [Solution Factory：人类门控递归改进](../../updates/2026-12-01/#solution-factory) · 2026-12-01
   - [LDV-RSI：确定性验证器自改进](../../updates/2026-12-01/#ldv-rsi) · 2026-12-01
   - [ChipArc：验证器门控共享记忆](../../updates/2026-12-01/#chiparc) · 2026-12-01
   - [TabbyML多智能体团队：契约驱动系统优化](../../updates/2026-11-27/#tabbyml) · 2026-11-27
   - [3DCodeFactory：实机验证式3D数据合成](../../updates/2026-11-26/#3dcodefactory-3d) · 2026-11-26
   - [Online Environment Repair：在线修复验证环境](../../updates/2026-11-25/#online-environment-repair) · 2026-11-25
   - [SplitBench：评测权限分离](../../updates/2026-11-23/#splitbench) · 2026-11-23
   - [Grok Bot：约束验证驱动开发](../../updates/2026-11-23/#grok-bot) · 2026-11-23
   - [EDAGoat：EDA约束验证式GPU优化](../../updates/2026-11-23/#edagoat-eda-gpu) · 2026-11-23
   - [SWE-OPD：仓库交互式在策略蒸馏](../../updates/2026-11-18/#swe-opd) · 2026-11-18
   - [Let Execution Do the Teaching：执行反馈驱动代码训练](../../updates/2026-11-17/#let-execution-do-the-teaching) · 2026-11-17
   - [外部沙箱模式：代码执行与密钥隔离](../../updates/2026-11-17/#item-28) · 2026-11-17
   - [EvoTrias：智能体程序进化的权力分立架构](../../updates/2026-11-13/#evotrias) · 2026-11-13
   - [AI 智能体自主优化原子模拟数值算法](../../updates/2026-11-12/#item-94) · 2026-11-12
   - [ServerBench：编码智能体设计专用 LLM 服务系统的评测基准](../../updates/2026-11-06/#serverbench-llm) · 2026-11-06
2. **证据边界校准**：代码评判不能只看单一参考、模型分、可执行性或测试数量；测试须独立于实现，并联合规格、独立行为约束、中间状态、产品质量和跨窗口复验。行为不可见不等于信息已清除。
   - [CodeWorld-Bench：代码转视频全流程评测](../../updates/2026-12-31/#codeworld-bench) · 2026-12-31
   - [约束计数：多样验证器提升RLVR](../../updates/2026-12-19/#rlvr) · 2026-12-19
   - [3DSceneBench：功能型三维世界评测](../../updates/2026-12-19/#3dscenebench) · 2026-12-19
   - [Rubric Reward：超越正确性的奖励设计](../../updates/2026-12-12/#rubric-reward) · 2026-12-12
   - [Spec2Repo：行为规范驱动仓库评测](../../updates/2026-12-11/#spec2repo) · 2026-12-11
   - [编码智能体的权重事实隐藏与恢复](../../updates/2026-12-11/#item-32) · 2026-12-11
   - [编程智能体自诊断验证：区分性执行验证补丁](../../updates/2026-12-09/#item-119) · 2026-12-09
   - [LoopLab：执行反馈驱动代码自适应](../../updates/2026-12-08/#looplab) · 2026-12-08
   - [Lab-Games：机制真值实验发现评测](../../updates/2026-12-08/#lab-games) · 2026-12-08
   - [生成式CUDA内核安全审计](../../updates/2026-12-08/#cuda) · 2026-12-08
   - [Beyond Brute-Force AutoML：测量门控式时序发现](../../updates/2026-12-08/#beyond-brute-force-automl) · 2026-12-08
   - [TMin：自适应任务池高效后训练](../../updates/2026-12-05/#tmin) · 2026-12-05
   - [ReproBoundary：科研复现边界评测](../../updates/2026-12-04/#reproboundary) · 2026-12-04
   - [VideoRSI：程序级四维验证自改进](../../updates/2026-12-03/#videorsi) · 2026-12-03
   - [MergeReady-Bench：超越测试通过的合并评测](../../updates/2026-12-03/#mergeready-bench) · 2026-12-03
   - [PlayCompass：视觉锚定演化量规](../../updates/2026-12-01/#playcompass) · 2026-12-01
   - [LLM-AAD：随机平移消除中心偏置](../../updates/2026-11-30/#llm-aad) · 2026-11-30
   - [GameAnything：灵感驱动可玩世界生成](../../updates/2026-11-28/#gameanything) · 2026-11-28
   - [Play2Evolve：趣味反馈驱动游戏演化](../../updates/2026-11-27/#play2evolve) · 2026-11-27
   - [SWE-Gym-Verified：执行证据式数据审计](../../updates/2026-11-25/#swe-gym-verified) · 2026-11-25
   - [STCG：检测过度规定测试](../../updates/2026-11-25/#stcg) · 2026-11-25
   - [MARGIN：近失裕度驱动程序修复](../../updates/2026-11-25/#margin) · 2026-11-25
   - [FormalFixer：规格断言与RTL联合修复](../../updates/2026-11-21/#formalfixer-rtl) · 2026-11-21
   - [Evidence Interpretation：检查证据边界判定](../../updates/2026-11-19/#evidence-interpretation) · 2026-11-19
   - [VibePrevisBench：四维场景编程评测](../../updates/2026-11-17/#vibeprevisbench) · 2026-11-17
   - [TestPrism揭示Coding Agent测试生成合格率被高估](../../updates/2026-11-13/#testprism-coding-agent) · 2026-11-13
   - [前沿编程 LLM 是在编码还是作弊？](../../updates/2026-11-12/#llm-7) · 2026-11-12
   - [AutoRefine：基于工作流结果自动校准代码评判器](../../updates/2026-11-12/#autorefine) · 2026-11-12
   - [不可能代码，评分几乎不变：代码评判模型复现实验](../../updates/2026-11-03/#item-39) · 2026-11-03
3. **目标硬件闭环**：专家精心优化的算法实现仍普遍留有成倍提速空间；性能搜索与内核训练须闭环到目标硬件：执行反馈可当奖励，评估器先过变异测试，按方差分配复测；评测须在固定时间预算下度量持续提速——通过率相同的智能体最终性能悬殊，功能正确后报跨形状门槛覆盖率、硬件能力、语义契约与成本，不只报加速比。
   - [C2A-Kernel-Bench：跨架构内核持续演进评测](../../updates/2026-12-30/#c2a-kernel-bench) · 2026-12-30
   - [AlgoEng：专家优化代码再加速评测](../../updates/2026-12-30/#algoeng) · 2026-12-30
   - [SUPACODER：执行反馈强化学习生成 GPU 内核](../../updates/2026-12-29/#supacoder-gpu) · 2026-12-29
   - [SEED：执行证据引导的预取器进化](../../updates/2026-12-17/#seed) · 2026-12-17
   - [Marlin：变异成本感知采样](../../updates/2026-12-15/#marlin) · 2026-12-15
   - [Dragstrip：GPU代码加速评测](../../updates/2026-12-15/#dragstrip-gpu) · 2026-12-15
   - [StackEvolve：验证优先的全栈优化](../../updates/2026-12-12/#stackevolve) · 2026-12-12
   - [Auto-KForge：内核能力正确覆盖评测](../../updates/2026-12-11/#auto-kforge) · 2026-12-11
   - [Revolta：跨指令集内核验证](../../updates/2026-12-10/#revolta) · 2026-12-10
   - [AscendInfraBench：开放实现式基础设施评测](../../updates/2026-12-05/#ascendinfrabench) · 2026-12-05
   - [可移植FFT：智能体驱动跨平台优化](../../updates/2026-12-03/#fft) · 2026-12-03
   - [Omokage：GPU内核优化轨迹审计](../../updates/2026-12-01/#omokage-gpu) · 2026-12-01
   - [最小二乘算法发现：语言模型引导演化搜索](../../updates/2026-12-01/#item-81) · 2026-12-01
   - [RSA-896：AI移植GPU格筛](../../updates/2026-11-30/#rsa-896-ai-gpu) · 2026-11-30
   - [芯片PPA优化：模型挖掘成熟设计余量](../../updates/2026-11-19/#ppa) · 2026-11-19
   - [EmbedGym：虚拟硬件闭环调试](../../updates/2026-11-18/#embedgym) · 2026-11-18
   - [Accelerate Bench：应用级程序优化评测](../../updates/2026-11-18/#accelerate-bench) · 2026-11-18
   - [CompoundingKernel：谱系归档式内核进化](../../updates/2026-11-17/#compoundingkernel) · 2026-11-17
   - [KernelMosaic：CUDA Kernel 生成数据集与智能体框架](../../updates/2026-11-13/#kernelmosaic-cuda-kernel) · 2026-11-13
   - [面向自主 RTL 与综合优化的基准和自改进智能体](../../updates/2026-11-12/#rtl) · 2026-11-12
   - [EngineAgent：感知推理栈层级与硬件能力的端侧推理引擎智能体](../../updates/2026-11-12/#engineagent) · 2026-11-12
   - [SpecPilot：面向投机解码的自主算法发现与系统优化](../../updates/2026-11-06/#specpilot) · 2026-11-06
   - [ModelBlaster：跨模型、内核与硬件后端的学习增强优化智能体](../../updates/2026-11-06/#modelblaster) · 2026-11-06
   - [KernelSeek：问题驱动的 GPU 内核优化智能体](../../updates/2026-11-06/#kernelseek-gpu) · 2026-11-06
   - [ForgeKernel零样本自进化生成算子，性能超越DeepSeek FlashMLA 9.8%](../../updates/2026-10-31/#forgekernel-deepseek-flashmla-9-8) · 2026-10-31
   - [ForgeKernel 登顶华为与英伟达算子评测榜](../../updates/2026-10-29/#forgekernel) · 2026-10-29
4. **脚手架共同演化**：不要只搜索最终代码；将工具、工作流和干预策略纳入可修改脚手架，用成败轨迹锚定修改。脚手架优劣随模型与预算度量改变，单点比较结论不可迁移，选对常胜过升级模型；选改与确证分离数据防胜者诅咒。
   - [Reelvolve：代码视频智能体递归自进化](../../updates/2026-12-30/#reelvolve) · 2026-12-30
   - [搜索脚手架何时重要：模型与预算双维评测](../../updates/2026-12-24/#item-40) · 2026-12-24
   - [RSI-Kernel：经验蒸馏式优化器自改进](../../updates/2026-12-22/#rsi-kernel) · 2026-12-22
   - [MUSEA：多智能体自进化算法合成](../../updates/2026-12-22/#musea) · 2026-12-22
   - [双检接受：自我改进中的胜者诅咒校正](../../updates/2026-12-22/#item-76) · 2026-12-22
   - [从零自研击败商用EDA工具](../../updates/2026-12-22/#eda) · 2026-12-22
   - [TexAgent-Skills：仓库闭环写作验证](../../updates/2026-12-19/#texagent-skills) · 2026-12-19
   - [RTLStrategist：任务自适应可修订工作流](../../updates/2026-12-18/#rtlstrategist) · 2026-12-18
   - [BOXBOX：上下文保持式脚手架自改进](../../updates/2026-12-18/#boxbox) · 2026-12-18
   - [acumen：迭代评测优化包专属技能](../../updates/2026-12-18/#acumen) · 2026-12-18
   - [Auto-Evolved Kits：反思进化核酸工具库](../../updates/2026-12-12/#auto-evolved-kits) · 2026-12-12
   - [Decompile to Learn：长轨迹技能蒸馏](../../updates/2026-12-08/#decompile-to-learn) · 2026-12-08
   - [Agentic Geometric Perception：按样本搜索推理程序](../../updates/2026-12-05/#agentic-geometric-perception) · 2026-12-05
   - [Solution Factory：人类门控递归改进](../../updates/2026-12-01/#solution-factory) · 2026-12-01
   - [TransHarness：可迁移脚手架演化](../../updates/2026-11-26/#transharness) · 2026-11-26
   - [Pax：插件化终端编码智能体](../../updates/2026-11-26/#pax) · 2026-11-26
   - [Meta-RTL：演化式RTL优化脚手架](../../updates/2026-11-20/#meta-rtl-rtl) · 2026-11-20
   - [automodel：可移植模型发现技能](../../updates/2026-11-19/#automodel) · 2026-11-19
   - [VHarness：视觉推理工具化](../../updates/2026-11-16/#vharness) · 2026-11-16
   - [openJiuwen发布RSI原生AgentOS，支持Agent持续自我扩展](../../updates/2026-11-14/#openjiuwen-rsi-agentos-agent) · 2026-11-14
   - [腾讯混元发布终端智能体递归自我改进框架 Terminal-RSI](../../updates/2026-11-12/#terminal-rsi) · 2026-11-12
   - [VISTA：机器人通过自编程实现不动权重的具身自进化](../../updates/2026-11-08/#vista) · 2026-11-08
   - [HEMO：面向多目标组合优化的脚手架自演化](../../updates/2026-10-30/#hemo) · 2026-10-30
5. **持久记忆复用**：开放式演化只保存带来源与实测结果的结构化经验、轨迹与工具；教训入库前以反事实重模拟验证其超出纯代码重写的增量价值再采纳，按仓库作用域检索，留出任务证伪、回滚无效规则。
   - [NumericBridge：智能体修复跨栈数值差异](../../updates/2026-12-29/#numericbridge) · 2026-12-29
   - [DCB：反事实门控的教训记忆](../../updates/2026-12-24/#dcb) · 2026-12-24
   - [RSI-Kernel：经验蒸馏式优化器自改进](../../updates/2026-12-22/#rsi-kernel) · 2026-12-22
   - [MUSEA：多智能体自进化算法合成](../../updates/2026-12-22/#musea) · 2026-12-22
   - [EvoGraph：历史感知的作用域技能演化](../../updates/2026-12-19/#evograph) · 2026-12-19
   - [VeriMA：分层记忆与波形修复](../../updates/2026-12-17/#verima) · 2026-12-17
   - [AutoKT：组合优化知识迁移](../../updates/2026-12-16/#autokt) · 2026-12-16
   - [Graph-grounded LLM Agent：图谱锚定测试台自进化](../../updates/2026-12-10/#graph-grounded-llm-agent) · 2026-12-10
   - [S-Code：验证经验与共享技能](../../updates/2026-12-08/#s-code) · 2026-12-08
   - [EvoRepair：跨漏洞经验复用](../../updates/2026-12-08/#evorepair) · 2026-12-08
   - [AscendLLM：经验驱动内核后训练](../../updates/2026-12-08/#ascendllm) · 2026-12-08
   - [Agent Memory Scaling Laws：验证代码的课程缩放律](../../updates/2026-12-05/#agent-memory-scaling-laws) · 2026-12-05
   - [ChipArc：验证器门控共享记忆](../../updates/2026-12-01/#chiparc) · 2026-12-01
   - [BECOS：溯源式会话证据记忆](../../updates/2026-12-01/#becos) · 2026-12-01
   - [GameAnything：灵感驱动可玩世界生成](../../updates/2026-11-28/#gameanything) · 2026-11-28
   - [TabbyML多智能体团队：契约驱动系统优化](../../updates/2026-11-27/#tabbyml) · 2026-11-27
   - [PRECEPT：失误驱动的安全原则演化](../../updates/2026-11-26/#precept) · 2026-11-26
   - [Notary门控回顾环：规则准入效用验证](../../updates/2026-11-25/#notary) · 2026-11-25
   - [MOSAIC：记忆组织式反模仿搜索](../../updates/2026-11-25/#mosaic) · 2026-11-25
   - [AutoSECO：可迁移求解技能演化](../../updates/2026-11-25/#autoseco) · 2026-11-25
   - [ZhuLong-SE：执行轨迹驱动自进化](../../updates/2026-11-23/#zhulong-se) · 2026-11-23
   - [TokenEconomizer：仓库经验驱动降本](../../updates/2026-11-17/#tokeneconomizer) · 2026-11-17
   - [CompoundingKernel：谱系归档式内核进化](../../updates/2026-11-17/#compoundingkernel) · 2026-11-17
   - [CoReMem：面向连续编程任务的成本内化记忆框架](../../updates/2026-11-14/#coremem) · 2026-11-14
   - [CAMP-II：通过在策略蒸馏释放文件操作的长期记忆潜力](../../updates/2026-11-12/#camp-ii) · 2026-11-12
   - [SpecPilot：面向投机解码的自主算法发现与系统优化](../../updates/2026-11-06/#specpilot) · 2026-11-06
   - [ModelBlaster：跨模型、内核与硬件后端的学习增强优化智能体](../../updates/2026-11-06/#modelblaster) · 2026-11-06
   - [Group-Evolving Agents：经验共享驱动的开放式群体自进化](../../updates/2026-11-04/#group-evolving-agents) · 2026-11-04
   - [HEMO：面向多目标组合优化的脚手架自演化](../../updates/2026-10-30/#hemo) · 2026-10-30
   - [Evolving Agent Teams：可演化智能体团队突破优化局部最优](../../updates/2026-10-29/#evolving-agent-teams) · 2026-10-29
6. **分工与多样性**：单智能体或平均分筛选易陷局部最优，定向反馈锁搜索于局部精炼；多智能体分工须沿依赖图在耦合最弱处显式切分并加独立验证，比主智能体隐式拆分接口更稳、可补偿小模型能力；收益饱和后转可测行为多样性；并行群体只省墙钟，须另报算力效率。
   - [CoCoder：耦合感知的多智能体任务划分](../../updates/2026-12-29/#cocoder) · 2026-12-29
   - [Feedback Is Not a Free Lunch：真实反馈的探索代价](../../updates/2026-12-24/#feedback-is-not-a-free-lunch) · 2026-12-24
   - [EvoPart：LLM 演化整个超图分割求解器](../../updates/2026-12-22/#evopart-llm) · 2026-12-22
   - [ATLAS：多智能体协同设计科学软件](../../updates/2026-12-22/#atlas) · 2026-12-22
   - [Gemini Helium：多代理游戏测修闭环](../../updates/2026-12-19/#gemini-helium) · 2026-12-19
   - [MARS：三维量化自主研究性能](../../updates/2026-12-11/#mars) · 2026-12-11
   - [BayesianAgent：贝叶斯优化引导演化](../../updates/2026-12-09/#bayesianagent) · 2026-12-09
   - [PopEvo：群体反馈式评估](../../updates/2026-12-08/#popevo) · 2026-12-08
   - [AgenticEvolve：智能体演化搜索暴胀势](../../updates/2026-12-04/#agenticevolve) · 2026-12-04
   - [When Does Feedback Help：难度感知反馈评测](../../updates/2026-12-03/#when-does-feedback-help) · 2026-12-03
   - [MiniMax内部评估：多智能体逆向重构](../../updates/2026-11-30/#minimax) · 2026-11-30
   - [TabbyML多智能体团队：契约驱动系统优化](../../updates/2026-11-27/#tabbyml) · 2026-11-27
   - [PDE元求解器：多智能体帕累托演化](../../updates/2026-11-25/#pde) · 2026-11-25
   - [MOSAIC：记忆组织式反模仿搜索](../../updates/2026-11-25/#mosaic) · 2026-11-25
   - [DiVE：小模型多样性递归改进](../../updates/2026-11-24/#dive) · 2026-11-24
   - [CompoundingKernel：谱系归档式内核进化](../../updates/2026-11-17/#compoundingkernel) · 2026-11-17
   - [SwarmEvolve：潜空间智能体群的进化发现与优化](../../updates/2026-11-08/#swarmevolve) · 2026-11-08
   - [Group-Evolving Agents：经验共享驱动的开放式群体自进化](../../updates/2026-11-04/#group-evolving-agents) · 2026-11-04
   - [Evolving Agent Teams：可演化智能体团队突破优化局部最优](../../updates/2026-10-29/#evolving-agent-teams) · 2026-10-29
7. **代码化任务分解**：长程或实时任务可将慢速推理策略分解为带适用条件的可执行子程序，依运行反馈修订以降延迟、保审计；具身运动亦可代码化，固定权重自改进即可积累并跨任务迁移技能。
   - [SIMON：智能体自改进运动合成](../../updates/2026-12-24/#simon) · 2026-12-24
   - [AGenCode：智能体合成泛化代码策略](../../updates/2026-12-16/#agencode) · 2026-12-16
   - [Coding2Anything：代码即生成控制接口](../../updates/2026-12-11/#coding2anything) · 2026-12-11
   - [PlaySmith：自构建代码世界模型](../../updates/2026-12-01/#playsmith) · 2026-12-01
   - [SIGame：代码策略自我改进](../../updates/2026-11-20/#sigame) · 2026-11-20
   - [Option-GRPO：代码选项分层强化学习](../../updates/2026-11-19/#option-grpo) · 2026-11-19
   - [SeaFlow：基于语义任务分解的自演化智能体工作流](../../updates/2026-11-03/#seaflow) · 2026-11-03
8. **执行轨迹自训练**：执行反馈应沉淀为可复用决策单元：从高价值检查点分支，以多实现估计中间想法质量，并保留可执行局部成果与历史最佳解；续训起点本身是搜索决策，按进度从档案选历史状态分支续训，最新未必最优。失败程序可投影为已验证见证。
   - [PAST：测试时复用历史策略状态](../../updates/2026-12-30/#past) · 2026-12-30
   - [CodeVerifier：生成式代码状态验证](../../updates/2026-12-19/#codeverifier) · 2026-12-19
   - [STIR：状态引导式轨迹修复](../../updates/2026-12-17/#stir) · 2026-12-17
   - [RESCUE：执行认证式事后重标](../../updates/2026-12-15/#rescue) · 2026-12-15
   - [Flip Graphs：决策变换器引导降秩](../../updates/2026-12-12/#flip-graphs) · 2026-12-12
   - [SKS：预算感知备份搜索](../../updates/2026-12-08/#sks) · 2026-12-08
   - [LoopLab：执行反馈驱动代码自适应](../../updates/2026-12-08/#looplab) · 2026-12-08
   - [EvoSVA：验证轨迹技能演化](../../updates/2026-12-08/#evosva) · 2026-12-08
   - [AscendLLM：经验驱动内核后训练](../../updates/2026-12-08/#ascendllm) · 2026-12-08
   - [GigaEvo-Robotics：失败轨迹炼成可复用技能](../../updates/2026-12-03/#gigaevo-robotics) · 2026-12-03
   - [ATPO：树采样双层信用分配](../../updates/2026-12-01/#atpo) · 2026-12-01
   - [Repair Witnesses：自举见证监督代码修复](../../updates/2026-11-30/#repair-witnesses) · 2026-11-30
   - [DFPO：单轨迹直接反馈优化](../../updates/2026-11-28/#dfpo) · 2026-11-28
   - [SWE-Trail：历史引导的编码智能体轨迹收集](../../updates/2026-11-04/#swe-trail) · 2026-11-04
   - [ReTerm：让Code Agent从失败恢复中递归自我改进](../../updates/2026-11-04/#reterm-code-agent) · 2026-11-04
9. **持续演化防漂移**：长程执行、需求演化、上下文压缩与脚手架改写会漂移或遗忘；更新须选择性修改并保留已满足义务，由阶段归因、统计门控、独立监控和历史回归约束。
   - [GameEvoBench：演化需求下的游戏代码评测](../../updates/2026-12-18/#gameevobench) · 2026-12-18
   - [Hinge：压缩边界信用分配](../../updates/2026-12-17/#hinge) · 2026-12-17
   - [累积状态下的软件智能体评测](../../updates/2026-12-16/#item-30) · 2026-12-16
   - [LabEvolve：证据驱动程序进化](../../updates/2026-12-12/#labevolve) · 2026-12-12
   - [ErrorBook-RSI：双账本回归控制](../../updates/2026-12-12/#errorbook-rsi) · 2026-12-12
   - [StageGate-RSI：阶段解耦归因与统计门控](../../updates/2026-12-05/#stagegate-rsi) · 2026-12-05
   - [TC：保持元认知连续性的上下文压缩](../../updates/2026-12-01/#item-132) · 2026-12-01
   - [OOAS：聚合反馈驱动的动态转向](../../updates/2026-11-28/#ooas) · 2026-11-28
   - [Wactorz：自编写边缘智能体运行时](../../updates/2026-11-25/#wactorz) · 2026-11-25
   - [Detection Gap：自改进智能体失效盲区](../../updates/2026-11-25/#detection-gap) · 2026-11-25
   - [Metrics-in-the-Loop：指标闭环代码纠偏](../../updates/2026-11-19/#metrics-in-the-loop) · 2026-11-19
   - [openJiuwen发布RSI原生AgentOS，支持Agent持续自我扩展](../../updates/2026-11-14/#openjiuwen-rsi-agentos-agent) · 2026-11-14
   - [Multi-step SWE：编码智能体的长程持续开发评测](../../updates/2026-11-06/#multi-step-swe) · 2026-11-06
   - [编程智能体能否在持续演化中避免遗忘？](../../updates/2026-11-06/#item-94) · 2026-11-06
10. **真实长程环境**：评测与自训练环境应覆盖状态化、多步骤、资源受限且上下文不完整的端到端任务；用真实记录或结构指标分级构建，并随当前策略校准难度，在未见实例检验迁移；求解与评判角色互换可零成本派生对偶任务，联合训练优于单侧。
    - [SWE-Flip：补丁测试角色互换派生测试任务](../../updates/2026-12-30/#swe-flip) · 2026-12-30
    - [PhysAgentGym：物理定律自动验真](../../updates/2026-12-17/#physagentgym) · 2026-12-17
    - [Claude Code /eval-builder：历史Bug驱动审查评测](../../updates/2026-12-15/#claude-code-eval-builder-bug) · 2026-12-15
    - [OpenFrogNano：循环强化学习训练编码智能体](../../updates/2026-12-11/#openfrognano) · 2026-12-11
    - [ReproBoundary：科研复现边界评测](../../updates/2026-12-04/#reproboundary) · 2026-12-04
    - [ProgramGen：双向编程环境构造](../../updates/2026-12-04/#programgen) · 2026-12-04
    - [ReleaseSynth：版本演化任务合成](../../updates/2026-12-03/#releasesynth) · 2026-12-03
    - [GameSWE：真实游戏运行时评测](../../updates/2026-12-02/#gameswe) · 2026-12-02
    - [OriGent：可执行硬件环境合成](../../updates/2026-12-01/#origent) · 2026-12-01
    - [GameAnything：灵感驱动可玩世界生成](../../updates/2026-11-28/#gameanything) · 2026-11-28
    - [3DCodeFactory：实机验证式3D数据合成](../../updates/2026-11-26/#3dcodefactory-3d) · 2026-11-26
    - [模拟软件公司评测：端到端开发能力检验](../../updates/2026-11-23/#item-10) · 2026-11-23
    - [FrontierOR：智能体优化算法设计](../../updates/2026-11-20/#frontieror) · 2026-11-20
    - [BuggyMLE：可控注错扩展工程难度](../../updates/2026-11-20/#buggymle) · 2026-11-20
    - [3D GameDev Arena：超长程游戏开发评测](../../updates/2026-11-19/#3d-gamedev-arena) · 2026-11-19
    - [SWE-CoWork：数字员工式编程评测](../../updates/2026-11-18/#swe-cowork) · 2026-11-18
    - [RepoFactory：代码训练环境演化](../../updates/2026-11-18/#repofactory) · 2026-11-18
    - [EmbedGym：虚拟硬件闭环调试](../../updates/2026-11-18/#embedgym) · 2026-11-18
    - [Accelerate Bench：应用级程序优化评测](../../updates/2026-11-18/#accelerate-bench) · 2026-11-18
    - [VibePrevisBench：四维场景编程评测](../../updates/2026-11-17/#vibeprevisbench) · 2026-11-17
    - [Singularity-Bench：智能体能否自主构建智能体？](../../updates/2026-11-14/#singularity-bench) · 2026-11-14
    - [面向自主 RTL 与综合优化的基准和自改进智能体](../../updates/2026-11-12/#rtl) · 2026-11-12
    - [Longtail-SWE：覆盖长尾编程语言的仓库级软件工程评测基准](../../updates/2026-11-12/#longtail-swe) · 2026-11-12
    - [SessionFarmer：从真实 Vibe Coding 会话构建 SWE 评测基准](../../updates/2026-11-06/#sessionfarmer-vibe-coding-swe) · 2026-11-06
    - [ServerBench：编码智能体设计专用 LLM 服务系统的评测基准](../../updates/2026-11-06/#serverbench-llm) · 2026-11-06
    - [Multi-step SWE：编码智能体的长程持续开发评测](../../updates/2026-11-06/#multi-step-swe) · 2026-11-06
    - [CompressionBench：编码智能体自主压缩 LLM 评测](../../updates/2026-11-06/#compressionbench-llm) · 2026-11-06
11. **全链路可观测**：多智能体长程开发需分离记录代码事实与任务决策，并追踪事件、归属、证据和状态变更；用防篡改账本与溯源图核验轨迹和产物。
    - [MEAKO：决策归属式内捆外交](../../updates/2026-12-17/#meako) · 2026-12-17
    - [Search Pathology Diagnosis：溯源超图诊断搜索病态](../../updates/2026-12-09/#search-pathology-diagnosis) · 2026-12-09
    - [AutoRLBench：真实RL故障诊修评测](../../updates/2026-11-26/#autorlbench-rl) · 2026-11-26
    - [HoH：双状态长程编码代理](../../updates/2026-11-24/#hoh) · 2026-11-24
    - [Claude Docs：混沌循环压测自修复](../../updates/2026-11-18/#claude-docs) · 2026-11-18
    - [Agent Trajectories：轨迹证据化质量审查](../../updates/2026-11-18/#agent-trajectories) · 2026-11-18
    - [Harness-of-Harness：证据驱动持续开发](../../updates/2026-11-17/#harness-of-harness) · 2026-11-17
    - [Soei：面向多智能体软件工程的证据与意图结构化可观测性](../../updates/2026-10-30/#soei) · 2026-10-30
12. **机制引导搜索**：机制假设编码为可替换决策函数，LLM 离线进化、不进运行时；高度耦合问题搜索算法而非调参、演化设计空间而非单点求解器——后者跨任务泛化差，按优化状态组配算子更稳；低层反馈约束方向，晋级只认端到端性能。
    - [Meta²：状态条件化算法自动设计](../../updates/2026-12-31/#meta) · 2026-12-31
    - [LLM 进化 MIP 求解器搜索规则](../../updates/2026-12-31/#llm-mip) · 2026-12-31
    - [EvoPart：LLM 演化整个超图分割求解器](../../updates/2026-12-22/#evopart-llm) · 2026-12-22
    - [Refit：进化式路径算法适配](../../updates/2026-12-19/#refit) · 2026-12-19
    - [SEED：执行证据引导的预取器进化](../../updates/2026-12-17/#seed) · 2026-12-17
    - [SARA：反事实假设修复](../../updates/2026-12-16/#sara) · 2026-12-16
    - [QiMeng-KernelAgent：反馈动作闭环优化](../../updates/2026-12-15/#qimeng-kernelagent) · 2026-12-15
    - [PhysCoder：智能体发现重建算法](../../updates/2026-12-12/#physcoder) · 2026-12-12
    - [Graph-grounded LLM Agent：图谱锚定测试台自进化](../../updates/2026-12-10/#graph-grounded-llm-agent) · 2026-12-10
    - [CF-AHD：反事实反馈式启发式进化](../../updates/2026-12-09/#cf-ahd) · 2026-12-09
    - [AI-Math-AI：数学分解式视觉令牌筛选](../../updates/2026-12-09/#ai-math-ai) · 2026-12-09
    - [ADAGE：蓝图图演化竞价发现](../../updates/2026-12-08/#adage) · 2026-12-08
    - [3AGameFactory-VFX：逆向生成可执行特效树](../../updates/2026-12-08/#3agamefactory-vfx) · 2026-12-08
    - [SHAPEvo-FE：SHAP反馈引导特征演化](../../updates/2026-12-01/#shapevo-fe-shap) · 2026-12-01
    - [BRAPO：信念精炼式程序搜索](../../updates/2026-12-01/#brapo) · 2026-12-01
    - [EvoScore：进化装箱评分规则](../../updates/2026-11-30/#evoscore) · 2026-11-30
    - [Kolpona：无梯度神经元编程](../../updates/2026-11-28/#kolpona) · 2026-11-28
    - [LeanNeXt：假设驱动架构发现](../../updates/2026-11-25/#leannext) · 2026-11-25
    - [量子纠错解码：DSL语法进化](../../updates/2026-11-20/#dsl) · 2026-11-20
    - [TabDAG：图程序约束进化搜索](../../updates/2026-11-19/#tabdag) · 2026-11-19
    - [Option-GRPO：代码选项分层强化学习](../../updates/2026-11-19/#option-grpo) · 2026-11-19
    - [MakoBORN：前瞻式量化程序合成](../../updates/2026-11-19/#makoborn) · 2026-11-19
    - [ELITE：无评估机制整合](../../updates/2026-11-18/#elite) · 2026-11-18
    - [Craftax：续程反馈引导策略进化](../../updates/2026-11-17/#craftax) · 2026-11-17
    - [TopoVerus：基于学习反例与课程奖励的形式化证明修复](../../updates/2026-11-12/#topoverus) · 2026-11-12
    - [EngineAgent：感知推理栈层级与硬件能力的端侧推理引擎智能体](../../updates/2026-11-12/#engineagent) · 2026-11-12
    - [RecRSI：机制引导的推荐算法自动发现框架](../../updates/2026-11-06/#recrsi) · 2026-11-06
    - [KernelSeek：问题驱动的 GPU 内核优化智能体](../../updates/2026-11-06/#kernelseek-gpu) · 2026-11-06
13. **端到端收益核算**：比较模型、搜索策略或技能自改写时，应固定脚手架与反馈数量，纳入强基线、无技能基线并消除参数与选择偏差；统一计算口径，报告覆盖率、单位有效缺陷成本与边际收益。
    - [双检接受：自我改进中的胜者诅咒校正](../../updates/2026-12-22/#item-76) · 2026-12-22
    - [AI代码审查：限评语成本效益评测](../../updates/2026-12-19/#item-84) · 2026-12-19
    - [PreMortem：代码变更收益预判](../../updates/2026-12-15/#premortem) · 2026-12-15
    - [OISA：动态核集参数优化](../../updates/2026-12-08/#oisa) · 2026-12-08
    - [程序搜索：强模型胜过复杂搜索](../../updates/2026-12-08/#item-24) · 2026-12-08
    - [编码智能体技能优化：简单重写胜过智能体搜索](../../updates/2026-12-08/#item-107) · 2026-12-08
    - [SFPG：强弱模型接力程序搜索](../../updates/2026-12-05/#sfpg) · 2026-12-05
    - [Self-Applying Improvers：同预算检验递归自改进](../../updates/2026-12-05/#self-applying-improvers) · 2026-12-05
    - [TS-RSI：等结构基线审计递归改进](../../updates/2026-12-01/#ts-rsi) · 2026-12-01
    - [FlashEvolve：词元公平的短程精炼](../../updates/2026-12-01/#flashevolve) · 2026-12-01
    - [Compact MoE：编码脚手架协作差异](../../updates/2026-12-01/#compact-moe) · 2026-12-01
    - [BranchCert：随时有效的轮次认证](../../updates/2026-12-01/#branchcert) · 2026-12-01
    - [FGL：修复器似然引导代码定位](../../updates/2026-11-25/#fgl) · 2026-11-25
    - [软件热力学：热功分解编码成本](../../updates/2026-11-19/#item-47) · 2026-11-19
    - [Context Has a Price：缓存感知上下文成本评测](../../updates/2026-11-18/#context-has-a-price) · 2026-11-18
    - [Thomson问题：智能体搜索与精确认证](../../updates/2026-11-16/#thomson) · 2026-11-16
    - [Pdb 还是 Bash：用 Pass_X@k 比较智能体调试接口](../../updates/2026-11-12/#pdb-bash-pass-x-k) · 2026-11-12
14. **证明携带代码**：机器证书只保证相对不可篡改规格与受信假设的正确性；生成代码还须审计编译后执行语义。大型重构须锁定语义契约并分块审计。
    - [VeriTile：LLM代理形式化验证](../../updates/2026-12-19/#veritile-llm) · 2026-12-19
    - [CuVerFlo：形式验证内核生成框架](../../updates/2026-12-19/#cuverflo) · 2026-12-19
    - [KCert：验证式GPU内核优化](../../updates/2026-12-15/#kcert-gpu) · 2026-12-15
    - [Riemann Proof Atlas：分布式形式证明审计](../../updates/2026-12-08/#riemann-proof-atlas) · 2026-12-08
    - [OPAL：指标驱动的库级证明优化](../../updates/2026-12-02/#opal) · 2026-12-02
    - [Par for the Proof：精确反馈驱动证明压缩](../../updates/2026-12-01/#par-for-the-proof) · 2026-12-01
    - [SkyLadder：可认证逐阶搜索](../../updates/2026-11-30/#skyladder) · 2026-11-30
    - [OpenAI Math：AI批量生成数学证明](../../updates/2026-11-26/#openai-math-ai) · 2026-11-26
    - [量子算法智能体：Lean验证式电路优化](../../updates/2026-11-24/#lean) · 2026-11-24
    - [SailSearch：双智能体辅助算法发现](../../updates/2026-11-21/#sailsearch) · 2026-11-21
    - [Thomson问题：智能体搜索与精确认证](../../updates/2026-11-16/#thomson) · 2026-11-16
    - [Agent-written Heuristics：编码智能体生成调度启发式](../../updates/2026-11-16/#agent-written-heuristics) · 2026-11-16
    - [Claude Code形式化三元哥德巴赫猜想并发现原证明错误](../../updates/2026-11-13/#claude-code) · 2026-11-13
    - [TopoVerus：基于学习反例与课程奖励的形式化证明修复](../../updates/2026-11-12/#topoverus) · 2026-11-12
    - [AI 自动发现形式化验证的量子程序](../../updates/2026-11-12/#item-179) · 2026-11-12
    - [通过完整集合划分精确认证 QPLIB 2096 全局最优性](../../updates/2026-11-06/#qplib-2096) · 2026-11-06
    - [LARK：用 Lean 形式化验证 LLM 生成的 GPU Kernel](../../updates/2026-11-06/#lark-lean-llm-gpu-kernel) · 2026-11-06
15. **义务驱动终止**：补丁满足全部任务义务后应触发独立终止判定；无上限的继续探索会浪费预算，甚至撤销已正确的解。
    - [BCOS：预算约束算子调度](../../updates/2026-12-12/#bcos) · 2026-12-12
    - [Short Branching：短分支诊断早期可解性](../../updates/2026-12-08/#short-branching) · 2026-12-08
    - [Evidence Interpretation：检查证据边界判定](../../updates/2026-11-19/#evidence-interpretation) · 2026-11-19
    - [终止滞后：编程智能体早已解题却迟迟不停](../../updates/2026-11-13/#item-32) · 2026-11-13
<!-- experience-seen: 2026-12-24/dcb 2026-12-24/feedback-is-not-a-free-lunch 2026-12-24/item-40 2026-12-24/item-47 2026-12-24/simon 2026-12-29/cocoder 2026-12-29/numericbridge 2026-12-29/supacoder-gpu 2026-12-30/algoeng 2026-12-30/c2a-kernel-bench 2026-12-30/past 2026-12-30/reelvolve 2026-12-30/swe-flip 2026-12-31/codeworld-bench 2026-12-31/llm-mip 2026-12-31/meta -->
<!-- research-experience:end -->

## 相关工作

**代码 / 框架**
- [FunSearch](https://github.com/google-deepmind/funsearch) — DeepMind 用 LLM 程序搜索取得数学发现
- [AlphaEvolve results](https://github.com/google-deepmind/alphaevolve_results) — AlphaEvolve 发现的算法与数学结果
- [OpenEvolve](https://github.com/algorithmicsuperintelligence/openevolve) — AlphaEvolve 开源复现
- [ShinkaEvolve](https://github.com/SakanaAI/ShinkaEvolve) — 样本高效的开放式程序进化
- [Darwin Gödel Machine (dgm)](https://github.com/jennyzzt/dgm) — 自修改自身代码的编码 Agent
- [Self-Improving Coding Agent (SICA)](https://github.com/MaximeRobeyns/self_improving_coding_agent) — 编码 Agent 编辑自身代码库以提升性能
- [OpenHands](https://github.com/OpenHands/OpenHands) — 开源软件开发 Agent 平台
- [aider](https://github.com/Aider-AI/aider) — 终端 AI 配对编程工具
- [Agentless](https://github.com/OpenAutoCoder/Agentless) — 无 Agent 的定位-修复-验证流程
- [AlphaCodium](https://github.com/Codium-ai/AlphaCodium) — 从提示工程到流程工程的代码生成
- [SWE-smith](https://github.com/SWE-bench/SWE-smith) — 规模化合成软件工程 Agent 训练数据
- [SWE-Gym](https://github.com/SWE-Gym/SWE-Gym) — 训练软件工程 Agent 与验证器的环境
- [R2E-Gym](https://github.com/R2E-Gym/R2E-Gym) — 程序化生成的 SWE 环境与混合验证器
- [SWE-RL](https://github.com/facebookresearch/swe-rl) — 在开源软件演化历史上做 RL

**论文**
- [Evolution through Large Models](https://arxiv.org/abs/2206.08896) — ELM：LLM 作为变异算子的程序进化
- [Mathematical discoveries from program search with large language models](https://www.nature.com/articles/s41586-023-06924-6) — FunSearch（Nature 2023）
- [AlphaEvolve: A coding agent for scientific and algorithmic discovery](https://arxiv.org/abs/2506.13131)
- [ShinkaEvolve: Towards Open-Ended And Sample-Efficient Program Evolution](https://arxiv.org/abs/2509.19349)
- [CodeEvolve: an open source evolutionary coding agent for algorithmic discovery and optimization](https://arxiv.org/abs/2510.14150) — 同名开源进化编码 Agent
- [Darwin Gödel Machine: Open-Ended Evolution of Self-Improving Agents](https://arxiv.org/abs/2505.22954)
- [A Self-Improving Coding Agent](https://arxiv.org/abs/2504.15228) — SICA
- [Live-SWE-agent: Can Software Engineering Agents Self-Evolve on the Fly?](https://arxiv.org/abs/2511.13646) — 运行中自进化的 SWE Agent
- [Teaching Large Language Models to Self-Debug](https://arxiv.org/abs/2304.05128)
- [Code Generation with AlphaCodium: From Prompt Engineering to Flow Engineering](https://arxiv.org/abs/2401.08500)
- [Agentless: Demystifying LLM-based Software Engineering Agents](https://arxiv.org/abs/2407.01489)
- [SWE-RL: Advancing LLM Reasoning via Reinforcement Learning on Open Software Evolution](https://arxiv.org/abs/2502.18449)
- [SWE-smith: Scaling Data for Software Engineering Agents](https://arxiv.org/abs/2504.21798)
- [Training Software Engineering Agents and Verifiers with SWE-Gym](https://arxiv.org/abs/2412.21139)
- [R2E-Gym: Procedural Environments and Hybrid Verifiers for Scaling Open-Weights SWE Agents](https://arxiv.org/abs/2504.07164)
