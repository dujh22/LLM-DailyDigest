+++
title = 'CacheEvolve'
proposer = '杜晋华'
since = '2026-10-21'
date = 2026-10-21T00:00:00+08:00
draft = false
toc = true
+++

# CacheEvolve

> 研究方向：**缓存自进化**——让推理记忆从"随长度线性膨胀"转向"固定预算下自适应取舍"，并自动学习记住什么、压缩什么、丢弃什么。

## 研究范畴

缓存自进化（cache self-evolution）把推理过程中的缓存看作可被模型自己学习管理的记忆资源。传统 KV Cache 每生成一个 token 就多存一份，上下文从 4K 涨到 256K，显存跟着翻几十倍，直接决定单卡能跑多少并发、单位 token 的算力成本，以及端侧与 Agent 场景是否可用。本方向涵盖三条技术线的融合：一是给单个 token 瘦身（MLA 类潜在注意力、KIVI 类低比特量化、TurboQuant 类随机旋转量化），二是改变注意力结构本身（Mamba / RWKV / Gated DeltaNet 等循环状态模型、滑动窗口注意力、混合层架构），三是把「记住什么」变成可学习的决策（缓存淘汰策略、可学习锚点库、按重要性打分的写入与合并机制）。社区关注的核心问题包括：固定内存下如何保住远处细节、淘汰策略如何从人工启发式升级为可学习策略、缓存预算如何与推理框架的调度 / 前缀复用协同、长上下文与长程 Agent 任务上如何评测真实收益而非只看困惑度，以及缓存管理与外部记忆、参数化记忆之间的分工边界。

## 研究挑战

- 容量与保真度的根本权衡：有界状态模型内存恒定但远距离回忆坍缩，全注意力保真但成本随长度线性增长，如何在中间地带稳定取到关键细节。
- 淘汰策略的自动化：H2O / SnapKV / 滑动窗口这类静态规则难以适配多样化负载，需要把"留下哪条记录"交给可学习的评分与写入机制。
- 关键信息识别本身是困难的：分不清哪些细节后续会被用到，压缩就会变成信息删除，且错误不可逆。
- 评测失真：needle-in-a-haystack 通过率高不代表多跳、状态更新、跨文档组合与变量绑定场景可用，需要更贴近真实任务的长上下文基准。
- 与推理基础设施的耦合：分页注意力、前缀缓存、连续批处理都以"缓存随长度增长"为前提设计，固定内存状态需要新的调度与容量规划模型。
- 确定性收益的兑现：内存预算可提前算清是工程价值核心，但需要模型、runtime 与硬件协同才能落地。
- 与 Agent 记忆系统的分工：哪些信息该留在缓存里、哪些该写入外部记忆、哪些该固化进参数，缺少统一框架。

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
1. **混合记忆分工**：长上下文用滑窗保局部、快慢循环承载全局，以结构锚点或内容记忆补检索；须防局部捷径，以因果干预和服务测量核验恒定记忆收益。树路由解耦容量与延迟，跨层状态须可重置。
   - [QuadScan：四叉前缀树替代全局注意力](../../updates/2026-12-30/#quadscan) · 2026-12-30
   - [Delta3R：面向流式三维重建的Delta记忆](../../updates/2026-12-22/#delta3r-delta) · 2026-12-22
   - [Kwen：后训练模型定长递归化](../../updates/2026-12-19/#kwen) · 2026-12-19
   - [混合语言模型：注意力与循环态记忆分工](../../updates/2026-12-19/#item-95) · 2026-12-19
   - [StreamDuo：互补式在策略自蒸馏](../../updates/2026-12-18/#streamduo) · 2026-12-18
   - [FaithKV：反捷径异构缓存协作](../../updates/2026-12-18/#faithkv) · 2026-12-18
   - [BeST：窗口外递归状态记忆](../../updates/2026-12-17/#best) · 2026-12-17
   - [Ledger：驱逐前写入定长账本](../../updates/2026-12-15/#ledger) · 2026-12-15
   - [CW-KDN：协方差白化递归记忆](../../updates/2026-12-15/#cw-kdn) · 2026-12-15
   - [Clocked HRM：双时标分层推理](../../updates/2026-12-15/#clocked-hrm) · 2026-12-15
   - [Attention Spoils Recurrence：反转注意力与递归记忆角色](../../updates/2026-12-15/#attention-spoils-recurrence) · 2026-12-15
   - [SGF：定长语义场与轨道召回](../../updates/2026-12-12/#sgf) · 2026-12-12
   - [CausalViT：恒定记忆因果视觉编码](../../updates/2026-12-11/#causalvit) · 2026-12-11
   - [EdgeRock-4B：恒定记忆混合推理审计](../../updates/2026-12-08/#edgerock-4b) · 2026-12-08
   - [Ark：逐词元注意力核路由](../../updates/2026-12-05/#ark) · 2026-12-05
   - [PRISM：递归隐式流记忆](../../updates/2026-12-03/#prism) · 2026-12-03
   - [混合语言模型：循环写键、注意力读值](../../updates/2026-12-03/#item-54) · 2026-12-03
   - [MeT：独立扩展视觉记忆](../../updates/2026-12-02/#met) · 2026-12-02
   - [Yggdrasil：树路由循环专家](../../updates/2026-11-28/#yggdrasil) · 2026-11-28
   - [SWGDN：滑窗增强键值更新](../../updates/2026-11-26/#swgdn) · 2026-11-26
   - [Motion Mamba 2.0：持久记忆式长时控制](../../updates/2026-11-25/#motion-mamba-2-0) · 2026-11-25
   - [Integral DeltaNet：双状态自适应记忆](../../updates/2026-11-25/#integral-deltanet) · 2026-11-25
   - [Clover：循环记忆增强块扩散](../../updates/2026-11-20/#clover) · 2026-11-20
   - [Bilateral Log-Linear Attention：双锚点层级注意力](../../updates/2026-11-17/#bilateral-log-linear-attention) · 2026-11-17
   - [UniSpark：面向多模态理解与生成的混合注意力模型](../../updates/2026-11-14/#unispark) · 2026-11-14
   - [Muir：敏感度分配门控与匹配滤波读出的线性注意力](../../updates/2026-11-08/#muir) · 2026-11-08
   - [E-Gaborformer：结合 Gabor 卷积与 Delta 记忆的严格因果语音识别器](../../updates/2026-11-08/#e-gaborformer-gabor-delta) · 2026-11-08
   - [Anchor：跨层循环状态增强长上下文检索](../../updates/2026-11-06/#anchor) · 2026-11-06
   - [长上下文混合架构：线性注意力与滑窗注意力的协同机制](../../updates/2026-11-01/#item-11) · 2026-11-01
   - [文心 Unlimited OCR 2 开源：KV 缓存降低 96%](../../updates/2026-10-29/#unlimited-ocr-2-kv-96) · 2026-10-29
2. **极限压缩学习编码**：极限压缩优先端到端学习编解码器并纳入任务损失；合并式闭式校正仅两词元精确、多词元合并退化快，高压缩率须以数据驱动学残差与低秩协方差校正。新知识偏移时，可用无标签答案词元重构梯度做测试时精炼。按查询重建仍须保留RoPE作用，避免重放历史。
   - [KV缓存合并：学习式注意力输出校正](../../updates/2026-12-29/#item-15) · 2026-12-29
   - [LinTree：层次树压缩常数成本推理](../../updates/2026-12-22/#lintree) · 2026-12-22
   - [测试时精炼：软压缩适应新知识](../../updates/2026-12-03/#item-68) · 2026-12-03
   - [MemOnce：稀疏解码式可扩展记忆](../../updates/2026-11-23/#memonce) · 2026-11-23
   - [GaugeRoPE：RoPE兼容潜态执行](../../updates/2026-11-17/#gaugerope-rope) · 2026-11-17
   - [Transformer-FSQ：离散潜变量实现极限 KV-Cache 压缩](../../updates/2026-11-12/#transformer-fsq-kv-cache) · 2026-11-12
   - [DCKV：混合语言模型提示词 KV Cache 的学习式变换编码](../../updates/2026-10-29/#dckv-kv-cache) · 2026-10-29
3. **冗余表示与重建**：免改基础权重时，优先用跨层共享基、低秩（共享可紧至每词元单码、各层只读深度局部切片，辅以冻结权重自蒸馏修复），或将层间依赖拆成静态权重项与激活动态项后重建；校准不能替代被删信息，组合方案须核算重建、通信与内核。
   - [The 2KB Token：跨层 KV 压缩为共享 2KB 码](../../updates/2026-12-25/#the-2kb-token-kv-2kb) · 2026-12-25
   - [RAPID：免训练近无损20倍KV缓存压缩](../../updates/2026-12-22/#rapid-20-kv) · 2026-12-22
   - [Page Parcels：无损推理内存压缩](../../updates/2026-12-16/#page-parcels) · 2026-12-16
   - [PrismCache：静动态分离式缓存压缩](../../updates/2026-12-15/#prismcache) · 2026-12-15
   - [KVCC：KV缓存优化编译](../../updates/2026-12-12/#kvcc-kv) · 2026-12-12
   - [Healing：跨层潜变量KV缓存压缩](../../updates/2026-12-11/#healing-kv) · 2026-12-11
   - [CalKV：联合校准缓存补偿](../../updates/2026-12-08/#calkv) · 2026-12-08
   - [AutoCache：智能体搜索前缀缓存压缩](../../updates/2026-12-05/#autocache) · 2026-12-05
   - [Gated DeltaNet：共享值基压缩循环状态](../../updates/2026-12-03/#gated-deltanet) · 2026-12-03
   - [cuDNN Linear Attention：持久融合线性注意力](../../updates/2026-12-03/#cudnn-linear-attention) · 2026-12-03
   - [KVSeal：无损压缩常驻KV缓存](../../updates/2026-12-01/#kvseal-kv) · 2026-12-01
   - [LoomKV：无损KV缓存分层压缩](../../updates/2026-11-25/#loomkv-kv) · 2026-11-25
   - [Gemma 4 K=V Cache：重叠视图单份缓存](../../updates/2026-11-19/#gemma-4-k-v-cache) · 2026-11-19
   - [KVPath：跨 Transformer 层连接键值表示](../../updates/2026-11-14/#kvpath-transformer) · 2026-11-14
   - [TraceKV：面向推理视觉语言模型的策略保持低秩 KV 缓存压缩](../../updates/2026-11-13/#tracekv-kv) · 2026-11-13
   - [SinkState：在线 SVD 压缩循环状态，加速混合 LLM 推理服务](../../updates/2026-11-12/#sinkstate-svd-llm) · 2026-11-12
   - [RidgeFill：免训练后层缓存填充加速 Prefill](../../updates/2026-11-12/#ridgefill-prefill) · 2026-11-12
   - [LowRAM：可组合的测试时 KV Cache 压缩](../../updates/2026-11-06/#lowram-kv-cache) · 2026-11-06
   - [BasisKV：面向通信优化与键路由的 Value 潜表示](../../updates/2026-11-06/#basiskv-value) · 2026-11-06
   - [SEED：浅层编码生成深层记忆](../../updates/2026-11-05/#seed) · 2026-11-05
4. **状态演化感知量化**：KV量化应按查询、RoPE几何、层与寿命混精，并以未来续写行为而非瞬时注意力校准；量化误差经缓存被后续块反复查询、逐块复合，校准预算应按对未来的传播影响分配而非均匀压低单块重建误差。键通道直流偏置主导旋转量化误差，先减均值再正交旋转可降数百倍、支撑2-bit；注意力汇点可学静态舍入偏移。低位收益须用原生链路和任务准确率核验。
   - [TRACER：时间响应感知的量化校准](../../updates/2026-12-29/#tracer) · 2026-12-29
   - [PinForge-QuasiQuant：直流去偏KV缓存量化压缩](../../updates/2026-12-29/#pinforge-quasiquant-kv) · 2026-12-29
   - [AOD：续写感知缓存压缩](../../updates/2026-12-18/#aod) · 2026-12-18
   - [SinkRound：注意力汇点学习舍入](../../updates/2026-12-15/#sinkround) · 2026-12-15
   - [ScaleShift：块尺度移位解码加速](../../updates/2026-12-15/#scaleshift) · 2026-12-15
   - [PRO-KV：旋转前均值消除](../../updates/2026-12-15/#pro-kv) · 2026-12-15
   - [LoopDelta：跨循环缓存位分配](../../updates/2026-12-15/#loopdelta) · 2026-12-15
   - [Downshift：动态KV精度调度](../../updates/2026-12-15/#downshift-kv) · 2026-12-15
   - [DEFECT：查询校准式KV缓存压缩](../../updates/2026-12-15/#defect-kv) · 2026-12-15
   - [Calibrated Canary：逐输入校准KV压缩](../../updates/2026-12-15/#calibrated-canary-kv) · 2026-12-15
   - [Trans-KV：几何解耦双制式量化](../../updates/2026-12-12/#trans-kv) · 2026-12-12
   - [BiTonic：FP8直算NVFP4缓存](../../updates/2026-12-12/#bitonic-fp8-nvfp4) · 2026-12-12
   - [StateTier：动静态分精度缓存](../../updates/2026-12-08/#statetier) · 2026-12-08
   - [SealKV：密封分块低比特缓存压缩](../../updates/2026-12-03/#sealkv) · 2026-12-03
   - [Local Affine Quantization：偏移中心化KV量化](../../updates/2026-12-03/#local-affine-quantization-kv) · 2026-12-03
   - [ZenMargin：边际精炼双肢FP4注意力](../../updates/2026-12-01/#zenmargin-fp4) · 2026-12-01
   - [STEPQuant：时空联合状态量化](../../updates/2026-12-01/#stepquant) · 2026-12-01
   - [联合记忆量化：KV缓存与循环状态协同分配](../../updates/2026-12-01/#item-110) · 2026-12-01
   - [ZenAttention：量化缓存直算注意力](../../updates/2026-11-30/#zenattention) · 2026-11-30
   - [量化KV缓存维护：布局漂移与历史恢复](../../updates/2026-11-25/#item-93) · 2026-11-25
   - [Hopper 4-bit KV解码：访存计算重叠](../../updates/2026-11-25/#hopper-4-bit-kv) · 2026-11-25
   - [LAQ：潜变量感知四比特量化](../../updates/2026-11-20/#laq) · 2026-11-20
   - [MiSTiQ：微缩放格码缓存量化](../../updates/2026-11-18/#mistiq) · 2026-11-18
   - [量化草稿缓存：低内存投机解码](../../updates/2026-11-17/#item-40) · 2026-11-17
   - [FOSCAR：通过仿射折叠加速 2/4-bit KV Cache 解码注意力](../../updates/2026-11-12/#foscar-2-4-bit-kv-cache) · 2026-11-12
   - [CoMixKV：面向多智能体系统的协同混合精度 KV 缓存量化](../../updates/2026-11-12/#comixkv-kv) · 2026-11-12
   - [CALFA-KV：联合校准与 Fisher 引导锚点的 1-bit KV 缓存压缩](../../updates/2026-11-12/#calfa-kv-fisher-1-bit-kv) · 2026-11-12
   - [BitDecoding-FP4：原生 FP4 KV 缓存解码](../../updates/2026-11-12/#bitdecoding-fp4-fp4-kv) · 2026-11-12
   - [bf16 循环状态舍入导致混合推理模型过度思考](../../updates/2026-11-12/#bf16) · 2026-11-12
   - [LoopVQ：循环 Transformer 的亚 1 比特 KV Cache 量化](../../updates/2026-11-06/#loopvq-transformer-1-kv-cache) · 2026-11-06
   - [LoopKV：循环 Transformer 的循环感知 KV 缓存压缩](../../updates/2026-11-06/#loopkv-transformer-kv) · 2026-11-06
   - [FlagRot：面向低比特 KV Cache 的选择性旋转](../../updates/2026-11-06/#flagrot-kv-cache) · 2026-11-06
   - [循环语言模型量化比想象中更容易：LoReS 状态量化](../../updates/2026-11-03/#lores) · 2026-11-03
   - [扩散语言模型的 KV Cache 量化](../../updates/2026-10-30/#kv-cache) · 2026-10-30
   - [低比特 GDN 循环状态量化：全局梯度感知分配与纯写滑动窗口](../../updates/2026-10-30/#gdn) · 2026-10-30
5. **分层检索验证**：百万级上下文先用语义块、树或分页索引筛选，再对关键叶精确调入，并按逐查询质量界补漏；证书越紧回读越省，但执行收益与答案质量须分开核验。稀疏可靠性须做问题位置扰动，不能只看固定布局或保留比例。选择遗漏与压缩损失不可互补：选择完备性可由浅入深查询分级认证，不达标则升级审计。
   - [Certified Escalation：可认证的上下文选择升级](../../updates/2026-12-25/#certified-escalation) · 2026-12-25
   - [KeyWi：更紧误差界认证KV缓存读](../../updates/2026-12-22/#keywi-kv) · 2026-12-22
   - [PLACE：无位置先验稀疏预填](../../updates/2026-12-19/#place) · 2026-12-19
   - [MethodOff：多极近似KV虚拟化](../../updates/2026-12-15/#methodoff-kv) · 2026-12-15
   - [Canopy：粗到细注意力保留认证](../../updates/2026-12-15/#canopy) · 2026-12-15
   - [BIRCH-TC：多极远场注意力近似](../../updates/2026-12-15/#birch-tc) · 2026-12-15
   - [HiDraft：分层草稿KV远程取页](../../updates/2026-12-10/#hidraft-kv) · 2026-12-10
   - [SCALE：分数自适应稀疏索引](../../updates/2026-12-09/#scale) · 2026-12-09
   - [少量远距键解释上下文增益](../../updates/2026-12-09/#item-27) · 2026-12-09
   - [少数关键记忆解释远程增益](../../updates/2026-12-09/#item-123) · 2026-12-09
   - [Direct Access Attention：整数寻址式注意力](../../updates/2026-12-02/#direct-access-attention) · 2026-12-02
   - [TesseraKV：协同检索式KV分页](../../updates/2026-12-01/#tesserakv-kv) · 2026-12-01
   - [IndexServe：索引器服务化解耦](../../updates/2026-12-01/#indexserve) · 2026-12-01
   - [SwapCert：稀疏注意力联合支持审计](../../updates/2026-11-25/#swapcert) · 2026-11-25
   - [NFA：近远分区稀疏检索](../../updates/2026-11-25/#nfa) · 2026-11-25
   - [RefineKV：误差界驱动的KV缓存压缩](../../updates/2026-11-24/#refinekv-kv) · 2026-11-24
   - [DisSparse：流水化Top-p稀疏注意力](../../updates/2026-11-24/#dissparse-top-p) · 2026-11-24
   - [LRSA：分页索引式稀疏注意力](../../updates/2026-11-23/#lrsa) · 2026-11-23
   - [VerKV：先验证后取回的可靠 KV Cache 压缩](../../updates/2026-11-12/#verkv-kv-cache) · 2026-11-12
   - [粗粒度语义块实现免训练稀疏注意力加速](../../updates/2026-11-06/#item-69) · 2026-11-06
   - [递归稀疏注意力：以对数成本外推至百万词元](../../updates/2026-11-06/#item-22) · 2026-11-06
   - [CISA：用分块索引稀疏注意力改造稠密注意力模型](../../updates/2026-11-06/#cisa) · 2026-11-06
6. **自适应压缩决策**：按输入的信息需求、未来因果贡献和衰减重频分配预算，各层保留量可免训练地由预填充注意力统计给出，勿用预设常数；压缩额度可在最小充分分配约束下随内容信息量连续调节，免训练驱逐若只靠单一代理指标贪心淘汰会造成好坏两极分化，多准则重排并保留宿主最小注意力份额可免训练逆转。未知查询用通用探针问题的注意力、隐藏状态或归因代理前瞻，勿以文档重建类代理目标定保留；检索片段也可按注意力熵免训练过滤、无需重写。误删可在线换回，流式注意力LSE自带重建信号；淘汰分数只含页内键、不含查询与未来信息时在线贪心即等价事后最优，零拷贝即时回收、无需可逆。风险须校准漂移并计入成本；任务分数不随缓存预算单调，每请求预算可作留出数据上校准的统计风险控制、按单一临界分数逼近Oracle路由。
   - [EvictOnce：一次定终身的KV页淘汰](../../updates/2026-12-30/#evictonce-kv) · 2026-12-30
   - [BRACE-KV：风险控制式缓存预算选择](../../updates/2026-12-30/#brace-kv) · 2026-12-30
   - [HAPC：探针注意力校准KV缓存压缩](../../updates/2026-12-29/#hapc-kv) · 2026-12-29
   - [RankKV：多准则重排修复马太分化](../../updates/2026-12-26/#rankkv) · 2026-12-26
   - [QRAE：注意力熵式在线上下文压缩](../../updates/2026-12-26/#qrae) · 2026-12-26
   - [MANTA：信息自适应上下文压缩](../../updates/2026-12-26/#manta) · 2026-12-26
   - [ATP：预填充统计驱动的缓存淘汰](../../updates/2026-12-25/#atp) · 2026-12-25
   - [BridgeChain：在线恢复被误删的桥接证据](../../updates/2026-12-23/#bridgechain) · 2026-12-23
   - [冲突感知KV一级压缩](../../updates/2026-12-22/#item-48) · 2026-12-22
   - [RNP：强化学习式在线记忆策略](../../updates/2026-12-19/#rnp) · 2026-12-19
   - [InMem：预测归因引导视频记忆](../../updates/2026-12-19/#inmem) · 2026-12-19
   - [DiffContext：风险可控的自适应预算](../../updates/2026-12-19/#diffcontext) · 2026-12-19
   - [Closed-Book Thinking：笔记切断KV读取](../../updates/2026-12-19/#closed-book-thinking-kv) · 2026-12-19
   - [ROCC：检索导向对话压缩](../../updates/2026-12-18/#rocc) · 2026-12-18
   - [Penro Loop：语义成本感知上下文管理](../../updates/2026-12-18/#penro-loop) · 2026-12-18
   - [质量预测式KV缓存压缩](../../updates/2026-12-18/#item-39) · 2026-12-18
   - [Ark：保留折叠式路由记忆](../../updates/2026-12-18/#ark) · 2026-12-18
   - [Tally：重频项保证式缓存](../../updates/2026-12-17/#tally) · 2026-12-17
   - [Selective Memory：问题引导式选择记忆](../../updates/2026-12-17/#selective-memory) · 2026-12-17
   - [TailKeep：谱尾选择式视觉缓存压缩](../../updates/2026-12-15/#tailkeep) · 2026-12-15
   - [KV-Cheese：主动学习式KV淘汰](../../updates/2026-12-15/#kv-cheese-kv) · 2026-12-15
   - [Build on Recall：按需构建与前缀复用](../../updates/2026-12-15/#build-on-recall) · 2026-12-15
   - [ActiViM：主动视觉记忆](../../updates/2026-12-15/#activim) · 2026-12-15
   - [REFILL：答后补全式视觉缓存](../../updates/2026-12-12/#refill) · 2026-12-12
   - [CARTA：压缩感知式联合调度](../../updates/2026-12-10/#carta) · 2026-12-10
   - [Corrected Fisher：记忆长度感知状态剪枝](../../updates/2026-12-09/#corrected-fisher) · 2026-12-09
   - [RefMem：可刷新自适应KV记忆](../../updates/2026-12-08/#refmem-kv) · 2026-12-08
   - [QUILL：查询诱导读出缓存淘汰](../../updates/2026-12-08/#quill) · 2026-12-08
   - [OVGGT++：帧锚协同缓存保留](../../updates/2026-12-08/#ovggt) · 2026-12-08
   - [MEMENTO：重读式无查询缓存压缩](../../updates/2026-12-08/#memento) · 2026-12-08
   - [EffiMem：保真与缓存联合优化](../../updates/2026-12-08/#effimem) · 2026-12-08
   - [MURL：强化学习式视觉记忆更新](../../updates/2026-12-05/#murl) · 2026-12-05
   - [Policy Forcing：学习式KV缓存掩码](../../updates/2026-12-04/#policy-forcing-kv) · 2026-12-04
   - [Generic, Not Wrong：视觉缓存剪枝行为漂移](../../updates/2026-12-03/#generic-not-wrong) · 2026-12-03
   - [CAR-KV：条件式视觉KV增量传输](../../updates/2026-12-03/#car-kv-kv) · 2026-12-03
   - [AlignKV：未来注意力蒸馏与块选择](../../updates/2026-12-03/#alignkv) · 2026-12-03
   - [ReSQue：代理查询式缓存压缩](../../updates/2026-12-01/#resque) · 2026-12-01
   - [RAVEL-KV：请求级缓存压缩违例预测](../../updates/2026-12-01/#ravel-kv) · 2026-12-01
   - [PQ-MeM：伪查询引导前瞻记忆](../../updates/2026-12-01/#pq-mem) · 2026-12-01
   - [FAS-KV：共享方向预测缓存价值](../../updates/2026-12-01/#fas-kv) · 2026-12-01
   - [EviCastKV：查询条件式多模态缓存压缩](../../updates/2026-12-01/#evicastkv) · 2026-12-01
   - [SSA：上下文依赖记忆保留](../../updates/2026-11-26/#ssa) · 2026-11-26
   - [模型自主上下文管理：按需压缩与缓存复用](../../updates/2026-11-26/#item-87) · 2026-11-26
   - [FBQ：首词未来位置探针](../../updates/2026-11-26/#fbq) · 2026-11-26
   - [NoHairCache：单次校准幂律淘汰](../../updates/2026-11-24/#nohaircache) · 2026-11-24
   - [RoCoKV：置信冗余感知缓存压缩](../../updates/2026-11-20/#rocokv) · 2026-11-20
   - [中层网络最适合评判 KV Cache 淘汰](../../updates/2026-11-06/#kv-cache-2) · 2026-11-06
   - [EchoKV：基于迭代查询反馈的自纠错 KV Cache 淘汰](../../updates/2026-11-06/#echokv-kv-cache) · 2026-11-06
   - [EarlySelectKV：跨层查询代理实现前瞻式 KV 选择](../../updates/2026-11-03/#earlyselectkv-kv) · 2026-11-03
7. **淘汰门控防退化**：可学习淘汰若只接冻结模型的下一词元或延迟任务损失，易信用稀疏；应按角色条件化，并用整段回复判决、稠密教师、弱重构、局部续写一致性或事后任务支持度成对监督提供信号——最佳保留规则随数据流漂移、无跨流稳定的固定规则，事后支持度可离线度量并蒸馏为随流自适应的在线保留策略。学习驱逐评分暗藏长度伪相关会误留误删，先中和偏置、再叠时序与语义信号方稳。
   - [SAVOR：事后成对监督的在线记忆保留](../../updates/2026-12-31/#savor) · 2026-12-31
   - [Length+Temporal LRE：长度中和与时序语义驱逐](../../updates/2026-12-29/#length-temporal-lre) · 2026-12-29
   - [DuplexKV：判决调优缓存淘汰](../../updates/2026-12-19/#duplexkv) · 2026-12-19
   - [ANCHOR：重构锚定式缓存压缩](../../updates/2026-12-03/#anchor) · 2026-12-03
   - [SuffiCE：后缀兼容性稠密监督](../../updates/2026-12-01/#suffice) · 2026-12-01
   - [TruSuCo：局部续写驱动的状态压缩](../../updates/2026-11-25/#trusuco) · 2026-11-25
   - [MaxIM：基于强化学习的最大信息增量摘要](../../updates/2026-11-12/#maxim) · 2026-11-12
   - [KV Cache 淘汰的门控机制](../../updates/2026-11-08/#kv-cache) · 2026-11-08
8. **层头稀疏配置**：稀疏预算应随词元、层、头和阶段动态配置，头预算按功能分工：稀疏检索头集中保KV、平滑流头压为参数算子，一刀切静态压缩在逐字召回必崩；关键层保留全局通路；用位置重映射和高熵刷新修复失效头；查询稀疏可免重训后装——外挂轻量头配秒级无标注蒸馏即可挂上冻结骨干且近无损。提速须匹配GPU计算、通信及分层存储，分块粒度宜循输入结构自带的语义边界（如网页DOM）、并让打分单元与硬件取回单元对齐方能落地提速：相邻解码步查询所选KV高度重合，检索可降为周期性全批对齐而非逐查询触发，兼顾精度与批量扩展；相邻层注意力分数分布也相似，可在查询到来前预测键重要性并预取，把访存移出关键路径、借主机内存撑长上下文；写回防重算、无损压缩可搭逐出路径空闲，并训练访问模式以掩护慢存储。
   - [BrowSA：语义边界感知的稀疏注意力](../../updates/2026-12-31/#browsa) · 2026-12-31
   - [KVQSA：免重训加装查询稀疏注意力](../../updates/2026-12-26/#kvqsa) · 2026-12-26
   - [PSA：查询前预测键重要性](../../updates/2026-12-25/#psa) · 2026-12-25
   - [Duo-NTK：双域分工式KV记忆压缩](../../updates/2026-12-24/#duo-ntk-kv) · 2026-12-24
   - [ZipBack：写回式无损KV压缩](../../updates/2026-12-22/#zipback-kv) · 2026-12-22
   - [StrideKV：周期性复用检索式KV缓存](../../updates/2026-12-22/#stridekv-kv) · 2026-12-22
   - [ESPA：全内存层级端侧推理](../../updates/2026-12-19/#espa) · 2026-12-19
   - [SpillKV：可恢复遗忘的四级缓存](../../updates/2026-12-17/#spillkv) · 2026-12-17
   - [MSA2：硬件感知稀疏注意力](../../updates/2026-12-17/#msa2) · 2026-12-17
   - [AptMem：逐头自适应记忆](../../updates/2026-12-12/#aptmem) · 2026-12-12
   - [MSA2：软硬件协同稀疏注意力](../../updates/2026-12-08/#msa2) · 2026-12-08
   - [MFlashKV：SSD分层KV缓存](../../updates/2026-12-08/#mflashkv-ssd-kv) · 2026-12-08
   - [PickPack：稀疏注意力扩展百万上下文](../../updates/2026-12-05/#pickpack) · 2026-12-05
   - [NCA：非均匀KV压缩注意力](../../updates/2026-12-03/#nca-kv) · 2026-12-03
   - [Sparse Transformer：稀疏注意力平均情形下界](../../updates/2026-12-02/#sparse-transformer) · 2026-12-02
   - [SparseRepairer：熵触发KV刷新](../../updates/2026-12-01/#sparserepairer-kv) · 2026-12-01
   - [HeadMem：检索头压缩记忆](../../updates/2026-12-01/#headmem) · 2026-12-01
   - [DFly2：共享目标稀疏性的推测解码](../../updates/2026-11-26/#dfly2) · 2026-11-26
   - [位置跳跃蒸馏：短训长服稀疏索引](../../updates/2026-11-25/#item-150) · 2026-11-25
   - [Turnout：自适应注意力切换](../../updates/2026-11-23/#turnout) · 2026-11-23
   - [Lost in a Few Heads：盲头定点修复稀疏注意力](../../updates/2026-11-18/#lost-in-a-few-heads) · 2026-11-18
   - [CVSA：长上下文稀疏注意力的覆盖率闭环验证](../../updates/2026-11-12/#cvsa) · 2026-11-12
   - [多层索引器：重叠执行 DeepSeek 稀疏注意力的选择与计算](../../updates/2026-11-06/#deepseek) · 2026-11-06
   - [无需重训练的大规模混合 LLM 长上下文解码加速](../../updates/2026-11-05/#llm) · 2026-11-05
9. **可恢复智能体检查点**：长程智能体应分离紧凑可执行状态与可寻址证据，显式保留计划、决策及行动痕迹；压缩取舍宜显式化为图编辑操作，使留删可审计、可干预；按依赖读取并保留溯源，分别用证据金标准、任务续行与行为成本评测，警惕摘要幻觉。
   - [Glass-Box：图编辑式透明记忆压缩](../../updates/2026-12-26/#glass-box) · 2026-12-26
   - [上下文压缩：证据留存评测](../../updates/2026-12-15/#item-48) · 2026-12-15
   - [ProofKV：完整证据链KV记忆](../../updates/2026-12-10/#proofkv-kv) · 2026-12-10
   - [FlashMEM：按需取证与KV复用](../../updates/2026-12-09/#flashmem-kv) · 2026-12-09
   - [TC：保持元认知连续性的上下文压缩](../../updates/2026-12-01/#item-132) · 2026-12-01
   - [DMC-5：双模型缓存感知压缩](../../updates/2026-11-25/#dmc-5) · 2026-11-25
   - [Markovian Reasoning LLM：结构化状态缓存压缩](../../updates/2026-11-24/#markovian-reasoning-llm) · 2026-11-24
   - [Contexture：工具感知式上下文驱逐](../../updates/2026-11-23/#contexture) · 2026-11-23
   - [RAA：分辨率式记忆注意](../../updates/2026-11-20/#raa) · 2026-11-20
   - [GrepMem：无损免索引长期记忆](../../updates/2026-11-20/#grepmem) · 2026-11-20
   - [CompAct-Bench：工作上下文压缩评测](../../updates/2026-11-20/#compact-bench) · 2026-11-20
   - [VideoNexus：独立感知的证据压缩](../../updates/2026-11-19/#videonexus) · 2026-11-19
   - [SCH：状态证据分离式上下文交接](../../updates/2026-11-19/#sch) · 2026-11-19
   - [MoE-Context：按需分块上下文掩码](../../updates/2026-11-19/#moe-context) · 2026-11-19
   - [Context Has a Price：缓存感知上下文成本评测](../../updates/2026-11-18/#context-has-a-price) · 2026-11-18
   - [CarryOn：源链接证据自适应保留](../../updates/2026-11-16/#carryon) · 2026-11-16
   - [Folio：面向长程智能体的可恢复多分辨率上下文折叠](../../updates/2026-11-14/#folio) · 2026-11-14
   - [WAAC：面向工作流的智能体轨迹压缩](../../updates/2026-11-12/#waac) · 2026-11-12
   - [Think or Remember：智能体推理中的思考与记忆成本交换率](../../updates/2026-11-12/#think-or-remember) · 2026-11-12
   - [SemanticKV：面向智能体自回归视频生成的语义对齐 KV 缓存压缩](../../updates/2026-11-12/#semantickv-kv) · 2026-11-12
   - [PACE：长程智能体的规划感知 KV 缓存与位置重编号](../../updates/2026-11-12/#pace-kv) · 2026-11-12
   - [QRAE：面向深度搜索智能体的查询相关注意力熵上下文压缩](../../updates/2026-11-08/#qrae) · 2026-11-08
   - [增强压缩式 AI 智能体记忆的局部与全局结构](../../updates/2026-11-08/#item-31) · 2026-11-08
   - [推理历史压缩对后续生成与智能体成本的因果影响](../../updates/2026-11-06/#item-82) · 2026-11-06
   - [无需长上下文：频繁压缩与语义状态空间模型](../../updates/2026-11-06/#item-50) · 2026-11-06
   - [CORAL：面向长程智能体的认知资源自分配](../../updates/2026-10-30/#coral) · 2026-10-30
10. **规则身份隔离**：压缩须保留可执行规则身份、带标签参数与授权边界，而非只留答案或摘要；规则、权限及系统/工具提示设不可淘汰区，并以修订重算和真实工具违规率评测。
    - [Revision-Ready Memory：规则身份保持式记忆](../../updates/2026-12-12/#revision-ready-memory) · 2026-12-12
    - [AuthorityKV：权限保持式缓存压缩](../../updates/2026-12-10/#authoritykv) · 2026-12-10
    - [共享系统提示免驱逐](../../updates/2026-12-03/#item-65) · 2026-12-03
    - [ARCBench：智能体上下文压缩后的规则遵循评测](../../updates/2026-11-06/#arcbench) · 2026-11-06
11. **缓存复用与准入**：缓存复用先验证字节、位置与上下文兼容性，并核算命中、重建与重写成本。并发须以全未命中处理能力为准入边界，越界会触发命中自毁式抖动。显存预算可在权重与KV间互换，焚权重的不可逆性使最优调度可精确求解，但仅在批量服务下可焚预算与上下文显存相当时成立。共享服务中缓存占用本身构成内容侧信道，页数仅依赖长度才不泄露身份。
    - [EvictOnce：一次定终身的KV页淘汰](../../updates/2026-12-30/#evictonce-kv) · 2026-12-30
    - [Godwit：推理中焚权重换KV缓存](../../updates/2026-12-25/#godwit-kv) · 2026-12-25
    - [SkillZip Pro MAX：缓存感知技能压缩](../../updates/2026-12-19/#skillzip-pro-max) · 2026-12-19
    - [Prefix-Cache Thrashing：并发准入抑制缓存抖动](../../updates/2026-12-19/#prefix-cache-thrashing) · 2026-12-19
    - [TideCache：插删感知KV缓存](../../updates/2026-12-17/#tidecache-kv) · 2026-12-17
    - [Reprise：投影转向恢复工具缓存](../../updates/2026-12-17/#reprise) · 2026-12-17
    - [Frames：可版本化提示缓存帧](../../updates/2026-12-17/#frames) · 2026-12-17
    - [QwenKeep：两阶段工作集调度](../../updates/2026-12-16/#qwenkeep) · 2026-12-16
    - [Portal：词元可见性缓存复用](../../updates/2026-12-15/#portal) · 2026-12-15
    - [CoRE与APP：全局缓存驻留与自适应淘汰](../../updates/2026-12-12/#core-app) · 2026-12-12
    - [KVBytePack：字节级缓存诊断与压缩](../../updates/2026-12-10/#kvbytepack) · 2026-12-10
    - [Rider：回滚感知缓存加速](../../updates/2026-12-09/#rider) · 2026-12-09
    - [PIC重访：位移校正式缓存复用](../../updates/2026-12-01/#pic) · 2026-12-01
    - [Callo：失效KV投机解码](../../updates/2026-11-16/#callo-kv) · 2026-11-16
    - [非前缀 KV-Cache 复用中的修复预算分配](../../updates/2026-11-06/#kv-cache) · 2026-11-06
    - [CacheWeave：学习重计算的高效位置无关 KV 缓存](../../updates/2026-11-03/#cacheweave-kv) · 2026-11-03
12. **分支状态复用**：共享前缀、多问题、树探索及有状态工具执行应组织为可分叉DAG，按经验证的状态转移等价性精确复用。潜态跨分支合并须修复位置并检查异常频谱，无需还原逐头KV。
    - [LatentJoin：潜空间相位修复与频谱防护](../../updates/2026-12-16/#latentjoin) · 2026-12-16
    - [ST-DAG：验证状态转移缓存](../../updates/2026-12-15/#st-dag) · 2026-12-15
    - [Tree-MSA：树式前缀共享训练](../../updates/2026-12-12/#tree-msa) · 2026-12-12
    - [MBT：并行分支与共享缓存](../../updates/2026-11-19/#mbt) · 2026-11-19
    - [Flide：以精确状态分叉加速决策推理](../../updates/2026-11-12/#flide) · 2026-11-12
    - [Q64：共享上下文候选评分与联合适配读出网络](../../updates/2026-11-06/#q64) · 2026-11-06
    - [Octopus：基于潜在 KV 分支的单模型多智能体强化学习框架](../../updates/2026-11-06/#octopus-kv) · 2026-11-06
13. **混合状态移交**：混合架构须联合管理注意力KV、循环状态和卷积历史，并按写入路径判定依赖；注意力沉降由零初始循环状态触发而非缓存布局，状态跨逐出缝隙被携带会悄然抹除触发器，须在逐出边界重置状态而非补KV槽。混合模型迁移到块扩散等并行解码范式时，须把双向上下文与增量状态更新解耦、草稿历史置独立旁路，以在不破坏预训练因果表征的前提下兼得并行性与紧凑长上下文缓存。循环状态低秩压缩可解耦秩选择与子空间更新，用低频重基替代逐步分解。
    - [ReSink：保留循环状态破坏注意力汇聚](../../updates/2026-12-26/#resink) · 2026-12-26
    - [HALO：混合模型的块扩散并行生成](../../updates/2026-12-22/#halo) · 2026-12-22
    - [FastRebase：在线低秩状态压缩](../../updates/2026-12-19/#fastrebase) · 2026-12-19
    - [ReBasis：在线低秩状态压缩](../../updates/2026-12-18/#rebasis) · 2026-12-18
    - [混合模型的计算—提交—检索链路](../../updates/2026-12-17/#item-77) · 2026-12-17
    - [Premix：依赖感知混合缓存](../../updates/2026-12-15/#premix) · 2026-12-15
    - [CrossReplay：混合模型跨模前缀缓存](../../updates/2026-12-08/#crossreplay) · 2026-12-08
    - [WEAVE：原生状态增量压缩](../../updates/2026-12-01/#weave) · 2026-12-01
    - [PrefixChain：链式低秩前缀缓存](../../updates/2026-12-01/#prefixchain) · 2026-12-01
    - [FrontierReplay：无切分精确前缀缓存](../../updates/2026-11-20/#frontierreplay) · 2026-11-20
    - [HST：混合线性注意力 LLM 的跨模型状态移交](../../updates/2026-11-08/#hst-llm) · 2026-11-08
14. **在线记忆更新**：在线记忆更新须前缀对齐、归一化且非扩张；训练可保持跨块前向状态、截断块间反传，以解耦长期记忆与信用范围。反复编辑须解耦擦写，删除要传播反事实状态；训练期回访过往写入作纠偏信号，可学会抗覆盖写入策略，推理期无需额外机制。纠错写入的残差须对应真实预测误差：读写键绑定同一预测事件（如以上一步查询作写入键），可防纠错信号因键构造而虚假消失。
    - [Forecast：查询复用作写入键](../../updates/2026-12-30/#forecast) · 2026-12-30
    - [MKA：训练期纠偏保护早期写入](../../updates/2026-12-26/#mka) · 2026-12-26
    - [DUCK：跨块梯度解耦训练](../../updates/2026-12-19/#duck) · 2026-12-19
    - [Online Context Distillation：单前向在线LoRA蒸馏](../../updates/2026-12-17/#online-context-distillation-lora) · 2026-12-17
    - [Delta-Softmax Attention：键选择性擦除](../../updates/2026-12-15/#delta-softmax-attention) · 2026-12-15
    - [Cell Cache（C²）：可寻址单元更新记忆](../../updates/2026-12-15/#cell-cache-c) · 2026-12-15
    - [SDA：通道分组衰减门控](../../updates/2026-12-09/#sda) · 2026-12-09
    - [Exact-Diff：解耦擦写扩展记忆容量](../../updates/2026-12-09/#exact-diff) · 2026-12-09
    - [Unwrite：无回放线性记忆删除](../../updates/2026-12-05/#unwrite) · 2026-12-05
    - [Forget Faster, Think Shorter：记忆衰减缩短推理](../../updates/2026-12-01/#forget-faster-think-shorter) · 2026-12-01
    - [Fast Weights Recurrent Transformer：门控精炼固定KV记忆](../../updates/2026-12-01/#fast-weights-recurrent-transformer-kv) · 2026-12-01
    - [Stable Gated DeltaNet-2：对称擦除稳定循环状态](../../updates/2026-11-28/#stable-gated-deltanet-2) · 2026-11-28
    - [定向监督激活线性注意力召回](../../updates/2026-11-28/#item-23) · 2026-11-28
    - [Toaster：目标传播式非线性记忆](../../updates/2026-11-19/#toaster) · 2026-11-19
    - [KRA：协方差引导选择性遗忘](../../updates/2026-11-19/#kra) · 2026-11-19
    - [Falcon快速权重注意力实现持续学习](../../updates/2026-11-02/#falcon) · 2026-11-02
15. **递归深度共享缓存**：深度递归可共享潜变量或同组KV，但冻结KV会阻碍多步通信；浅层复用须保留注意力沉降结构并按需加深少量词元。训练需匹配共享拓扑，质量应以自由生成核验。
    - [SinkLoop：沉降点保持式KV复用](../../updates/2026-12-17/#sinkloop-kv) · 2026-12-17
    - [LoopExit：预填充早退与缓存共享](../../updates/2026-12-13/#loopexit) · 2026-12-13
    - [LT/FLT：跨循环更新揭示冻结KV瓶颈](../../updates/2026-12-09/#lt-flt-kv) · 2026-12-09
    - [GALA：跨循环共享式KV压缩](../../updates/2026-12-08/#gala-kv) · 2026-12-08
    - [DLA：跨循环KV分解压缩](../../updates/2026-12-03/#dla-kv) · 2026-12-03
    - [TALA：共享词元潜变量压缩KV缓存](../../updates/2026-12-01/#tala-kv) · 2026-12-01
    - [MoLT：KV记忆式循环复用](../../updates/2026-11-27/#molt-kv) · 2026-11-27
    - [LoopCache：置信更新与循环KV缓存](../../updates/2026-11-19/#loopcache-kv) · 2026-11-19
    - [KV Replay：跨迭代缓存复用](../../updates/2026-11-17/#kv-replay) · 2026-11-17
    - [Looped CED：零轮次 KV 增长的递归深度架构](../../updates/2026-11-12/#looped-ced-kv) · 2026-11-12
<!-- experience-seen: 2026-12-24/duo-ntk-kv 2026-12-25/atp 2026-12-25/certified-escalation 2026-12-25/godwit-kv 2026-12-25/psa 2026-12-25/the-2kb-token-kv-2kb 2026-12-26/glass-box 2026-12-26/kvqsa 2026-12-26/manta 2026-12-26/mka 2026-12-26/qrae 2026-12-26/rankkv 2026-12-26/resink 2026-12-29/hapc-kv 2026-12-29/item-15 2026-12-29/length-temporal-lre 2026-12-29/pinforge-quasiquant-kv 2026-12-29/tracer 2026-12-30/brace-kv 2026-12-30/evictonce-kv 2026-12-30/forecast 2026-12-30/quadscan 2026-12-31/browsa 2026-12-31/savor -->
<!-- research-experience:end -->

## 相关工作

**代码 / 框架**
- [vLLM](https://github.com/vllm-project/vllm) — PagedAttention 与分页 KV Cache，现代推理服务缓存管理的事实标准
- [LMCache](https://github.com/LMCache/LMCache) — 面向 LLM 服务的 KV Cache 跨请求复用与分层存储层
- [EdgeRock](https://github.com/rockmatrix-ai/EdgeRock) — 岩芯矩阵联合港科大、CMU 开源的固定内存架构，以记忆岩锚（RMA）替代增长的 KV Cache

**论文**
- [Efficient Memory Management for Large Language Model Serving with PagedAttention](https://arxiv.org/abs/2309.06180) — 用操作系统分页思想管理 KV Cache，消除碎片并支持共享
- [Efficient Streaming Language Models with Attention Sinks](https://arxiv.org/abs/2309.17453) — 滑动窗口 + 注意力汇聚点，固定缓存实现无限流式输入
- [H2O: Heavy-Hitter Oracle for Efficient Generative Inference of Large Language Models](https://arxiv.org/abs/2306.14048) — 依据累积注意力分数动态淘汰 KV
- [SnapKV: LLM Knows What You are Looking for Before Generation](https://arxiv.org/abs/2404.14469) — 利用提示词注意力分布做查询感知的缓存压缩
- [PyramidKV: Dynamic KV Cache Compression based on Pyramidal Information Funneling](https://arxiv.org/abs/2406.02069) — 按层分配缓存预算，浅层多留深层少留
- [KIVI: A Tuning-Free Asymmetric 2bit Quantization for KV Cache](https://arxiv.org/abs/2402.02750) — 键值分通道量化，把单 token 成本压到 2bit
- [Mamba: Linear-Time Sequence Modeling with Selective State Spaces](https://arxiv.org/abs/2312.00752) — 恒定内存的线性时间状态空间模型
- [Gated Delta Networks: Improving Mamba2 with Delta Rule](https://arxiv.org/abs/2412.06464) — 门控 delta 规则，混合架构中承担循环记忆层
- [Scissorhands: Exploiting the Persistence of Importance Hypothesis for LLM KV Cache Compression at Test Time](https://arxiv.org/abs/2305.17118) — 基于重要性持久性假设的固定预算缓存淘汰
- [Ada-KV: Optimizing KV Cache Eviction by Adaptive Budget Allocation for Efficient LLM Inference](https://arxiv.org/abs/2407.11550) — 按注意力头自适应分配淘汰预算
- [EdgeRock: Strong Reasoning at Constant Memory](https://arxiv.org/abs/2610.10118) — EdgeRock-4B 技术报告，含记忆岩锚（RMA）架构、由 Qwen3.5-4B 分阶段转换的训练流程与完整评测

**综述 / 报道**
- [KV Cache砍掉99%，单卡吞吐飙6倍：港科大、CMU与岩芯矩阵开源 EdgeRock-4B](https://mp.weixin.qq.com/s/XlGTNPhtP88uAL5srNtoxQ) — 量子位报道。256K 上下文下 KV Cache 恒定为 72MiB，单卡 512 路并发、吞吐 6.42 倍；核心是记忆岩锚（RMA）：循环状态抓大意、1024 token 局部窗口管眼前、1024 条锚点库记关键，每 256 条候选与存量一起打分只留高分者；关掉 RMA 后长上下文准确率从 94.1% 跌到 0.4%，证明收益确由锚点读取远处细节而来。
- [EdgeRock 技术报告（中文版）](https://rockmatrix.ai/documents/edgerock-report-zh.pdf) — 上述报告的官方中文全文
