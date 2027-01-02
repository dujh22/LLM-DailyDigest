+++
title = 'NewModel'
proposer = '杜晋华'
since = '2026-10-21'
date = 2026-10-21T00:00:00+08:00
draft = false
toc = true
+++

# NewModel

> 研究方向：**新模型**——基础模型新版本、新架构与新训练范式的跟踪与剖析，关注"模型本身变了什么"，而非某个自进化机制。

## 研究范畴

新模型（new model watch）是本站的横向跟踪方向，与各 `*Evolve` 方向互补：`*Evolve` 关心"如何让模型自己变强"的方法论，NewModel 关心"新发布的模型在架构、数据、训练配方与能力边界上到底改了什么"。本方向涵盖：开源与闭源基础模型的新版本（通用 / 推理 / 多模态 / 小尺寸端侧）、注意力与序列建模架构创新（线性注意力、稀疏注意力、混合 Mamba-Transformer、循环记忆层）、MoE 稀疏化与专家路由设计、训练配方与优化器（数据配比、课程、Muon 类二阶优化、长上下文训练）、推理模型的后训练范式（RLVR、可验证奖励、测试时扩展），以及扩散语言模型等非自回归路线的进展。社区关注的核心问题包括：新架构的收益能否在同等算力下复现、benchmark 分数与真实能力之间的落差、开源权重与训练细节披露的不对称、模型谱系与蒸馏关系难以追溯，以及新模型发布节奏下如何做有效的横向对比而非简单刷榜。

## 研究挑战

- 可比性缺失：不同模型的评测口径、提示模板、思维链预算与工具权限差异极大，分数不可直接横比。
- 复现成本高：新架构的收益往往依赖未披露的训练数据与算力规模，小规模复现结论常与论文不一致。
- 能力归因困难：架构改动、数据配比与后训练策略同时变化，难以判断收益来自哪一项。
- 过拟合榜单：benchmark 污染与针对性优化使新模型的真实增量被高估。
- 披露不对称：闭源模型只给分数不给细节，开源模型常缺训练配方，横向分析只能停在表面。
- 长上下文与新架构的工程落地：稀疏 / 线性注意力在训练侧可行，但推理框架支持与吞吐收益未必同步。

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
1. **混合长上下文架构**：混合长上下文宜用循环状态或递归树摘要管全局、局部注意力保精度，并以信息屏障验证真实记忆；树摘要缓存近恒定，但长输入外推须复测。全注意力递归化须扩状态并复测推理；递归层双向并行须解耦上下文与状态更新、草稿入旁路。
   - [QuadScan：四叉前缀树替代全局注意力](../../updates/2026-12-30/#quadscan) · 2026-12-30
   - [MKA：训练期纠偏保护早期写入](../../updates/2026-12-26/#mka) · 2026-12-26
   - [HALO：混合模型的块扩散并行生成](../../updates/2026-12-22/#halo) · 2026-12-22
   - [Kwen：后训练模型定长递归化](../../updates/2026-12-19/#kwen) · 2026-12-19
   - [FFM：因式分解快速记忆](../../updates/2026-12-19/#ffm) · 2026-12-19
   - [CW-KDN：协方差白化递归记忆](../../updates/2026-12-15/#cw-kdn) · 2026-12-15
   - [Clocked HRM：双时标分层推理](../../updates/2026-12-15/#clocked-hrm) · 2026-12-15
   - [Attention Spoils Recurrence：反转注意力与递归记忆角色](../../updates/2026-12-15/#attention-spoils-recurrence) · 2026-12-15
   - [CausalViT：恒定记忆因果视觉编码](../../updates/2026-12-11/#causalvit) · 2026-12-11
   - [SCALE：分数自适应稀疏索引](../../updates/2026-12-09/#scale) · 2026-12-09
   - [PickPack：稀疏注意力扩展百万上下文](../../updates/2026-12-05/#pickpack) · 2026-12-05
   - [Hybrid-Recast：低成本混合架构改造](../../updates/2026-12-05/#hybrid-recast) · 2026-12-05
   - [Ark：逐词元注意力核路由](../../updates/2026-12-05/#ark) · 2026-12-05
   - [PheromoneLM：岭回归高阶绑定记忆](../../updates/2026-12-03/#pheromonelm) · 2026-12-03
   - [混合语言模型：循环写键、注意力读值](../../updates/2026-12-03/#item-54) · 2026-12-03
   - [Sparse Transformer：稀疏注意力平均情形下界](../../updates/2026-12-02/#sparse-transformer) · 2026-12-02
   - [MeT：独立扩展视觉记忆](../../updates/2026-12-02/#met) · 2026-12-02
   - [Stiefel-Tucker Memory：四维立方核快权重记忆](../../updates/2026-12-01/#stiefel-tucker-memory) · 2026-12-01
   - [STEPQuant：时空联合状态量化](../../updates/2026-12-01/#stepquant) · 2026-12-01
   - [Fast Weights Recurrent Transformer：门控精炼固定KV记忆](../../updates/2026-12-01/#fast-weights-recurrent-transformer-kv) · 2026-12-01
   - [Stable Gated DeltaNet-2：对称擦除稳定循环状态](../../updates/2026-11-28/#stable-gated-deltanet-2) · 2026-11-28
   - [定向监督激活线性注意力召回](../../updates/2026-11-28/#item-23) · 2026-11-28
   - [SWGDN：滑窗增强键值更新](../../updates/2026-11-26/#swgdn) · 2026-11-26
   - [SSA：上下文依赖记忆保留](../../updates/2026-11-26/#ssa) · 2026-11-26
   - [Integral DeltaNet：双状态自适应记忆](../../updates/2026-11-25/#integral-deltanet) · 2026-11-25
   - [MemT-1.0-Pro：记忆原生模型](../../updates/2026-11-24/#memt-1-0-pro) · 2026-11-24
   - [MemOnce：稀疏解码式可扩展记忆](../../updates/2026-11-23/#memonce) · 2026-11-23
   - [LRSA：分页索引式稀疏注意力](../../updates/2026-11-23/#lrsa) · 2026-11-23
   - [Clover：循环记忆增强块扩散](../../updates/2026-11-20/#clover) · 2026-11-20
   - [Toaster：目标传播式非线性记忆](../../updates/2026-11-19/#toaster) · 2026-11-19
   - [KRA：协方差引导选择性遗忘](../../updates/2026-11-19/#kra) · 2026-11-19
   - [MovieRoll：长视频滚动生成框架](../../updates/2026-11-18/#movieroll) · 2026-11-18
   - [Bilateral Log-Linear Attention：双锚点层级注意力](../../updates/2026-11-17/#bilateral-log-linear-attention) · 2026-11-17
   - [UniSpark：面向多模态理解与生成的混合注意力模型](../../updates/2026-11-14/#unispark) · 2026-11-14
   - [文心 5.5 Flash Preview 发布：升级游戏开发与 3D 建模能力](../../updates/2026-11-13/#5-5-flash-preview-3d) · 2026-11-13
   - [Looped CED：零轮次 KV 增长的递归深度架构](../../updates/2026-11-12/#looped-ced-kv) · 2026-11-12
   - [Muir：敏感度分配门控与匹配滤波读出的线性注意力](../../updates/2026-11-08/#muir) · 2026-11-08
   - [百度开源稀疏 MoE 基座模型 ERNIE-5.5-Flash-Base](../../updates/2026-11-08/#moe-ernie-5-5-flash-base) · 2026-11-08
   - [E-Gaborformer：结合 Gabor 卷积与 Delta 记忆的严格因果语音识别器](../../updates/2026-11-08/#e-gaborformer-gabor-delta) · 2026-11-08
   - [递归稀疏注意力：以对数成本外推至百万词元](../../updates/2026-11-06/#item-22) · 2026-11-06
   - [Anchor：跨层循环状态增强长上下文检索](../../updates/2026-11-06/#anchor) · 2026-11-06
   - [SEED：浅层编码生成深层记忆](../../updates/2026-11-05/#seed) · 2026-11-05
   - [Mistral Large 4 开放权重并发布技术报告](../../updates/2026-11-04/#mistral-large-4) · 2026-11-04
   - [循环语言模型量化比想象中更容易：LoReS 状态量化](../../updates/2026-11-03/#lores) · 2026-11-03
   - [Falcon快速权重注意力实现持续学习](../../updates/2026-11-02/#falcon) · 2026-11-02
   - [长上下文混合架构：线性注意力与滑窗注意力的协同机制](../../updates/2026-11-01/#item-11) · 2026-11-01
   - [文心 Unlimited OCR 2 开源：KV 缓存降低 96%](../../updates/2026-10-29/#unlimited-ocr-2-kv-96) · 2026-10-29
2. **模型看有效算力**：评估大模型应看激活参数、每Token计算、通信、缓存与全任务成本；多视角宜由轻量专家压缩为任务条件，避免重复通过主干。
   - [循环收益来自计算扩展非参数复用](../../updates/2027-01-02/#item-3) · 2027-01-02
   - [GLM-5.4：循环架构开源旗舰](../../updates/2026-12-24/#glm-5-4) · 2026-12-24
   - [Muse Glimmer 1.5：单卡本地智能体模型](../../updates/2026-12-19/#muse-glimmer-1-5) · 2026-12-19
   - [Gemini Helium：多代理游戏测修闭环](../../updates/2026-12-19/#gemini-helium) · 2026-12-19
   - [PixVerse-Omni：稀疏全模态长视频生成](../../updates/2026-12-18/#pixverse-omni) · 2026-12-18
   - [Mistral 5：稀疏激活开放权重预览](../../updates/2026-12-18/#mistral-5) · 2026-12-18
   - [MSA2：硬件感知稀疏注意力](../../updates/2026-12-17/#msa2) · 2026-12-17
   - [Edge-Expert VLA：轻量专家多视角集成](../../updates/2026-12-17/#edge-expert-vla) · 2026-12-17
   - [SinkRound：注意力汇点学习舍入](../../updates/2026-12-15/#sinkround) · 2026-12-15
   - [SDA：通道分组衰减门控](../../updates/2026-12-09/#sda) · 2026-12-09
   - [MSA2：软硬件协同稀疏注意力](../../updates/2026-12-08/#msa2) · 2026-12-08
   - [MiniMax-M4：受限算力下协同扩展](../../updates/2026-12-08/#minimax-m4) · 2026-12-08
   - [MiniMax M4：国产芯软硬协同扩展](../../updates/2026-12-04/#minimax-m4) · 2026-12-04
   - [LFM3：硬件协同原生多模态](../../updates/2026-12-03/#lfm3) · 2026-12-03
   - [GMoE：分组路由专家混合](../../updates/2026-12-03/#gmoe) · 2026-12-03
   - [Ergo：开放权重智能体编程](../../updates/2026-12-03/#ergo) · 2026-12-03
   - [cuDNN Linear Attention：持久融合线性注意力](../../updates/2026-12-03/#cudnn-linear-attention) · 2026-12-03
   - [Step 5：智能与Token效率双提升](../../updates/2026-12-02/#step-5-token) · 2026-12-02
   - [Direct Access Attention：整数寻址式注意力](../../updates/2026-12-02/#direct-access-attention) · 2026-12-02
   - [Step 5：低Token高智能](../../updates/2026-12-01/#step-5-token) · 2026-12-01
   - [Xing4.1-Preview：昇腾集群协同训练](../../updates/2026-11-29/#xing4-1-preview) · 2026-11-29
   - [AliceAI-Foundation：混合注意力稀疏基座](../../updates/2026-11-26/#aliceai-foundation) · 2026-11-26
   - [Beam：稀疏MoE高效推理](../../updates/2026-11-20/#beam-moe) · 2026-11-20
   - [K2-Horizon：全流程开放模型舰队](../../updates/2026-11-18/#k2-horizon) · 2026-11-18
   - [Qwen4-Max：稀疏长上下文高效推理](../../updates/2026-11-17/#qwen4-max) · 2026-11-17
   - [混元4 Flash：稀疏激活降本提速](../../updates/2026-11-17/#4-flash) · 2026-11-17
   - [Qwen4 Max：性能成本双优化](../../updates/2026-11-16/#qwen4-max) · 2026-11-16
   - [Hy4 flash：百万上下文低价推理](../../updates/2026-11-16/#hy4-flash) · 2026-11-16
   - [文心 5.5 Flash Preview 发布：升级游戏开发与 3D 建模能力](../../updates/2026-11-13/#5-5-flash-preview-3d) · 2026-11-13
   - [美团开源万亿参数长程智能体模型 LongCat-2.5](../../updates/2026-11-12/#longcat-2-5) · 2026-11-12
   - [百度开源稀疏 MoE 基座模型 ERNIE-5.5-Flash-Base](../../updates/2026-11-08/#moe-ernie-5-5-flash-base) · 2026-11-08
   - [蚂蚁百灵发布原生多模态模型 Ling-3.2-flash](../../updates/2026-11-08/#ling-3-2-flash) · 2026-11-08
   - [Thinking Machines Lab 发布 Inkling 2 Small，计划开放 Apache 2.0 权重](../../updates/2026-11-06/#thinking-machines-lab-inkling-2-small-ap) · 2026-11-06
   - [百度开源文心5.5 Flash Base，同尺寸多基准达 SOTA](../../updates/2026-11-06/#5-5-flash-base-sota) · 2026-11-06
   - [腾讯发布混元Hy4：原生视觉与长程Agent能力升级](../../updates/2026-11-05/#hy4-agent) · 2026-11-05
   - [Mistral Large 4 开放权重并发布技术报告](../../updates/2026-11-04/#mistral-large-4) · 2026-11-04
   - [美团发布原生多模态模型 LongCat-2.5](../../updates/2026-11-04/#longcat-2-5) · 2026-11-04
   - [Mistral发布万亿参数开放权重模型Large 4](../../updates/2026-10-31/#mistral-large-4) · 2026-10-31
   - [Mistral 开放 1T 参数旗舰模型 Large 4 权重](../../updates/2026-10-30/#mistral-1t-large-4) · 2026-10-30
   - [扩散智能发布350亿参数Agent模型Clover-35B-A3B](../../updates/2026-10-30/#350-agent-clover-35b-a3b) · 2026-10-30
   - [蚂蚁百灵开源面向 Personal Agent 的 Ling-3.1-flash-1019](../../updates/2026-10-29/#personal-agent-ling-3-1-flash-1019) · 2026-10-29
3. **动态分配推理计算**：低延迟模型按输入、词元、步骤或任务时长动态分配计算，并行独立工具调用。流式分测首包延迟与流畅度，长任务拆前台与异步后台。全双工须在训练期原生对齐听、说、思、行于统一因果时间轴，胜过语音壳+后台模型拼装与逐模块提速，免实时模态拖累图文推理。
   - [MiniCPM-o 5.5：端侧原生全双工智能体](../../updates/2026-12-31/#minicpm-o-5-5) · 2026-12-31
   - [LLaDA3.0-Live：全双工语音对话与任务委派](../../updates/2026-12-30/#llada3-0-live) · 2026-12-30
   - [LIVoice-Simul：读写决策式流式语音翻译](../../updates/2026-12-19/#livoice-simul) · 2026-12-19
   - [StreamJIT：双工推理提前备答](../../updates/2026-12-15/#streamjit) · 2026-12-15
   - [GPT-6.3 Astra：原生音视频与持续推理](../../updates/2026-12-15/#gpt-6-3-astra) · 2026-12-15
   - [DeepSeek V4.1-Flash-1214：并行工具调用提速](../../updates/2026-12-15/#deepseek-v4-1-flash-1214) · 2026-12-15
   - [GPT-6.3 Astra：持久自主执行](../../updates/2026-12-13/#gpt-6-3-astra) · 2026-12-13
   - [GPT-6.3 Astra：原生音视频与持续执行](../../updates/2026-12-12/#gpt-6-3-astra) · 2026-12-12
   - [Sophon-Realtime v2：主播—制片人边想边说](../../updates/2026-12-10/#sophon-realtime-v2) · 2026-12-10
   - [Sage-Interaction：异步前后台任务委派](../../updates/2026-12-03/#sage-interaction) · 2026-12-03
   - [LeanWAM：稀疏深度路由想象](../../updates/2026-12-03/#leanwam) · 2026-12-03
   - [Tractus：温控双模决策](../../updates/2026-12-02/#tractus) · 2026-12-02
   - [Dynamic Duos：无标签可靠性动态门控](../../updates/2026-12-01/#dynamic-duos) · 2026-12-01
   - [Yggdrasil：树路由循环专家](../../updates/2026-11-28/#yggdrasil) · 2026-11-28
   - [DyLoMo-DiT：动态循环稀疏专家](../../updates/2026-11-27/#dylomo-dit) · 2026-11-27
   - [LoomFormer：逐词元动态重连电路](../../updates/2026-11-26/#loomformer) · 2026-11-26
   - [GLiDE：推理蒸馏单遍决策](../../updates/2026-11-20/#glide) · 2026-11-20
   - [StepRefine：步数感知潜变量精炼](../../updates/2026-11-17/#steprefine) · 2026-11-17
   - [Karpo Decision：单次前向并行决策](../../updates/2026-11-17/#karpo-decision) · 2026-11-17
   - [LuthorSQL：单遍置信路由](../../updates/2026-11-16/#luthorsql) · 2026-11-16
   - [Gemini 4 Hydrogen：高效模型与动态路由](../../updates/2026-11-15/#gemini-4-hydrogen) · 2026-11-15
   - [Google 发布多模态决策模型 Gemini Decision 1](../../updates/2026-11-13/#google-gemini-decision-1) · 2026-11-13
   - [Google 发布 Gemini Decisions API：单次前向批量判断千题](../../updates/2026-11-12/#google-gemini-decisions-api) · 2026-11-12
   - [DriveFoundry：数据与模型协同演化的自动驾驶闭环框架](../../updates/2026-11-12/#drivefoundry) · 2026-11-12
   - [APEX：通过条件迁移实现少步流式视频生成](../../updates/2026-11-12/#apex) · 2026-11-12
   - [WeLM-Image：面向视觉智能的统一图像生成模型](../../updates/2026-11-08/#welm-image) · 2026-11-08
   - [Wave Forcing：光速级流式视频生成](../../updates/2026-11-04/#wave-forcing) · 2026-11-04
   - [OSWAM：单步动作生成的世界动作模型](../../updates/2026-11-03/#oswam) · 2026-11-03
   - [LOWN：证书引导视觉路由加速扩散视觉语言模型](../../updates/2026-10-31/#lown) · 2026-10-31
   - [扩散智能发布350亿参数Agent模型Clover-35B-A3B](../../updates/2026-10-30/#350-agent-clover-35b-a3b) · 2026-10-30
   - [GUI-JEPA：基于候选条件潜变量的移动端 GUI 智能体快速动作策略](../../updates/2026-10-29/#gui-jepa-gui) · 2026-10-29
4. **训练配方分步验证**：规模训练联动容量、数据难度、学习率与通信，早期检查点预测轨迹。数据配比由任务证据校准，离散梯度保留前向结构，信用分配覆盖交互延迟后果；后训练、脚手架与安全同栈，运营策略遵循须内建运行系统与执行框架而非提示词。
   - [HyperCLOVA X OMNI：面向真实服务的可控多模态智能体](../../updates/2026-12-31/#hyperclova-x-omni) · 2026-12-31
   - [Basil 1B：资源高效训练推理扩散语言模型](../../updates/2026-12-29/#basil-1b) · 2026-12-29
   - [ASM：显式调度取代隐式步长衰减](../../updates/2026-12-29/#asm) · 2026-12-29
   - [Agent-Venus：能力与安全协同的内生安全 MoE 智能体](../../updates/2026-12-25/#agent-venus-moe) · 2026-12-25
   - [Intellect-4：模型-脚手架联合后训练](../../updates/2026-12-22/#intellect-4) · 2026-12-22
   - [Lyncia-o1：交互强化学习咨询](../../updates/2026-12-19/#lyncia-o1) · 2026-12-19
   - [Apriel Agent：可验证任务驱动后训练](../../updates/2026-12-18/#apriel-agent) · 2026-12-18
   - [InnovatorVL-v2：全流程多模态数据策展](../../updates/2026-12-17/#innovatorvl-v2) · 2026-12-17
   - [N3-266B-Base：全语料管线级监督](../../updates/2026-12-15/#n3-266b-base) · 2026-12-15
   - [JoyAI-Retail-VL：电商原生多模态基础模型](../../updates/2026-12-12/#joyai-retail-vl) · 2026-12-12
   - [RFS：结构感知量化梯度估计](../../updates/2026-12-10/#rfs) · 2026-12-10
   - [ReLPO：共享势能信用分配](../../updates/2026-12-09/#relpo) · 2026-12-09
   - [Proact-VL2：开放式主动交互强化学习](../../updates/2026-12-05/#proact-vl2) · 2026-12-05
   - [FLUNG：离散感知语言流训练](../../updates/2026-12-05/#flung) · 2026-12-05
   - [AnyFlow 2.0：分布轨迹回归蒸馏](../../updates/2026-12-05/#anyflow-2-0) · 2026-12-05
   - [DiffusionPOND：分布匹配式在线强化学习](../../updates/2026-12-04/#diffusionpond) · 2026-12-04
   - [Universal Scaling Law：全程训练轨迹预测](../../updates/2026-12-02/#universal-scaling-law) · 2026-12-02
   - [SLAI T-Rex-V2：求解器闭环式运筹后训练](../../updates/2026-12-02/#slai-t-rex-v2) · 2026-12-02
   - [Sampler Drift：解耦采样漂移与学习误差](../../updates/2026-12-02/#sampler-drift) · 2026-12-02
   - [InfiX-V1：渐进式认知扩展训练](../../updates/2026-12-02/#infix-v1) · 2026-12-02
   - [Olmicro：混合循环架构小模型](../../updates/2026-12-01/#olmicro) · 2026-12-01
   - [Intern-Med：医学推理逐步信用分配](../../updates/2026-12-01/#intern-med) · 2026-12-01
   - [801：小闭环驱动前沿预训练](../../updates/2026-11-29/#801) · 2026-11-29
   - [Sage-Med：渐进训练扩展医学多模态](../../updates/2026-11-27/#sage-med) · 2026-11-27
   - [WeMM-Ecom：电商多模态混合思考](../../updates/2026-11-25/#wemm-ecom) · 2026-11-25
   - [金融小型决策模型：专业化坍缩与混合语料修复](../../updates/2026-11-06/#item-102) · 2026-11-06
   - [单一算法统一训练基础模型](../../updates/2026-11-01/#item-13) · 2026-11-01
   - [Mid-Training 综述：大模型中期训练的统一框架](../../updates/2026-10-30/#mid-training) · 2026-10-30
5. **显式状态维持一致性**：长程交互与迭代生成应把身份、规则、关系、事件后果沉淀为可更新、可追溯或可执行的显式状态，并开放为可编程接口，世界模型可控性优先于画面逼真；持久写入与条件读取应分离约束。
   - [SeedWorld：可编程世界模型](../../updates/2026-12-30/#seedworld) · 2026-12-30
   - [JiT-World：对象框驱动即时世界](../../updates/2026-12-16/#jit-world) · 2026-12-16
   - [HiDream Video：因果绑定与可编程世界](../../updates/2026-12-16/#hidream-video) · 2026-12-16
   - [PyRUA-Coder 1.0：残差上下文代码控制](../../updates/2026-12-12/#pyrua-coder-1-0) · 2026-12-12
   - [Object Anchor：实例锚定视频渲染](../../updates/2026-12-12/#object-anchor) · 2026-12-12
   - [EdenLive：任意参考实时生成渲染](../../updates/2026-12-10/#edenlive) · 2026-12-10
   - [Code-Any-Shape：单图前馈三维程序生成](../../updates/2026-12-10/#code-any-shape) · 2026-12-10
   - [Vidu S3：实时交互式视频生成](../../updates/2026-12-09/#vidu-s3) · 2026-12-09
   - [Zoooo-WM：可玩社会世界建模](../../updates/2026-12-08/#zoooo-wm) · 2026-12-08
   - [PokéWorld：状态延续与成对滚动训练](../../updates/2026-12-08/#pok-world) · 2026-12-08
   - [EasySwitch：持久记忆式参考切换](../../updates/2026-12-08/#easyswitch) · 2026-12-08
   - [SWM2：地空一体城市智能体仿真](../../updates/2026-12-05/#swm2) · 2026-12-05
   - [fwDiT：跨步特征转发增强DiT](../../updates/2026-12-04/#fwdit-dit) · 2026-12-04
   - [DriveBlox：代码积木与实例级记忆](../../updates/2026-12-04/#driveblox) · 2026-12-04
   - [Semantic Forcing：语义演化驱动流式视频](../../updates/2026-12-02/#semantic-forcing) · 2026-12-02
   - [Mundo：可编辑场景程序世界模型](../../updates/2026-12-02/#mundo) · 2026-12-02
   - [MindMem：关系状态驱动记忆推理](../../updates/2026-12-01/#mindmem) · 2026-12-01
   - [π⁴：几何条件化运动建模](../../updates/2026-11-19/#item-10) · 2026-11-19
   - [Looki 发布第一视角多模态模型系列 Loom](../../updates/2026-11-14/#looki-loom) · 2026-11-14
   - [BirdDreams：联合透视与 BEV 视频生成的驾驶世界模型](../../updates/2026-11-14/#birddreams-bev) · 2026-11-14
   - [EvoWorld：生成式视频中的视野外世界演化](../../updates/2026-11-12/#evoworld) · 2026-11-12
   - [Wizard：智能体式实时操控任意游戏世界](../../updates/2026-11-03/#wizard) · 2026-11-03
   - [L3G-World：潜在3D高斯记忆驱动的实时无限世界生成](../../updates/2026-10-31/#l3g-world-3d) · 2026-10-31
   - [Hy-Nomas：自由形式交互式世界生成](../../updates/2026-10-29/#hy-nomas) · 2026-10-29
   - [Google DeepMind发布实时交互世界模型Genie 4](../../updates/2026-10-29/#google-deepmind-genie-4) · 2026-10-29
6. **先预测未来再决策**：具身控制中，先预测任务相关的未来特征或分层状态，再生成动作；未来视觉词元可稀疏更新并持续读取当前观测，避免在线生成完整视频。
   - [LeanWAM：稀疏深度路由想象](../../updates/2026-12-03/#leanwam) · 2026-12-03
   - [BirdDreams：联合透视与 BEV 视频生成的驾驶世界模型](../../updates/2026-11-14/#birddreams-bev) · 2026-11-14
   - [OSWAM：单步动作生成的世界动作模型](../../updates/2026-11-03/#oswam) · 2026-11-03
   - [HiFOR：动作引导世界锚定与分层前瞻的视觉-语言-动作模型](../../updates/2026-11-03/#hifor) · 2026-11-03
   - [PDRVLA：融合物理动力学表征的视觉-语言-动作模型](../../updates/2026-10-29/#pdrvla) · 2026-10-29
7. **具身训练需要闭环**：具身泛化应串联多世界、跨具身或虚实训练、真机评测与部署反馈，世界模型经可编程接口可兼作策略RL环境；数据侧优先质量、多样性与复用；控制侧用接近表达饱和的最小完备接口兼顾泛化和实时性。
   - [SeedWorld：可编程世界模型](../../updates/2026-12-30/#seedworld) · 2026-12-30
   - [Lento 1.0：最小完备接口驱动迁移](../../updates/2026-12-16/#lento-1-0) · 2026-12-16
   - [Lento 1.0：最小完备机器人接口](../../updates/2026-12-15/#lento-1-0) · 2026-12-15
   - [MiDiVLA：多尺度解耦潜在动作](../../updates/2026-12-12/#midivla) · 2026-12-12
   - [Kairos 3.2：可操控世界动作预训练](../../updates/2026-12-11/#kairos-3-2) · 2026-12-11
   - [Spirit v1.8：数据增效改写具身缩放](../../updates/2026-12-08/#spirit-v1-8) · 2026-12-08
   - [Motubrain 2.0：世界动作模型与可编辑框架](../../updates/2026-12-04/#motubrain-2-0) · 2026-12-04
   - [LightNav-0.5：程序化世界扩展导航](../../updates/2026-12-04/#lightnav-0-5) · 2026-12-04
   - [Motubrain 2.0：世界动作模型协同编排](../../updates/2026-11-28/#motubrain-2-0) · 2026-11-28
   - [英伟达开源 GR00T 2 机器人模型、硬件与十万小时数据](../../updates/2026-11-12/#gr00t-2) · 2026-11-12
   - [DriveFoundry：数据与模型协同演化的自动驾驶闭环框架](../../updates/2026-11-12/#drivefoundry) · 2026-11-12
   - [Open-HumanWAM：扩展人类与机器人经验的开放具身基础模型方案](../../updates/2026-11-08/#open-humanwam) · 2026-11-08
   - [智元发布具身智能模型 GO-3 Preview](../../updates/2026-11-02/#go-3-preview) · 2026-11-02
   - [Motubrain 2.0 开启 Physical AI 全流程训练直播](../../updates/2026-10-30/#motubrain-2-0-physical-ai) · 2026-10-30
   - [HuGe：基于自我中心经验的类人通用视觉-语言-动作模型](../../updates/2026-10-30/#huge) · 2026-10-30
8. **视觉词元重在预算**：视觉词元瓶颈在有效比特与路由而非离散化本身；因子化解耦细节、按码率自适应分块在完整覆盖下让预算匹配信息密度。视频编解码器的压缩代价即免费活跃度信号。
   - [LLaVA-OneVision-2.5：编解码器原生全帧率流式感知](../../updates/2026-12-26/#llava-onevision-2-5) · 2026-12-26
   - [PPVQ：重建梯度驱动全码学习](../../updates/2026-12-18/#ppvq) · 2026-12-18
   - [TileStream：码率引导的自适应分块](../../updates/2026-12-17/#tilestream) · 2026-12-17
   - [Qwen-Image-HD：分块自回归高清生成](../../updates/2026-11-26/#qwen-image-hd) · 2026-11-26
   - [G-STAR：组缩放 Token 容量实现深度压缩自回归图像生成](../../updates/2026-11-14/#g-star-token) · 2026-11-14
   - [dNaViT：离散编码作为通用视觉表征](../../updates/2026-11-12/#dnavit) · 2026-11-12
   - [SpecSlot：像素空间生成式 Transformer 的角色耦合分词](../../updates/2026-10-31/#specslot-transformer) · 2026-10-31
   - [离散视觉词元可实现语义无损的视觉表示](../../updates/2026-10-29/#item-28) · 2026-10-29
9. **潜态重在读写接口**：潜空间含有任务信息不等于下游会有效使用；应强化结构化读取，也可将轨迹与检索结果写入可编程潜上下文，以降低词元开销。
   - [ArcheOne-3D：指令引导三维物体定位](../../updates/2026-12-16/#archeone-3d) · 2026-12-16
   - [StruC：轮廓潜流式SVG生成](../../updates/2026-12-12/#struc-svg) · 2026-12-12
   - [Activation Contexts：可编程潜上下文](../../updates/2026-12-11/#activation-contexts) · 2026-12-11
   - [MetroMesh：几何锚定体素补全](../../updates/2026-12-10/#metromesh) · 2026-12-10
   - [UniGaussianGPT：语义感知的高斯场景续写](../../updates/2026-12-09/#unigaussiangpt) · 2026-12-09
   - [ManyUp：多视图三维特征上采样](../../updates/2026-12-09/#manyup) · 2026-12-09
   - [VLX-Decide：混合读出候选决策](../../updates/2026-12-08/#vlx-decide) · 2026-12-08
   - [LIFE-VLR：视觉潜态全周期优化](../../updates/2026-12-03/#life-vlr) · 2026-12-03
   - [V-JEPA-LM：反事实监督读取视频动态](../../updates/2026-11-17/#v-jepa-lm) · 2026-11-17
   - [JEPA 证明并改进柏拉图式表征假说](../../updates/2026-10-31/#jepa) · 2026-10-31
   - [GUI-JEPA：基于候选条件潜变量的移动端 GUI 智能体快速动作策略](../../updates/2026-10-29/#gui-jepa-gui) · 2026-10-29
10. **多模态统一共享接口**：统一或迁移多模态能力时，可共享骨干、潜空间、嵌入、对象或代码接口，或冻结主干、经可微潜桥挂载新模态，以零漂移验收规避容量竞争；师生表示不兼容时改在输出空间对齐。
    - [Skydive Duo：可微潜变量桥接实现零漂移多模态](../../updates/2026-12-29/#skydive-duo) · 2026-12-29
    - [π₁：动作视觉语言联合预训练](../../updates/2026-12-17/#item-19) · 2026-12-17
    - [WaveRL：波形桥接式语音蒸馏](../../updates/2026-12-15/#waverl) · 2026-12-15
    - [Qwen-Image-2.1：透明生成与缓存加速](../../updates/2026-12-15/#qwen-image-2-1) · 2026-12-15
    - [Qwen-SVG：纯代码统一多模态生成](../../updates/2026-12-12/#qwen-svg) · 2026-12-12
    - [WeMM-Embedding-Omni：全模态统一嵌入](../../updates/2026-12-11/#wemm-embedding-omni) · 2026-12-11
    - [SAMTok-v2：灵活提示对象分词器](../../updates/2026-12-11/#samtok-v2) · 2026-12-11
    - [Fuxi：冲突感知三级协调](../../updates/2026-12-10/#fuxi) · 2026-12-10
    - [Unified Continuous Diffusion：统一多模态扩散](../../updates/2026-12-09/#unified-continuous-diffusion) · 2026-12-09
    - [BLIP-3D：统一多输入三维生成](../../updates/2026-12-08/#blip-3d) · 2026-12-08
    - [WeGen2：原生像素统一创作](../../updates/2026-12-04/#wegen2) · 2026-12-04
    - [Beers：原生VLM像素生成](../../updates/2026-12-04/#beers-vlm) · 2026-12-04
    - [Youtu-VL 2.0：模态感知路由与记忆](../../updates/2026-12-01/#youtu-vl-2-0) · 2026-12-01
    - [S-Mind：空间令牌内化多视图几何](../../updates/2026-11-26/#s-mind) · 2026-11-26
    - [WeMM-Video：全模态音视频联合推理](../../updates/2026-11-21/#wemm-video) · 2026-11-21
    - [HiUni：共享骨干统一视觉能力](../../updates/2026-11-21/#hiuni) · 2026-11-21
    - [Sage S2.1 Flash：科学感知与可验证执行](../../updates/2026-11-18/#sage-s2-1-flash) · 2026-11-18
    - [书生·S2.1 Flash：统一表征与递归进化](../../updates/2026-11-17/#s2-1-flash) · 2026-11-17
    - [UniSpark：面向多模态理解与生成的混合注意力模型](../../updates/2026-11-14/#unispark) · 2026-11-14
    - [Duo v1：面向全双工交互的互惠世界模型](../../updates/2026-11-14/#duo-v1) · 2026-11-14
    - [WaveGen：基于内部频谱轨迹学习的端到端波形生成](../../updates/2026-11-12/#wavegen) · 2026-11-12
    - [LingBot-Touch：面向通用灵巧操作的异构触觉表征学习](../../updates/2026-11-12/#lingbot-touch) · 2026-11-12
    - [WeLM-Image：面向视觉智能的统一图像生成模型](../../updates/2026-11-08/#welm-image) · 2026-11-08
    - [Prism：统一多模态模型的双向自教学](../../updates/2026-11-06/#prism) · 2026-11-06
    - [NEO-VLA：从像素到动作的原生视觉-语言-动作策略](../../updates/2026-11-06/#neo-vla) · 2026-11-06
    - [Multimodal Flow：全连续统一语言与视觉建模](../../updates/2026-11-06/#multimodal-flow) · 2026-11-06
    - [美团发布原生多模态模型 LongCat-2.5](../../updates/2026-11-03/#longcat-2-5) · 2026-11-03
    - [Apriel Voice 27B Preview：统一语音推理与工具调用的开放模型](../../updates/2026-11-03/#apriel-voice-27b-preview) · 2026-11-03
    - [Youtu-Parsing-Omni：统一编码器与模式的全模态解析器](../../updates/2026-10-31/#youtu-parsing-omni) · 2026-10-31
    - [AMBIT：基于可执行计划与自蒸馏 Transfusion 的空间音频生成编辑](../../updates/2026-10-29/#ambit-transfusion) · 2026-10-29
11. **文档解析分层优化**：超长文档先在视觉编码阶段双向融合相邻页，再用稀疏注意力和分块解码控内存；优化少量检索头定位证据，并筛除不可信结果。
    - [DocSEAM：双向跨页视觉编码](../../updates/2026-11-27/#docseam) · 2026-11-27
    - [MLLM 检索头的跨模态机制与优化](../../updates/2026-10-31/#mllm) · 2026-10-31
    - [面壁智能开源 MiniCPM-OCR 高效可信文档解析模型](../../updates/2026-10-30/#minicpm-ocr) · 2026-10-30
    - [文心 Unlimited OCR 2 开源：KV 缓存降低 96%](../../updates/2026-10-29/#unlimited-ocr-2-kv-96) · 2026-10-29
12. **任务化决策直出**：边界明确的任务上，跳过解码、评分头或动作头直出，配专用数据、置信校准与弃权，小模型或冻结骨干外挂头均低延迟近大模型；少类别任务只改词表行，选项任务查格式、克隆不变性与跨数据稳定性；多题单token决策可在同一权重下用共享前缀掩码并行、单题保留双向注意力，免为效率牺牲双向建模精度。
    - [SingVL-S1：单token决策与共享前缀并行推理](../../updates/2026-12-31/#singvl-s1-token) · 2026-12-31
    - [APUS-Reflex4-10M：零思维链双通路决策架构](../../updates/2026-12-29/#apus-reflex4-10m) · 2026-12-29
    - [SenseNova-Decision-4B：跳过解码直出动作](../../updates/2026-12-24/#sensenova-decision-4b) · 2026-12-24
    - [Nemotron 3.5 Decision：单次前向概率决策](../../updates/2026-12-17/#nemotron-3-5-decision) · 2026-12-17
    - [LingDT-Decision-Extract：统一多粒度决策学习](../../updates/2026-12-17/#lingdt-decision-extract) · 2026-12-17
    - [jina-decision-v1：无生成闭式决策](../../updates/2026-12-17/#jina-decision-v1) · 2026-12-17
    - [OpenOCRv2：异构共识数据引擎](../../updates/2026-12-16/#openocrv2) · 2026-12-16
    - [Nemotron 3.5 Decision：双模式开放决策模型](../../updates/2026-12-16/#nemotron-3-5-decision) · 2026-12-16
    - [Gemini Decision 2：多模态概率决策](../../updates/2026-12-16/#gemini-decision-2) · 2026-12-16
    - [SiliconCoder：知识树驱动芯片编程](../../updates/2026-12-15/#siliconcoder) · 2026-12-15
    - [Martelo-1：葡语选项概率直评](../../updates/2026-12-15/#martelo-1) · 2026-12-15
    - [aiXdecision-4B：软工专用决策引擎](../../updates/2026-12-12/#aixdecision-4b) · 2026-12-12
    - [Vectaix C1：双语化学推理融合](../../updates/2026-12-10/#vectaix-c1) · 2026-12-10
    - [RV-WSP：仅编辑类别词表行](../../updates/2026-12-09/#rv-wsp) · 2026-12-09
    - [Nullspan：零生成单遍结构提取](../../updates/2026-12-09/#nullspan) · 2026-12-09
    - [Manina-4B-HD-1.0：单次前向移动界面定位](../../updates/2026-12-05/#manina-4b-hd-1-0) · 2026-12-05
    - [Osler：开放医疗决策模型](../../updates/2026-12-01/#osler) · 2026-12-01
    - [LightDecision-1：置换等变概率决策](../../updates/2026-12-01/#lightdecision-1) · 2026-12-01
    - [Clone-Invariant Choice Heads：消除选项拆分偏差](../../updates/2026-12-01/#clone-invariant-choice-heads) · 2026-12-01
    - [PixelOne：搜索教师空间蒸馏](../../updates/2026-11-28/#pixelone) · 2026-11-28
    - [GLiDE：推理蒸馏单遍决策](../../updates/2026-11-20/#glide) · 2026-11-20
    - [Microsoft-Decision-1.1：校准置信度与弃权](../../updates/2026-11-18/#microsoft-decision-1-1) · 2026-11-18
    - [Karpo Decision：单次前向并行决策](../../updates/2026-11-17/#karpo-decision) · 2026-11-17
    - [LuthorSQL：单遍置信路由](../../updates/2026-11-16/#luthorsql) · 2026-11-16
    - [SteerDistill：闭环教师引导的 LLM 智能体量化](../../updates/2026-11-13/#steerdistill-llm) · 2026-11-13
    - [Meta 发布轻量级智能体模型 Muse Ember](../../updates/2026-11-12/#meta-muse-ember) · 2026-11-12
    - [Jais 3：面向阿拉伯语的开放智能体模型系列](../../updates/2026-11-12/#jais-3) · 2026-11-12
    - [Drex：迈向基础决策模型](../../updates/2026-11-08/#drex) · 2026-11-08
    - [Decision Models：可扩展且保留人类差异的经济代理](../../updates/2026-11-06/#decision-models) · 2026-11-06
    - [Zuse：面向欧洲语言的决策模型](../../updates/2026-11-05/#zuse) · 2026-11-05
    - [面壁智能开源 MiniCPM-OCR 高效可信文档解析模型](../../updates/2026-10-30/#minicpm-ocr) · 2026-10-30
    - [OXR 1.3B 开源：文档解析三榜第一并引入 RSI 训练](../../updates/2026-10-29/#oxr-1-3b-rsi) · 2026-10-29
    - [OpenAI 发布 GPT-6.1 Terra：电脑操作能力比肩 Astra，成本降至十分之一](../../updates/2026-10-29/#openai-gpt-6-1-terra-astra) · 2026-10-29
    - [Liquid AI 发布 6 款 LFM3 端侧模型，2B 视觉模型追平 12B](../../updates/2026-10-29/#liquid-ai-6-lfm3-2b-12b) · 2026-10-29
    - [GUI-JEPA：基于候选条件潜变量的移动端 GUI 智能体快速动作策略](../../updates/2026-10-29/#gui-jepa-gui) · 2026-10-29
13. **成果宣称分级采信**：厂商宣称、行为相似或未收敛实验不足以判定能力边界、权重继承或机制；能力边界可能来自厂商设限。基准分越过能力门槛即失去对真实任务的预测力，须复测任务与成本；架构归因固定压缩率；机器验证只保逻辑链，题面须另审。
    - [HyperCLOVA X OMNI：面向真实服务的可控多模态智能体](../../updates/2026-12-31/#hyperclova-x-omni) · 2026-12-31
    - [OpenAI强BSD猜想证明：合成算术上同调局部绕道](../../updates/2026-12-27/#openai-bsd) · 2026-12-27
    - [Claude 5.6：编程登顶与空间智能跃升](../../updates/2026-12-22/#claude-5-6) · 2026-12-22
    - [Ark：保留折叠式路由记忆](../../updates/2026-12-18/#ark) · 2026-12-18
    - [GPT-6.3 Astra：框架敏感的ARC新纪录](../../updates/2026-12-17/#gpt-6-3-astra-arc) · 2026-12-17
    - [FM-Pochi-32B：全流程开放数学推理](../../updates/2026-12-12/#fm-pochi-32b) · 2026-12-12
    - [EdgeRock-4B：恒定记忆混合推理审计](../../updates/2026-12-08/#edgerock-4b) · 2026-12-08
    - [MiniMax M4：千沙箱真实任务实测](../../updates/2026-12-05/#minimax-m4) · 2026-12-05
    - [Hy4：开放数学推理全栈](../../updates/2026-12-05/#hy4) · 2026-12-05
    - [Spanner：跨架构权重谱系度量](../../updates/2026-12-02/#spanner) · 2026-12-02
    - [Gemini 4 Neon：长流程智能体优化](../../updates/2026-11-26/#gemini-4-neon) · 2026-11-26
    - [前沿模型安全失控引发停发讨论](../../updates/2026-11-25/#item-29) · 2026-11-25
    - [Gemini 4 Neon：低成本高分推理](../../updates/2026-11-25/#gemini-4-neon) · 2026-11-25
    - [Hy4：百万上下文开放权重](../../updates/2026-11-21/#hy4) · 2026-11-21
    - [Gemini 4 Hydrogen：半量Token高分推理](../../updates/2026-11-21/#gemini-4-hydrogen-token) · 2026-11-21
    - [Hy4：原生多模态旗舰MoE](../../updates/2026-11-20/#hy4-moe) · 2026-11-20
    - [Xing 4：昇腾原生训推协同](../../updates/2026-11-18/#xing-4) · 2026-11-18
    - [微软 MAI 系列：高性价比专用模型矩阵](../../updates/2026-11-18/#mai) · 2026-11-18
    - [GPT-6.2 Astra：基准满分却实务失灵](../../updates/2026-11-18/#gpt-6-2-astra) · 2026-11-18
    - [Google DeepMind 发布 Gemini 4 Hydrogen](../../updates/2026-11-13/#google-deepmind-gemini-4-hydrogen) · 2026-11-13
    - [文心 5.5 Flash Preview 发布：升级游戏开发与 3D 建模能力](../../updates/2026-11-13/#5-5-flash-preview-3d) · 2026-11-13
    - [阿里发布Qwen4-Max预览版，升级编程与Agentic能力](../../updates/2026-11-12/#qwen4-max-agentic) · 2026-11-12
    - [Meta 发布轻量级智能体模型 Muse Ember](../../updates/2026-11-12/#meta-muse-ember) · 2026-11-12
    - [Claude Fable 5.2与Mythos 5.2发布：千智能体形式化费马大定理](../../updates/2026-11-12/#claude-fable-5-2-mythos-5-2) · 2026-11-12
    - [Thinking Machines Lab 发布 Inkling 2 Small，计划开放 Apache 2.0 权重](../../updates/2026-11-06/#thinking-machines-lab-inkling-2-small-ap) · 2026-11-06
    - [OpenAI 发布 GPT-6 Cyber 网络安全模型](../../updates/2026-11-06/#openai-gpt-6-cyber) · 2026-11-06
    - [Axion 1.0：简化训练的开放智能体基础模型](../../updates/2026-11-05/#axion-1-0) · 2026-11-05
    - [OpenAI GPT-6.2 Astra与Claude 5.5旗舰模型曝光](../../updates/2026-11-03/#openai-gpt-6-2-astra-claude-5-5) · 2026-11-03
    - [Google DeepMind 发布旗舰模型 Gemini 4 Carbon](../../updates/2026-10-30/#google-deepmind-gemini-4-carbon) · 2026-10-30
    - [Gemini 4 Carbon发布：强化长程编程、安全防御与成本效率](../../updates/2026-10-29/#gemini-4-carbon) · 2026-10-29
14. **结构化复用模型先验**：新任务或架构按结构差异复用基座；多档内存预算宜由一份MoE展开嵌套专家子集；仅投影变化时对齐同一实体潜表征，而非另造专用架构。蒸馏、后训练须贴近接收模型分布。
    - [Nested-MoE：嵌套专家族适配内存预算](../../updates/2026-12-24/#nested-moe) · 2026-12-24
    - [360°-JEPA：潜在射线对齐预测](../../updates/2026-12-17/#360-jepa) · 2026-12-17
    - [Sumeru-4B：熵保留式多教师蒸馏](../../updates/2026-12-16/#sumeru-4b) · 2026-12-16
    - [Post-Training Arithmetic：状态依赖式更新迁移](../../updates/2026-12-16/#post-training-arithmetic) · 2026-12-16
    - [Nanbeige4.3-3B：奖励加权在策略蒸馏](../../updates/2026-12-15/#nanbeige4-3-3b) · 2026-12-15
    - [LingSante-3.1-flash：探索式多教师在策略蒸馏](../../updates/2026-12-13/#lingsante-3-1-flash) · 2026-12-13
    - [CROSSBOW：冻结权重交叉门控精炼](../../updates/2026-12-11/#crossbow) · 2026-12-11
    - [Hybrid-Recast：低成本混合架构改造](../../updates/2026-12-05/#hybrid-recast) · 2026-12-05
    - [APT：冻结骨干的架构后训练](../../updates/2026-12-03/#apt) · 2026-12-03
    - [ARS-VLM：视觉对齐增强随机搜索](../../updates/2026-11-28/#ars-vlm) · 2026-11-28
    - [PMOPD：子空间保护式多教师蒸馏](../../updates/2026-11-25/#pmopd) · 2026-11-25
    - [Native LAM：世界模型提炼潜在动作](../../updates/2026-11-25/#native-lam) · 2026-11-25
    - [nanoAstra：语义动作建模与能力保持微调](../../updates/2026-11-25/#nanoastra) · 2026-11-25
    - [Don't Train It, Write It：智能体直写模型能力](../../updates/2026-11-24/#don-t-train-it-write-it) · 2026-11-24
    - [Structure Over Scale：结构化适配防秩坍缩](../../updates/2026-11-23/#structure-over-scale) · 2026-11-23
    - [DRIFT：可拆卸语言推理驾驶](../../updates/2026-11-20/#drift) · 2026-11-20
    - [ScaleVLA：前沿VLM驱动动作DiT](../../updates/2026-11-18/#scalevla-vlm-dit) · 2026-11-18
    - [Marimba：冻结ASR特征的语音决策](../../updates/2026-11-16/#marimba-asr) · 2026-11-16
    - [Open Vision Banana：全开放生成式视觉感知方案](../../updates/2026-11-14/#open-vision-banana) · 2026-11-14
    - [PACT：预填充到自回归的跨模型迁移](../../updates/2026-11-08/#pact) · 2026-11-08
    - [Zuse：面向欧洲语言的决策模型](../../updates/2026-11-05/#zuse) · 2026-11-05
    - [ReLift：将稠密三维跟踪转化为轨迹修复](../../updates/2026-11-03/#relift) · 2026-11-03
    - [FrameForge：借助视频基础模型先验统一图像生成](../../updates/2026-11-03/#frameforge) · 2026-11-03
15. **循环换深度即换算力**：循环收益来自逐词元计算扩展，参数绑定只省显存；递归深度是正交算力轴，共享计算须以递归时间为条件。按隐状态失败信号调深度，只买深度买不来静态知识，4–8轮饱和。
    - [R-DiT：递归深度作为算力扩展轴](../../updates/2027-01-02/#r-dit) · 2027-01-02
    - [循环收益来自计算扩展非参数复用](../../updates/2027-01-02/#item-3) · 2027-01-02
    - [GLM-5.4：开放循环架构旗舰权重](../../updates/2026-12-25/#glm-5-4) · 2026-12-25
    - [智谱Loop+RSI：循环换深度，自演化算成本](../../updates/2026-12-24/#loop-rsi) · 2026-12-24
    - [GLM-5.4：循环架构开源旗舰](../../updates/2026-12-24/#glm-5-4) · 2026-12-24
    - [EvoReasoner：隐状态几何专家级联](../../updates/2026-12-17/#evoreasoner) · 2026-12-17
    - [BCA：自更新缓存双向解码](../../updates/2026-12-15/#bca) · 2026-12-15
    - [LoopExit：预填充早退与缓存共享](../../updates/2026-12-13/#loopexit) · 2026-12-13
    - [LoopBit：低比特循环精炼](../../updates/2026-12-12/#loopbit) · 2026-12-12
    - [MiMiMo：专家绑定式循环架构](../../updates/2026-12-11/#mimimo) · 2026-12-11
    - [LT/FLT：跨循环更新揭示冻结KV瓶颈](../../updates/2026-12-09/#lt-flt-kv) · 2026-12-09
    - [Latent Depth Recursion：递归感知后训练](../../updates/2026-12-08/#latent-depth-recursion) · 2026-12-08
    - [Recurloop Transformer：深度词元双循环](../../updates/2026-12-05/#recurloop-transformer) · 2026-12-05
    - [DLA：跨循环KV分解压缩](../../updates/2026-12-03/#dla-kv) · 2026-12-03
    - [LoopTitan：解构参数重访增益](../../updates/2026-12-02/#looptitan) · 2026-12-02
    - [Altum：权重重写扩展循环深度](../../updates/2026-12-01/#altum) · 2026-12-01
    - [MoLT：KV记忆式循环复用](../../updates/2026-11-27/#molt-kv) · 2026-11-27
    - [Sleep：循环前向提升上下文适应](../../updates/2026-11-25/#sleep) · 2026-11-25
    - [Markovian Reasoning LLM：结构化状态缓存压缩](../../updates/2026-11-24/#markovian-reasoning-llm) · 2026-11-24
    - [Inkling2Mini：循环计算延长隐式推理](../../updates/2026-11-24/#inkling2mini) · 2026-11-24
    - [GLM-5.4：循环层扩展计算深度](../../updates/2026-11-24/#glm-5-4) · 2026-11-24
    - [WeMM-Video：全模态音视频联合推理](../../updates/2026-11-21/#wemm-video) · 2026-11-21
    - [DRIFT：可拆卸语言推理驾驶](../../updates/2026-11-20/#drift) · 2026-11-20
    - [MBT：并行分支与共享缓存](../../updates/2026-11-19/#mbt) · 2026-11-19
    - [Loopback Transformer：更新分流式残差循环](../../updates/2026-11-17/#loopback-transformer) · 2026-11-17
    - [KV Replay：跨迭代缓存复用](../../updates/2026-11-17/#kv-replay) · 2026-11-17
    - [Google DeepMind 发布 Gemini 4 Hydrogen](../../updates/2026-11-13/#google-deepmind-gemini-4-hydrogen) · 2026-11-13
    - [Looped CED：零轮次 KV 增长的递归深度架构](../../updates/2026-11-12/#looped-ced-kv) · 2026-11-12
    - [RELOAD：通过层循环扩展类型化决策模型推理](../../updates/2026-11-08/#reload) · 2026-11-08
    - [Dory1.0-4B：可循环的归一化 GPT](../../updates/2026-11-06/#dory1-0-4b-gpt) · 2026-11-06
    - [Concise-9B：去除推理轨迹中的冗余思考](../../updates/2026-11-06/#concise-9b) · 2026-11-06
    - [商汤开源循环架构模型 SenseNova Loop-9B-Preview](../../updates/2026-11-03/#sensenova-loop-9b-preview) · 2026-11-03
    - [LARC：统一多模态模型的连续空间潜在推理](../../updates/2026-11-03/#larc) · 2026-11-03
    - [Mistral发布万亿参数开放权重模型Large 4](../../updates/2026-10-31/#mistral-large-4) · 2026-10-31
<!-- experience-seen: 2026-12-26/llava-onevision-2-5 2026-12-26/mka 2026-12-27/openai-bsd 2026-12-29/apus-reflex4-10m 2026-12-29/asm 2026-12-29/basil-1b 2026-12-29/skydive-duo 2026-12-30/llada3-0-live 2026-12-30/quadscan 2026-12-30/seedworld 2026-12-31/hyperclova-x-omni 2026-12-31/minicpm-o-5-5 2026-12-31/singvl-s1-token 2027-01-02/item-3 2027-01-02/r-dit -->
<!-- research-experience:end -->

## 相关工作

**代码 / 框架 / 模型权重**
- [Qwen3](https://github.com/QwenLM/Qwen3) — 阿里通义千问开源系列，含稠密与 MoE 双路线及混合思考模式
- [DeepSeek-V3](https://github.com/deepseek-ai/DeepSeek-V3) — DeepSeek 开源 MoE 基础模型，MLA + 无辅助损失负载均衡
- [GLM-4](https://github.com/THUDM/GLM-4) — 智谱 GLM 系列开源权重与推理代码
- [vLLM](https://github.com/vllm-project/vllm) — 新模型落地推理的主流服务框架，新架构支持速度是事实上的可用性门槛
- [SGLang](https://github.com/sgl-project/sglang) — 高性能推理框架，常作为新模型论文的对拍基线

**论文**
- [The Llama 3 Herd of Models](https://arxiv.org/abs/2407.21783) — 开源模型少见的完整训练配方披露：数据、缩放律、后训练与长上下文分阶段策略
- [DeepSeek-V3 Technical Report](https://arxiv.org/abs/2412.19437) — MoE 架构 + MLA + FP8 训练，671B 总参数下激活参数控制
- [DeepSeekMoE: Towards Ultimate Expert Specialization in Mixture-of-Experts Language Models](https://arxiv.org/abs/2401.06066) — 细粒度专家切分与共享专家隔离
- [DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning](https://arxiv.org/abs/2501.12948) — 纯 RL 激发推理能力，并蒸馏回小模型
- [Qwen3 Technical Report](https://arxiv.org/abs/2505.09388) — 稠密 / MoE 统一系列与思考—非思考模式融合
- [Chameleon: Mixed-Modal Early-Fusion Foundation Models](https://arxiv.org/abs/2405.09818) — 早期融合的混合模态 token 化架构
- [Jamba: A Hybrid Transformer-Mamba Language Model](https://arxiv.org/abs/2403.19887) — Transformer 与 Mamba 层交错，兼顾长上下文效率与质量
- [Gated Linear Attention Transformers with Hardware-Efficient Training](https://arxiv.org/abs/2312.06635) — 门控线性注意力的硬件友好并行训练算法
- [Native Sparse Attention: Hardware-Aligned and Natively Trainable Sparse Attention](https://arxiv.org/abs/2502.11089) — 可原生训练、硬件对齐的稀疏注意力
- [Titans: Learning to Memorize at Test Time](https://arxiv.org/abs/2501.00663) — 测试时可学习的长期记忆模块，与注意力互补
- [Muon is Scalable for LLM Training](https://arxiv.org/abs/2502.16982) — 二阶优化器在大规模预训练上的可扩展性验证
- [Large Language Diffusion Models](https://arxiv.org/abs/2502.09992) — 扩散式语言模型在规模化下的可行性
- [s1: Simple test-time scaling](https://arxiv.org/abs/2501.19393) — 用 1000 条样本 + 预算强制实现测试时扩展

**综述 / 报道**
- [arXiv cs.CL / cs.LG 新提交](https://arxiv.org/list/cs.CL/recent) — 新模型类工作的高频来源，本站推荐系统的默认抓取源之一
