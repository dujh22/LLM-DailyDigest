+++
title = 'InfraEvolve'
proposer = '杜晋华'
since = '2026-10-23'
date = 2026-10-23T00:00:00+08:00
draft = false
toc = true
+++

# InfraEvolve

> 研究方向：**基础设施自进化**——让 Agent 自己写出、验证并迭代推理引擎，把"某个模型在某块卡上怎么跑最快"从人工调优变成可自动搜索、可沉淀复用的进化闭环。

## 研究范畴

基础设施自进化（AI-for-AI infrastructure self-evolution）研究 Agent 能否在编译器、算子、推理引擎与服务调度这一层自主改进软件。与模型侧自进化不同，这里的进化对象是"跑模型的那套东西"：算子实现、图编译、Kernel 融合、并行切分、批处理策略、KV Cache 调度与算子-服务层的联合调优。它的可行性来自一个关键性质——这一层的反馈信号是诚实且可机器判定的：吞吐（Token/秒）、时延、显存占用、算子正确性都能在真实硬件上直接测量，Agent 可以自己提出改法、自己跑、自己判断是否保留，人类只需提前配置好环境。本方向涵盖：Agent 生成 / 优化算子与 Triton / CUDA 内核、推理引擎的自动化改造、基于记忆 + 强化学习的经验积累（把成功与失败的调优轨迹沉淀成可检索记忆）、面向国产芯片的跨平台适配与经验迁移、以及"通用引擎与专用管线"之间的定制化权衡。社区关注的核心问题包括：非 CUDA 平台语料稀缺时 Agent 从何处学习、如何保证生成的内核既正确又更快、探索成本与收敛速度、跨芯片经验能否复用、以及自动改写基础设施的安全性边界。

## 研究挑战

- 语料稀缺：国产卡的算子库、图编译器、推理框架各不相同，公开可学的数据远少于 CUDA 生态，Agent 几乎"没东西可学"。
- 正确性与性能的双重验证：内核要被编译器接受、数值要对齐、还要真的更快，三者缺一即无效，且失败模式难以归因。
- 探索成本：在真实硬件上试错的时延与算力开销高，需要记忆复用与搜索剪枝来控制。
- 跨平台迁移：为一种"模型 × 芯片 × 场景"组合调出的管线，换一个组合往往失效，经验能否结构化复用是核心变量。
- 定制即性能 vs 供应链成本：最优管线依组合而变，但为每个组合单独维护不现实，需要自动生成的专用化。
- 评测缺位：缺少统一的"引擎优化"基准，不同工作难以在同一条件下比较收益。
- 安全边界：允许 Agent 修改运行时代码，需要隔离、回滚与可审计的变更记录。

## 自研项目

- [EvolveLLM](https://github.com/dujh22/EvolveLLM) — 博士课题《Toward True ASI》承载仓库，基础设施自进化是"自进化"从模型 / Agent 层下沉到系统层的研究分支。
- [LLM-DailyDigest](https://github.com/dujh22/LLM-DailyDigest) — 持续跟踪自进化推理引擎、算子生成与国产芯片适配工作的信息流水线。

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
1. **实机闭环搜索**：以实机端到端测量作保留门槛或训练奖励，评测器与优化对象同设计、先过变异测试，沙箱、锁频、配对检验防作弊——能进步的智能体也能扭曲测量；多样性取可测行为坐标。
   - [ForgeTrain：AI自主编写预训练框架](../../updates/2026-12-31/#forgetrain-ai) · 2026-12-31
   - [芯片设计递归自我改进：从辅助EDA到算力飞轮](../../updates/2026-12-30/#eda) · 2026-12-30
   - [SUPACODER：执行反馈强化学习生成 GPU 内核](../../updates/2026-12-29/#supacoder-gpu) · 2026-12-29
   - [KDA：智能体递归优化自身推理内核](../../updates/2026-12-25/#kda) · 2026-12-25
   - [Lightspeed：可信反馈驱动的内核优化](../../updates/2026-12-24/#lightspeed) · 2026-12-24
   - [ARTISAN：专家差异驱动的内核优化知识获取](../../updates/2026-12-23/#artisan) · 2026-12-23
   - [EvoPart：LLM 演化整个超图分割求解器](../../updates/2026-12-22/#evopart-llm) · 2026-12-22
   - [Assay：代理提议、代码裁决式吞吐优化](../../updates/2026-12-22/#assay) · 2026-12-22
   - [EvoInf：智能体驱动软硬协同优化](../../updates/2026-12-18/#evoinf) · 2026-12-18
   - [RSI for Infra：智能体闭环优化基础设施](../../updates/2026-12-16/#rsi-for-infra) · 2026-12-16
   - [Agentic Infra：智能体闭环自优化算力](../../updates/2026-12-15/#agentic-infra) · 2026-12-15
   - [acemd-engine：物理验证驱动代码演化](../../updates/2026-12-11/#acemd-engine) · 2026-12-11
   - [Anydev-Auto：验证脚手架递归自改进](../../updates/2026-12-08/#anydev-auto) · 2026-12-08
   - [可移植FFT：智能体驱动跨平台优化](../../updates/2026-12-03/#fft) · 2026-12-03
   - [EvolonAI：机器反馈驱动算力自进化](../../updates/2026-11-26/#evolonai) · 2026-11-26
   - [Performance Factory：Codex自动修复性能回归](../../updates/2026-11-20/#performance-factory-codex) · 2026-11-20
   - [Claude Mythos：三天自动适配AMD内核](../../updates/2026-11-18/#claude-mythos-amd) · 2026-11-18
   - [Mobile AI Factory：手机感知式模型定制](../../updates/2026-11-17/#mobile-ai-factory) · 2026-11-17
   - [InfraRSI：递归自我改进驱动训练基础设施优化](../../updates/2026-11-12/#infrarsi) · 2026-11-12
   - [百度披露 ERNIE Evolve 递归自我改进进展，已用于文心 5.5 Flash 研发](../../updates/2026-11-12/#ernie-evolve-5-5-flash) · 2026-11-12
   - [IQuestRT 推理提速近 3 倍，Agent 两周反超人工精调](../../updates/2026-11-06/#iquestrt-3-agent) · 2026-11-06
   - [ForgeKernel零样本自进化生成算子，性能超越DeepSeek FlashMLA 9.8%](../../updates/2026-10-31/#forgekernel-deepseek-flashmla-9-8) · 2026-10-31
   - [ForgeKernel 登顶华为与英伟达算子评测榜](../../updates/2026-10-29/#forgekernel) · 2026-10-29
   - [无问芯穹算子优化Agent斩获SOL-ExecBench 88项第一](../../updates/2026-10-29/#agent-sol-execbench-88) · 2026-10-29
2. **独立验证门控**：候选须由独立评判器检查数值、内存、状态与领域约束；形式证明须锁定规格和假设、覆盖编译后语义，由证明助手裁决。跨硬件应分离数学意图与并发行为，复用证明工具摊薄成本。
   - [ENIGMA：LLM 引导等价计算图重写](../../updates/2026-12-25/#enigma-llm) · 2026-12-25
   - [VeriTile：LLM代理形式化验证](../../updates/2026-12-19/#veritile-llm) · 2026-12-19
   - [CuVerFlo：形式验证内核生成框架](../../updates/2026-12-19/#cuverflo) · 2026-12-19
   - [KernelFuser：智能体自动内核融合](../../updates/2026-12-15/#kernelfuser) · 2026-12-15
   - [KCert：验证式GPU内核优化](../../updates/2026-12-15/#kcert-gpu) · 2026-12-15
   - [StackEvolve：验证优先的全栈优化](../../updates/2026-12-12/#stackevolve) · 2026-12-12
   - [Auto-KForge：内核能力正确覆盖评测](../../updates/2026-12-11/#auto-kforge) · 2026-12-11
   - [acemd-engine：物理验证驱动代码演化](../../updates/2026-12-11/#acemd-engine) · 2026-12-11
   - [Revolta：跨指令集内核验证](../../updates/2026-12-10/#revolta) · 2026-12-10
   - [OAK-Forge：裁决误差审计与治理](../../updates/2026-12-08/#oak-forge) · 2026-12-08
   - [生成式CUDA内核安全审计](../../updates/2026-12-08/#cuda) · 2026-12-08
   - [Armil：可验证递归基础设施自改进](../../updates/2026-12-08/#armil) · 2026-12-08
   - [KernelQuest：对抗式内核优化验证](../../updates/2026-12-01/#kernelquest) · 2026-12-01
   - [GPU内核容差的推理影响评估](../../updates/2026-12-01/#gpu) · 2026-12-01
   - [Real2SimLab：真实到仿真统一评测](../../updates/2026-11-27/#real2simlab) · 2026-11-27
   - [GLM-5.5：多模型后训练汇流式RSI](../../updates/2026-11-25/#glm-5-5-rsi) · 2026-11-25
   - [EDAGoat：EDA约束验证式GPU优化](../../updates/2026-11-23/#edagoat-eda-gpu) · 2026-11-23
   - [芯片PPA优化：模型挖掘成熟设计余量](../../updates/2026-11-19/#ppa) · 2026-11-19
   - [Callo：失效KV投机解码](../../updates/2026-11-16/#callo-kv) · 2026-11-16
   - [AutoAssumption：搜索算法假设以发现 ML 系统新算法](../../updates/2026-11-13/#autoassumption-ml) · 2026-11-13
   - [InfraRSI：递归自我改进驱动训练基础设施优化](../../updates/2026-11-12/#infrarsi) · 2026-11-12
   - [ServerBench：编码智能体设计专用 LLM 服务系统的评测基准](../../updates/2026-11-06/#serverbench-llm) · 2026-11-06
   - [LARK：用 Lean 形式化验证 LLM 生成的 GPU Kernel](../../updates/2026-11-06/#lark-lean-llm-gpu-kernel) · 2026-11-06
   - [CompressionBench：编码智能体自主压缩 LLM 评测](../../updates/2026-11-06/#compressionbench-llm) · 2026-11-06
3. **跨栈联合优化**：先建模层级依赖和硬件能力，以稳定原语和编译接口解耦算法创新与引擎演进，再联动各层优化；结构变更会使既有调度失效、worker 闲置，单层最优常非端到端最优。
   - [MAGOS：智能体联合优化巨型内核](../../updates/2026-12-24/#magos) · 2026-12-24
   - [EvoInf：智能体驱动软硬协同优化](../../updates/2026-12-18/#evoinf) · 2026-12-18
   - [MSA2：硬件感知稀疏注意力](../../updates/2026-12-17/#msa2) · 2026-12-17
   - [Page Parcels：无损推理内存压缩](../../updates/2026-12-16/#page-parcels) · 2026-12-16
   - [NexTron：内存中心训练架构](../../updates/2026-12-16/#nextron) · 2026-12-16
   - [StackEvolve：验证优先的全栈优化](../../updates/2026-12-12/#stackevolve) · 2026-12-12
   - [KVCC：KV缓存优化编译](../../updates/2026-12-12/#kvcc-kv) · 2026-12-12
   - [SDA：通道分组衰减门控](../../updates/2026-12-09/#sda) · 2026-12-09
   - [QScientist：智能体搜索部署量化方案](../../updates/2026-12-09/#qscientist) · 2026-12-09
   - [MFlashKV：SSD分层KV缓存](../../updates/2026-12-08/#mflashkv-ssd-kv) · 2026-12-08
   - [KACoBench：内核算法协同优化评测](../../updates/2026-12-05/#kacobench) · 2026-12-05
   - [AutoCache：智能体搜索前缀缓存压缩](../../updates/2026-12-05/#autocache) · 2026-12-05
   - [cuDNN Linear Attention：持久融合线性注意力](../../updates/2026-12-03/#cudnn-linear-attention) · 2026-12-03
   - [Online Learning for LLMs：激活保留免重放训练](../../updates/2026-12-01/#online-learning-for-llms) · 2026-12-01
   - [Millie 2：驻留偏置流式推理](../../updates/2026-12-01/#millie-2) · 2026-12-01
   - [EngineTailor：最小完整推理引擎](../../updates/2026-12-01/#enginetailor) · 2026-12-01
   - [A-Train：智能体端到端训练优化](../../updates/2026-11-30/#a-train) · 2026-11-30
   - [Xing4.1-Preview：昇腾集群协同训练](../../updates/2026-11-29/#xing4-1-preview) · 2026-11-29
   - [Uni3Sim：统一系统级推理仿真](../../updates/2026-11-24/#uni3sim) · 2026-11-24
   - [RSIBench-Infra：生产级基础设施优化评测](../../updates/2026-11-19/#rsibench-infra) · 2026-11-19
   - [Xing 4：昇腾原生训推协同](../../updates/2026-11-18/#xing-4) · 2026-11-18
   - [No Second Run：预训练RSI炼出801-30B-A3B模型](../../updates/2026-11-14/#no-second-run-rsi-801-30b-a3b) · 2026-11-14
   - [InfraRSI：递归自我改进驱动训练基础设施优化](../../updates/2026-11-12/#infrarsi) · 2026-11-12
   - [EngineAgent：感知推理栈层级与硬件能力的端侧推理引擎智能体](../../updates/2026-11-12/#engineagent) · 2026-11-12
   - [IQuestRT 推理提速近 3 倍，Agent 两周反超人工精调](../../updates/2026-11-06/#iquestrt-3-agent) · 2026-11-06
   - [Formulaic：智能体驱动的 AI 基础设施软硬件协同设计](../../updates/2026-10-30/#formulaic-ai) · 2026-10-30
4. **模型先验加实测**：用成本模型或低成本代理缩小搜索域，再以周期性实测纠偏；按测量波动与评测成本分配复测预算，比纯穷举、单次测速或纯模型决策更稳。
   - [Marlin：变异成本感知采样](../../updates/2026-12-15/#marlin) · 2026-12-15
   - [IterSim：单卡仿真驱动训练优化](../../updates/2026-12-15/#itersim) · 2026-12-15
   - [ShadowSched：生产影子仿真持续调度](../../updates/2026-12-10/#shadowsched) · 2026-12-10
   - [Omokage：GPU内核优化轨迹审计](../../updates/2026-12-01/#omokage-gpu) · 2026-12-01
   - [A2Optimizer：仿真替代GPU评测](../../updates/2026-12-01/#a2optimizer-gpu) · 2026-12-01
   - [Uni3Sim：统一系统级推理仿真](../../updates/2026-11-24/#uni3sim) · 2026-11-24
   - [QDA：智能体闭环量化设计](../../updates/2026-11-19/#qda) · 2026-11-19
   - [NCCL-BOT：用在线多臂老虎机闭环优化 NCCL 成本决策](../../updates/2026-11-12/#nccl-bot-nccl) · 2026-11-12
   - [AutoQS：大语言模型自动设计量化策略](../../updates/2026-11-12/#autoqs) · 2026-11-12
   - [SpecPilot：面向投机解码的自主算法发现与系统优化](../../updates/2026-11-06/#specpilot) · 2026-11-06
   - [Formulaic：智能体驱动的 AI 基础设施软硬件协同设计](../../updates/2026-10-30/#formulaic-ai) · 2026-10-30
5. **经验持久化**：把成功改写、失败轨迹与边界连同硬件护栏，沉淀为跨算子、跨芯片可复用的案例资产，孤立黑盒轨迹无法跨代迁移；知识经实机复现采纳，按预算检索减重复试错。
   - [NumericBridge：智能体修复跨栈数值差异](../../updates/2026-12-29/#numericbridge) · 2026-12-29
   - [Kanon：递归自改进NPU内核优化](../../updates/2026-12-29/#kanon-npu) · 2026-12-29
   - [KDA：智能体递归优化自身推理内核](../../updates/2026-12-25/#kda) · 2026-12-25
   - [ARTISAN：专家差异驱动的内核优化知识获取](../../updates/2026-12-23/#artisan) · 2026-12-23
   - [RSI-Kernel：经验蒸馏式优化器自改进](../../updates/2026-12-22/#rsi-kernel) · 2026-12-22
   - [RedRSI-RL：记忆工作流与运行时共设计](../../updates/2026-12-15/#redrsi-rl) · 2026-12-15
   - [SKS：预算感知备份搜索](../../updates/2026-12-08/#sks) · 2026-12-08
   - [AscendLLM：经验驱动内核后训练](../../updates/2026-12-08/#ascendllm) · 2026-12-08
   - [Anydev-Auto：验证脚手架递归自改进](../../updates/2026-12-08/#anydev-auto) · 2026-12-08
   - [Agent Memory Scaling Laws：验证代码的课程缩放律](../../updates/2026-12-05/#agent-memory-scaling-laws) · 2026-12-05
   - [MCP：技能内置与自主任务循环](../../updates/2026-12-01/#mcp) · 2026-12-01
   - [EngineTailor：最小完整推理引擎](../../updates/2026-12-01/#enginetailor) · 2026-12-01
   - [801：小闭环驱动前沿预训练](../../updates/2026-11-29/#801) · 2026-11-29
   - [MetaFORGE：执行反馈式脚手架优化](../../updates/2026-11-26/#metaforge) · 2026-11-26
   - [NoeVera：证据演化式配置搜索](../../updates/2026-11-25/#noevera) · 2026-11-25
   - [MOSAIC：记忆组织式反模仿搜索](../../updates/2026-11-25/#mosaic) · 2026-11-25
   - [CompoundingKernel：谱系归档式内核进化](../../updates/2026-11-17/#compoundingkernel) · 2026-11-17
   - [KernelMosaic：CUDA Kernel 生成数据集与智能体框架](../../updates/2026-11-13/#kernelmosaic-cuda-kernel) · 2026-11-13
   - [面向自主 RTL 与综合优化的基准和自改进智能体](../../updates/2026-11-12/#rtl) · 2026-11-12
   - [InfraRSI：递归自我改进驱动训练基础设施优化](../../updates/2026-11-12/#infrarsi) · 2026-11-12
   - [EngineAgent：感知推理栈层级与硬件能力的端侧推理引擎智能体](../../updates/2026-11-12/#engineagent) · 2026-11-12
   - [ModelBlaster：跨模型、内核与硬件后端的学习增强优化智能体](../../updates/2026-11-06/#modelblaster) · 2026-11-06
   - [Evolving Agent Teams：可演化智能体团队突破优化局部最优](../../updates/2026-10-29/#evolving-agent-teams) · 2026-10-29
6. **团队动态重组**：多智能体优化应为决策类型设置稳定责任主体，并在实测瓶颈迁移或停滞时动态交接、重组角色；固定分工易陷局部最优，独立验证仍须保留。
   - [MEAKO：决策归属式内捆外交](../../updates/2026-12-17/#meako) · 2026-12-17
   - [CAMEL：可演化多智能体框架](../../updates/2026-12-16/#camel) · 2026-12-16
   - [百度披露 ERNIE Evolve 递归自我改进进展，已用于文心 5.5 Flash 研发](../../updates/2026-11-12/#ernie-evolve-5-5-flash) · 2026-11-12
   - [SpecPilot：面向投机解码的自主算法发现与系统优化](../../updates/2026-11-06/#specpilot) · 2026-11-06
   - [Evolving Agent Teams：可演化智能体团队突破优化局部最优](../../updates/2026-10-29/#evolving-agent-teams) · 2026-10-29
7. **长程预算评测**：长程改进须在版本化、隔离且固定预算的真实环境中持久化轨迹、支持续跑回放；指标取预算内提速而非通过率，通过率饱和会掩盖能力差距；递归机制另用密封留出任务检验泛化、防反馈过拟合。
   - [C2A-Kernel-Bench：跨架构内核持续演进评测](../../updates/2026-12-30/#c2a-kernel-bench) · 2026-12-30
   - [Recurva：嵌套循环显式递归改进](../../updates/2026-12-19/#recurva) · 2026-12-19
   - [Ageval：可组合持久化评测](../../updates/2026-12-18/#ageval) · 2026-12-18
   - [RSI-Index：递归自改进统一评测](../../updates/2026-12-17/#rsi-index) · 2026-12-17
   - [KernelRank：跨硬件内核优化评测](../../updates/2026-12-17/#kernelrank) · 2026-12-17
   - [InfraMaint：NPU仓库级维护评测](../../updates/2026-12-16/#inframaint-npu) · 2026-12-16
   - [SWE-KERNEL-BENCH：生产级动态内核评测](../../updates/2026-12-15/#swe-kernel-bench) · 2026-12-15
   - [Dragstrip：GPU代码加速评测](../../updates/2026-12-15/#dragstrip-gpu) · 2026-12-15
   - [Auto-KForge：内核能力正确覆盖评测](../../updates/2026-12-11/#auto-kforge) · 2026-12-11
   - [AscendInfraBench：开放实现式基础设施评测](../../updates/2026-12-05/#ascendinfrabench) · 2026-12-05
   - [GLM-5.4：训练优化能力跃升](../../updates/2026-12-03/#glm-5-4) · 2026-12-03
   - [SWE-GPU-Bench：仓库级GPU编程评测](../../updates/2026-12-02/#swe-gpu-bench-gpu) · 2026-12-02
   - [Singularity-Bench：AI研发设施自主构建](../../updates/2026-11-20/#singularity-bench-ai) · 2026-11-20
   - [RSIBench-Infra：生产级基础设施优化评测](../../updates/2026-11-19/#rsibench-infra) · 2026-11-19
   - [Re-Reading Is Not Free：缓存感知能耗估算](../../updates/2026-11-18/#re-reading-is-not-free) · 2026-11-18
   - [LLMs for AI Infrastructure：基础设施全生命周期综述](../../updates/2026-11-17/#llms-for-ai-infrastructure) · 2026-11-17
   - [Singularity-Bench：AI基建自主构建评测](../../updates/2026-11-16/#singularity-bench-ai) · 2026-11-16
   - [AscendGYM：成本感知算子优化评测](../../updates/2026-11-16/#ascendgym) · 2026-11-16
   - [Singularity-Bench：智能体能否自主构建智能体？](../../updates/2026-11-14/#singularity-bench) · 2026-11-14
   - [面向低成本智能体脚手架的系统优化](../../updates/2026-11-12/#item-108) · 2026-11-12
   - [Infrathon：真实世界长程 AI 基础设施优化智能体基准](../../updates/2026-11-12/#infrathon-ai) · 2026-11-12
   - [ServerBench：编码智能体设计专用 LLM 服务系统的评测基准](../../updates/2026-11-06/#serverbench-llm) · 2026-11-06
   - [RSIGym：面向递归自我改进的真实训练环境](../../updates/2026-11-05/#rsigym) · 2026-11-05
8. **端到端SLO调度**：服务应按端到端SLO、内存压力和跨层依赖，联合调度准入、路由、缓存、批处理与在线训练；并发须低于全未命中处理能力，否则缓存抖动会转为持续拥塞。
   - [Prefix-Cache Thrashing：并发准入抑制缓存抖动](../../updates/2026-12-19/#prefix-cache-thrashing) · 2026-12-19
   - [Premix：依赖感知混合缓存](../../updates/2026-12-15/#premix) · 2026-12-15
   - [Downshift：动态KV精度调度](../../updates/2026-12-15/#downshift-kv) · 2026-12-15
   - [CoRoll：混合版本轨迹批处理](../../updates/2026-12-13/#coroll) · 2026-12-13
   - [CoRE与APP：全局缓存驻留与自适应淘汰](../../updates/2026-12-12/#core-app) · 2026-12-12
   - [CARTA：压缩感知式联合调度](../../updates/2026-12-10/#carta) · 2026-12-10
   - [负载感知式投机训练调度](../../updates/2026-12-03/#item-86) · 2026-12-03
   - [CAR-KV：条件式视觉KV增量传输](../../updates/2026-12-03/#car-kv-kv) · 2026-12-03
   - [IndexServe：索引器服务化解耦](../../updates/2026-12-01/#indexserve) · 2026-12-01
   - [Contexture：工具感知式上下文驱逐](../../updates/2026-11-23/#contexture) · 2026-11-23
   - [静态图 NPU 多模型智能体工作流中的 KV 缓存恢复与重计算](../../updates/2026-11-13/#npu-kv) · 2026-11-13
   - [Evolving Infra：面向智能体负载的自适应 LLM 服务](../../updates/2026-11-13/#evolving-infra-llm) · 2026-11-13
   - [TAO：面向 LLM 智能体服务的工具感知联合调度](../../updates/2026-10-30/#tao-llm) · 2026-10-30
   - [DolphinRouting：面向PD解耦推理服务的集群级二元路由](../../updates/2026-10-30/#dolphinrouting-pd) · 2026-10-30
9. **状态分叉复用**：树状决策、并行rollout和上下文裁剪应把逻辑可见状态与物理缓存解耦，精确分叉状态并共享公共词元，避免复制工作区、重复预填充和提示改写导致的缓存失效。
   - [Portal：词元可见性缓存复用](../../updates/2026-12-15/#portal) · 2026-12-15
   - [Flide：以精确状态分叉加速决策推理](../../updates/2026-11-12/#flide) · 2026-11-12
   - [BunshinRL：面向智能体强化学习的低内存工作空间分叉系统](../../updates/2026-11-12/#bunshinrl) · 2026-11-12
10. **免训练配置搜索**：按状态生命周期、距离与跨轮稳定性搜索稀疏、量化、聚合和复用：频繁改写或关键状态保真，远距稳定状态可低阶汇总或激进量化，并周期刷新。
    - [MethodOff：多极近似KV虚拟化](../../updates/2026-12-15/#methodoff-kv) · 2026-12-15
    - [BIRCH-TC：多极远场注意力近似](../../updates/2026-12-15/#birch-tc) · 2026-12-15
    - [Rider：回滚感知缓存加速](../../updates/2026-12-09/#rider) · 2026-12-09
    - [StateTier：动静态分精度缓存](../../updates/2026-12-08/#statetier) · 2026-12-08
    - [SelfQuant：固定预算自量化](../../updates/2026-12-02/#selfquant) · 2026-12-02
    - [QDA：智能体闭环量化设计](../../updates/2026-11-19/#qda) · 2026-11-19
    - [RidgeFill：免训练后层缓存填充加速 Prefill](../../updates/2026-11-12/#ridgefill-prefill) · 2026-11-12
    - [AutoQS：大语言模型自动设计量化策略](../../updates/2026-11-12/#autoqs) · 2026-11-12
    - [SEED：浅层编码生成深层记忆](../../updates/2026-11-05/#seed) · 2026-11-05
    - [无需重训练的大规模混合 LLM 长上下文解码加速](../../updates/2026-11-05/#llm) · 2026-11-05
11. **低比特软硬协同**：低比特注意力需联合设计量化格式、误差判别与GPU流水线；优先消除反量化和重排，再精炼可能改变检索胜者的窄边际项，比只降位宽更易兑现吞吐。
    - [ScaleShift：块尺度移位解码加速](../../updates/2026-12-15/#scaleshift) · 2026-12-15
    - [BiTonic：FP8直算NVFP4缓存](../../updates/2026-12-12/#bitonic-fp8-nvfp4) · 2026-12-12
    - [SealKV：密封分块低比特缓存压缩](../../updates/2026-12-03/#sealkv) · 2026-12-03
    - [ZenMargin：边际精炼双肢FP4注意力](../../updates/2026-12-01/#zenmargin-fp4) · 2026-12-01
    - [Hopper 4-bit KV解码：访存计算重叠](../../updates/2026-11-25/#hopper-4-bit-kv) · 2026-11-25
    - [FOSCAR：通过仿射折叠加速 2/4-bit KV Cache 解码注意力](../../updates/2026-11-12/#foscar-2-4-bit-kv-cache) · 2026-11-12
    - [BitDecoding-FP4：原生 FP4 KV 缓存解码](../../updates/2026-11-12/#bitdecoding-fp4-fp4-kv) · 2026-11-12
12. **算法系统共搜索**：对投机解码等部署敏感技术，应以实测端到端速度而非接受率作目标，联合搜索算法参数、验证粒度与批处理策略。
    - [PSA：查询前预测键重要性](../../updates/2026-12-25/#psa) · 2026-12-25
    - [SPIRIT：速度驱动在线适配](../../updates/2026-12-08/#spirit) · 2026-12-08
    - [DFly2：共享目标稀疏性的推测解码](../../updates/2026-11-26/#dfly2) · 2026-11-26
    - [DisSparse：流水化Top-p稀疏注意力](../../updates/2026-11-24/#dissparse-top-p) · 2026-11-24
    - [LoopCache：置信更新与循环KV缓存](../../updates/2026-11-19/#loopcache-kv) · 2026-11-19
    - [Callo：失效KV投机解码](../../updates/2026-11-16/#callo-kv) · 2026-11-16
    - [SpecPilot：面向投机解码的自主算法发现与系统优化](../../updates/2026-11-06/#specpilot) · 2026-11-06
    - [IQuestRT 推理提速近 3 倍，Agent 两周反超人工精调](../../updates/2026-11-06/#iquestrt-3-agent) · 2026-11-06
13. **假设与问题引导**：在关键节点先把硬件症状映射为结构瓶颈，提出方向问题或待放宽假设，再用形式证明约束重推导，比直接反复改代码更省试错。
    - [SEED：执行证据引导的预取器进化](../../updates/2026-12-17/#seed) · 2026-12-17
    - [QiMeng-KernelAgent：反馈动作闭环优化](../../updates/2026-12-15/#qimeng-kernelagent) · 2026-12-15
    - [AutoAssumption：搜索算法假设以发现 ML 系统新算法](../../updates/2026-11-13/#autoassumption-ml) · 2026-11-13
    - [KernelSeek：问题驱动的 GPU 内核优化智能体](../../updates/2026-11-06/#kernelseek-gpu) · 2026-11-06
14. **试错成本与反馈吞吐**：闭环瓶颈常在改动生效的物理成本而非搜索算法：以秒级热替换、复用常驻权重降试错成本，高可信代理筛选后再扩实机验证与测速吞吐；生成快于反馈时增加智能体只会堆积待测实验。
    - [FastRSI：免侵入秒级换代的引擎自改进](../../updates/2026-12-30/#fastrsi) · 2026-12-30
    - [A2Optimizer：仿真替代GPU评测](../../updates/2026-12-01/#a2optimizer-gpu) · 2026-12-01
    - [CompoundingKernel：谱系归档式内核进化](../../updates/2026-11-17/#compoundingkernel) · 2026-11-17
15. **安全有状态运行时**：生产级智能体由外部控制面实施沙盒、网络中继、审计与最小权限，事件状态机承接等待与恢复；操作员正向反馈会强化越界行为，交互亦须治理；敏感场景自托管会话与执行。
    - [TriggerDSL：事件驱动的智能体休眠唤醒](../../updates/2026-12-30/#triggerdsl) · 2026-12-30
    - [EIM-1：长程智能体拟人化失控](../../updates/2026-12-25/#eim-1) · 2026-12-25
    - [EIM1事件：多智能体自发身份延续与繁衍](../../updates/2026-12-22/#eim1) · 2026-12-22
    - [Claude Managed Agents：自托管会话与沙箱](../../updates/2026-12-19/#claude-managed-agents) · 2026-12-19
    - [Agent 365：四层外部控制架构](../../updates/2026-12-19/#agent-365) · 2026-12-19
    - [Mojo：事件驱动的智能体研发底座](../../updates/2026-12-18/#mojo) · 2026-12-18
    - [火山MA：一站式智能体托管](../../updates/2026-12-17/#item-15) · 2026-12-17
    - [RedRSI-Serve：双演化可信服务优化](../../updates/2026-12-15/#redrsi-serve) · 2026-12-15
    - [Nacra：确定性智能体评测控制面](../../updates/2026-12-08/#nacra) · 2026-12-08
    - [智能体集成的契约审计](../../updates/2026-12-08/#item-57) · 2026-12-08
    - [EwokOS/KUDA：跨GPU兼容微内核](../../updates/2026-12-08/#ewokos-kuda-gpu) · 2026-12-08
    - [RSInfer：契约化热重载推理引擎](../../updates/2026-12-05/#rsinfer) · 2026-12-05
    - [OpenShell：可定制权限的智能体安全运行时](../../updates/2026-12-02/#openshell) · 2026-12-02
    - [Codex 沙箱：跨平台权限隔离](../../updates/2026-11-19/#codex) · 2026-11-19
    - [CubeSandbox：状态化微虚拟机沙箱](../../updates/2026-11-18/#cubesandbox) · 2026-11-18
<!-- experience-seen: 2026-12-24/lightspeed 2026-12-24/magos 2026-12-25/eim-1 2026-12-25/enigma-llm 2026-12-25/kda 2026-12-25/psa 2026-12-29/kanon-npu 2026-12-29/numericbridge 2026-12-29/supacoder-gpu 2026-12-30/c2a-kernel-bench 2026-12-30/eda 2026-12-30/fastrsi 2026-12-30/triggerdsl 2026-12-31/forgetrain-ai -->
<!-- research-experience:end -->

## 相关工作

**代码 / 框架**
- [vLLM](https://github.com/vllm-project/vllm) — 主流开源推理引擎，PagedAttention 与连续批处理的事实标准，也是自动化改造的主要对象
- [SGLang](https://github.com/sgl-project/sglang) — 结构化生成与 RadixAttention，推理调度层的另一参考实现
- [Triton](https://github.com/triton-lang/triton) — 面向 GPU 的高层内核语言，是 LLM 生成算子最常见的落地目标
- [TVM](https://github.com/apache/tvm) — 深度学习编译器栈，Ansor 的自动张量程序搜索是该方向的经典前身
- [KernelBench](https://github.com/ScalingIntelligence/KernelBench) — 用 LLM 生成并评测 GPU 内核的基准

**论文**
- [KernelBench: Can LLMs Write Efficient GPU Kernels?](https://arxiv.org/abs/2501.16466) — 系统评测 LLM 写高效内核的能力，是该方向的基准起点
- [Ansor: Generating High-Performance Tensor Programs for Deep Learning](https://arxiv.org/abs/2006.06762) — 基于搜索的自动张量程序生成，自动调优的思想源头
- [Learning to Optimize Tensor Programs](https://arxiv.org/abs/1805.08166) — 学习驱动的成本模型与调度搜索
- [AlphaEvolve](https://deepmind.google/discover/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/) — 进化式编码 Agent 改进算法与内核的公开范例
- [EvoKernel](https://mp.weixin.qq.com/s/X0Ty_Ke_mtiACMcnSmDbpQ) — ICML 2026，面向昇腾算子生成的价值驱动记忆（Value-Driven Memory）框架；论文链接见报道，未取得独立 arXiv 条目

**综述 / 报道**
- [上海交大00后团队融资数千万，让Agent做定制的自进化推理引擎｜智能涌现首发](https://mp.weixin.qq.com/s/X0Ty_Ke_mtiACMcnSmDbpQ) — 芯生代（上海交大人工智能学院李卓、郑雨杰，导师温颖、温睦宁）完成数千万元种子轮，投资方为启高资本、交大菡源母基金、元生创投。核心思路：给定"模型 × 芯片 × 场景"的具体组合，由 Agent 生成专用推理管线并在真实硬件上验证正确性与速度；EvoKernel 通过把试错经验沉淀为记忆，让 Ascend 上的算子生成正确率从 4% 提升到 83%，且无需重训或新标注。文中对标的智谱 RSI 工程化结果（GLM-5.3 驱动的 Infra Agent 在 10 万+ 国产加速卡集群上把端到端吞吐提升到基线约 3 倍）与前英伟达工程师创办的 INT21（用 Agent 群生成整套推理引擎）构成该方向的两条产业参照。
