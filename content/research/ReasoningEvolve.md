+++
title = 'ReasoningEvolve'
proposer = '杜晋华'
since = '2026-11-21'
date = 2026-11-21T00:00:00+08:00
draft = false
toc = true
+++

# ReasoningEvolve

> 研究方向：**推理中的自进化**——"推理"取双重含义：既指推理服务（inference）过程，让模型利用服务中的前向计算与真实交互持续自适应；也指思维推理（reasoning）过程，让模型在思考、求解、反思中不断改进自己的推理能力与推理策略。两者共同指向"边推理、边进化"。

## 研究范畴

ReasoningEvolve 把"推理"从一次性消耗算力的环节，变成模型持续进化的环节，涵盖两条相互交织的主线。

**一、推理服务中的自进化（inference-time adaptation）。** 随着 LLM 大规模部署，推理服务已成为 AI 能耗增长的主要来源，而服务过程中由真实用户交互产生的海量前向计算几乎全部被"用完即弃"。主流自适应手段要么是依赖反向传播的调优技术（SFT、LoRA / Adapter 等 PEFT、提示调优、测试时训练），相比推理本身有显著额外开销；要么是只改输入、不触碰权重的知识增强技术（ICL、RAG、提示工程、激活引导）。本方向关注第三条路线——**仅前向（forward-only）学习**：只依赖前向传播完成权重层面的自适应，使其可以直接嵌入推理服务链路。代表工作是 NeurIPS 2026 论文 *Efficient LLM Adaptation with Forward-Only Passes*（隆德大学 & Google DeepMind）：对选定权重矩阵做 SVD 分解，用各分量激活相对隐藏状态的**角度集中度**衡量其贡献是"分散"还是"集中"，只靠前向传播找出离散度最高、最值得降秩的权重矩阵，裁掉高阶分量、保留低阶分量；与基于梯度的 LASER-Grad 相比峰值显存更低、加速比更高，与穷举搜索的 LASER 相比加速比更高、精度相当，并在高达 57B 参数的多种稠密、MoE 与多模态模型上验证了泛化性。

**二、思维推理中的自进化（reasoning self-evolution）。** 模型在推理过程中产生的思维链、尝试、失败与验证结果，本身就是进化的素材：STaR 类方法用自己生成的正确推理自举训练；测试时扩展（test-time scaling）通过搜索、多数投票、自我验证与反思让单次推理变强；TTRL、无外部奖励 RL、Absolute Zero 等工作在没有标注的情况下，用自一致性、自信度或自我出题在测试时 / 零数据条件下强化推理；Buffer of Thoughts、Dynamic Cheatsheet、ReasoningBank 等把推理经验沉淀为可复用的"思维模板 / 推理记忆"，让模型越用越会想。

两条主线的交汇点是：**推理时产生的计算与经验，能否以低成本、可持续、安全的方式回写到模型（权重、记忆或策略）中**。社区关注的核心问题包括：仅前向信号（激活几何、零阶估计、进化策略）与无监督推理信号（自一致性、自信度、可验证奖励）能否替代梯度与人工标注给出可靠的更新方向；服务期间如何利用用户偏好或自标注数据在线持续适配；推理时算力与训练时算力如何权衡；以及"推理即训练"如何与推理基础设施、安全与稳定性约束协同。与 [EvolveLRM]({{< relref "/research/EvolveLRM" >}}) 聚焦大推理模型的 RL 后训练、[LogicEvolve]({{< relref "/research/LogicEvolve" >}}) 聚焦逻辑推理能力、[CacheEvolve]({{< relref "/research/CacheEvolve" >}}) 聚焦推理时缓存记忆、[MemoryEvolve]({{< relref "/research/MemoryEvolve" >}}) 聚焦外部记忆系统、[InfraEvolve]({{< relref "/research/InfraEvolve" >}}) 聚焦基础设施演化不同，ReasoningEvolve 关心的是：**推理过程本身——无论是服务中的前向计算还是思考中的推理轨迹——能否成为模型进化的燃料**。

## 研究挑战

**推理服务侧**
- 无梯度的更新信号：前向梯度、零阶优化、进化策略在深层大模型上方差大、需多次扰动或多轮前向；如何像角度集中度这样找到"一次前向就够用"的结构性信号。
- 从"一次性适配"到"持续进化"：现有代表工作本质上是一次性搜索与降秩，离服务期间在线实时适应还有距离；如何在连续流量下增量更新、避免灾难性遗忘与漂移。
- 与推理基础设施的耦合：前缀缓存、连续批处理、多租户共享同一权重的前提，与"按任务 / 用户群体改权重"天然冲突，需要新的权重版本管理与调度设计。
- 压缩与适配的边界：选择性去除 SVD 高阶分量既是压缩也能提升下游精度（LASER 现象），其机理、适用任务与失效条件尚不清楚。

**思维推理侧**
- 无监督信号的可靠性：自一致性、自信度、熵等内在信号可能强化"自信的错误"，导致多数投票塌缩与熵坍缩，推理多样性下降。
- 推理经验的抽象与迁移：哪些推理轨迹值得沉淀、如何从具体解法提炼可泛化的策略，避免记忆污染与过拟合。
- 推理效率：测试时扩展带来过度思考（overthinking）与成本膨胀，需要按难度自适应分配思考预算。
- 忠实度与可验证性：思维链未必反映真实计算过程，自我验证本身也可能出错，自进化可能放大推理链上的错误传播。

**共性**
- 监督信号来源：服务过程缺少标注，依赖用户偏好、隐式反馈或自标注验证数据，噪声与偏差会直接写进权重或记忆。
- 评测与安全：如何证明推理中的进化带来的是真实任务收益而非局部分布过拟合；交互驱动的自修改如何防止投毒、偏见放大与对齐退化。

## 自研项目

- [EvolveLLM](https://github.com/dujh22/EvolveLLM) — 博士课题《Toward True ASI》承载仓库，含自进化机制综述与方法论沉淀。
- [CLUB-benchmark (LogicEvolve)](https://github.com/dujh22/CLUB-benchmark) — 复杂逻辑推理评测与自进化平台，可用于检验推理自进化的真实收益。
- [Awesome-RSI](https://github.com/dujh22/Awesome-RSI) — 递归自我改进资源清单，收录推理时 / 测试时自适应与推理自进化相关工作。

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
1. **无梯度能力写入**：无梯度写入可改写激活、表示或参数；元学习可把样例聚合为局部更新，供体技能亦可经隐状态线性对齐跨架构编译进权重，但强度须按任务分布校准。须拆分格式、截断、偏置移除与内容能力，并审计目标子空间及解码可达性。
   - [TTL：零梯度跨架构技能编译](../../updates/2026-12-31/#ttl) · 2026-12-31
   - [When Agents Can Rewrite Model Weights：权重编辑能控行为、不能增能力](../../updates/2026-12-30/#when-agents-can-rewrite-model-weights) · 2026-12-30
   - [ContrastFlow：测试时对比流改进通才策略](../../updates/2026-12-30/#contrastflow) · 2026-12-30
   - [ATG：算术张量几何免反向传播微调](../../updates/2026-12-22/#atg) · 2026-12-22
   - [Experience Updater：样例聚合式单层适配](../../updates/2026-12-19/#experience-updater) · 2026-12-19
   - [WSP：终止与格式修复](../../updates/2026-12-17/#wsp) · 2026-12-17
   - [Tacit：前向伪梯度文档内化](../../updates/2026-12-17/#tacit) · 2026-12-17
   - [Online Context Distillation：单前向在线LoRA蒸馏](../../updates/2026-12-17/#online-context-distillation-lora) · 2026-12-17
   - [MBCC：答案竞争式内部纠偏](../../updates/2026-12-17/#mbcc) · 2026-12-17
   - [Looped Delta N-gram：复述寻址前向记忆](../../updates/2026-12-17/#looped-delta-n-gram) · 2026-12-17
   - [Hebbian Update：推理时关联学习](../../updates/2026-12-17/#hebbian-update) · 2026-12-17
   - [In-Place TTT：快权重利用受限](../../updates/2026-12-15/#in-place-ttt) · 2026-12-15
   - [Beyond Loop Escape：循环视野截断编辑](../../updates/2026-12-15/#beyond-loop-escape) · 2026-12-15
   - [RTI：残差式不确定性注入](../../updates/2026-12-12/#rti) · 2026-12-12
   - [EDIT：大模型直接编辑策略权重](../../updates/2026-12-10/#edit) · 2026-12-10
   - [RV-WSP：仅编辑类别词表行](../../updates/2026-12-09/#rv-wsp) · 2026-12-09
   - [Recentering：推理时激活再中心化](../../updates/2026-12-09/#recentering) · 2026-12-09
   - [Beyond-Reach Test：解码可达性审计](../../updates/2026-12-01/#beyond-reach-test) · 2026-12-01
   - [BaseRSI：免训练框架内化](../../updates/2026-12-01/#basersi) · 2026-12-01
   - [FORGE：仅前向黑箱仿真训练](../../updates/2026-11-28/#forge) · 2026-11-28
   - [ARS-VLM：视觉对齐增强随机搜索](../../updates/2026-11-28/#ars-vlm) · 2026-11-28
   - [vSFT：语言监督式测试时调优](../../updates/2026-11-26/#vsft) · 2026-11-26
   - [FWSP：确定性前向权重编辑](../../updates/2026-11-26/#fwsp) · 2026-11-26
   - [Don't Train It, Write It：智能体直写模型能力](../../updates/2026-11-24/#don-t-train-it-write-it) · 2026-11-24
   - [Weight-Space Programming：无梯度写入ICL](../../updates/2026-11-23/#weight-space-programming-icl) · 2026-11-23
   - [Forward-Only Passes：角度集中度引导降秩](../../updates/2026-11-21/#forward-only-passes) · 2026-11-21
2. **测试时更新安全**：测试时参数可作离窗记忆；状态与规则宜快慢解耦，检测漂移；旧经验宜档案化、按进度复用而非线性淘汰。监督优先用接地标签；被动基准不足以证明主动适应，用户通道须隔离审计。
   - [PAST：测试时复用历史策略状态](../../updates/2026-12-30/#past) · 2026-12-30
   - [SOFT：会话快权重自蒸馏](../../updates/2026-12-17/#soft) · 2026-12-17
   - [Looped Delta N-gram：复述寻址前向记忆](../../updates/2026-12-17/#looped-delta-n-gram) · 2026-12-17
   - [MRAS-WM：动作反馈式测试时适应](../../updates/2026-12-16/#mras-wm) · 2026-12-16
   - [TFM-as-Policy：表格模型上下文策略学习](../../updates/2026-12-15/#tfm-as-policy) · 2026-12-15
   - [TASR：任务感知自回放](../../updates/2026-12-15/#tasr) · 2026-12-15
   - [Notes to Self：自写记忆效应解耦](../../updates/2026-12-15/#notes-to-self) · 2026-12-15
   - [反事实剖析非平稳适应](../../updates/2026-12-12/#item-46) · 2026-12-12
   - [HeCo：快慢赫布状态记忆](../../updates/2026-12-12/#heco) · 2026-12-12
   - [VEC-TTA：视觉证据校准式测试时适应](../../updates/2026-12-10/#vec-tta) · 2026-12-10
   - [sft-JEPA：快慢分治测试时训练](../../updates/2026-11-28/#sft-jepa) · 2026-11-28
   - [P-TAP：会话适配器渐进投毒](../../updates/2026-11-25/#p-tap) · 2026-11-25
   - [RoTTT：旋转监督式测试时训练](../../updates/2026-11-24/#rottt) · 2026-11-24
   - [LoCo-WAM：测试时训练延展长上下文](../../updates/2026-11-23/#loco-wam) · 2026-11-23
3. **累积式自改进**：独立重采样不形成自进化，快模式自我投票固化系统性错误；验证闭环除确定性执行锚定外，可用同一权重的深思自证作锚——验证能力常在而快模式不可达，把该验证算力编译进权重可零标签反超真值监督。同一代码制品可兼供真值标签、过程监督与课程信号。可执行验证器反事实变异定位盲区；全错轨迹可提炼子问题；跨题复用须变量化认证。
   - [C2W：把深思验证编译进权重](../../updates/2026-12-31/#c2w) · 2026-12-31
   - [RCTS：反思条件化的测试时强化学习](../../updates/2026-12-30/#rcts) · 2026-12-30
   - [ACE：以代码执行锚定自进化](../../updates/2026-12-25/#ace) · 2026-12-25
   - [DTR：单标签识别而非监督](../../updates/2026-12-24/#dtr) · 2026-12-24
   - [WitnessPlay：验证器反事实变异自博弈](../../updates/2026-12-22/#witnessplay) · 2026-12-22
   - [FORGE：失败轨迹引导式推理探索](../../updates/2026-12-18/#forge) · 2026-12-18
   - [VisualReasoningGym：自适应可验证题目生成](../../updates/2026-12-17/#visualreasoninggym) · 2026-12-17
   - [Variable-Loop Transformer：深层自教浅层](../../updates/2026-12-15/#variable-loop-transformer) · 2026-12-15
   - [SENS：需求驱动数据自演化](../../updates/2026-12-15/#sens) · 2026-12-15
   - [FLEx：失败差分式对比解码](../../updates/2026-12-15/#flex) · 2026-12-15
   - [BoP：可执行样例记忆复用](../../updates/2026-12-15/#bop) · 2026-12-15
   - [CoRed：失败驱动的分布重塑](../../updates/2026-12-11/#cored) · 2026-12-11
   - [Stencil：认证式冲突跨题迁移](../../updates/2026-12-08/#stencil) · 2026-12-08
   - [NoGo：冲突驱动式失败约束](../../updates/2026-12-08/#nogo) · 2026-12-08
   - [MinRSI：极简递归自我改进](../../updates/2026-12-08/#minrsi) · 2026-12-08
   - [按词元能力增益优化](../../updates/2026-12-08/#item-165) · 2026-12-08
   - [GRSP：跨任务泛化奖励自博弈](../../updates/2026-12-08/#grsp) · 2026-12-08
   - [SC2SE：纠错经验驱动技能演化](../../updates/2026-12-03/#sc2se) · 2026-12-03
   - [OPSE：零数据在策略自进化](../../updates/2026-12-03/#opse) · 2026-12-03
   - [E2SG：经验驱动流式纠错](../../updates/2026-12-03/#e2sg) · 2026-12-03
   - [多立场递归反思](../../updates/2026-12-02/#item-45) · 2026-12-02
   - [RECAST：分块信用驱动递归自改进](../../updates/2026-12-01/#recast) · 2026-12-01
   - [OPSD：错误轨迹也能自蒸馏](../../updates/2026-12-01/#opsd) · 2026-12-01
   - [TT-RSI：递归蒸馏测试时改进](../../updates/2026-11-30/#tt-rsi) · 2026-11-30
   - [DART：不确定性引导轨迹改写](../../updates/2026-11-26/#dart) · 2026-11-26
   - [TT-RSI：测试时递归自我改进](../../updates/2026-11-25/#tt-rsi) · 2026-11-25
   - [LCE：失败模式多样性诊断](../../updates/2026-11-25/#lce) · 2026-11-25
4. **推理资源动态分配**：缓存、注意力、搜索、辩论与验证应按答案影响和预期纠错净收益动态配置；搜索反馈宜尽早作用于分支并保留完整候选。共识不作正确性证据，优先可验证修复与语义回跳。
   - [PAST：测试时复用历史策略状态](../../updates/2026-12-30/#past) · 2026-12-30
   - [Inference Scaling：多样本反馈式推理搜索](../../updates/2026-12-19/#inference-scaling) · 2026-12-19
   - [COBIR：反事实干预模式路由](../../updates/2026-12-18/#cobir) · 2026-12-18
   - [EvoReasoner：隐状态几何专家级联](../../updates/2026-12-17/#evoreasoner) · 2026-12-17
   - [MAD：验证感知的选择性辩论](../../updates/2026-12-16/#mad) · 2026-12-16
   - [Circuit：反事实影响路由推理](../../updates/2026-12-16/#circuit) · 2026-12-16
   - [AJuG：求解器验证约束修复](../../updates/2026-12-16/#ajug) · 2026-12-16
   - [ValueBranch：反事实价值引导分支搜索](../../updates/2026-12-09/#valuebranch) · 2026-12-09
   - [LOrE：多智能体探索编排](../../updates/2026-12-09/#lore) · 2026-12-09
   - [Twin：耦合反事实分支探测](../../updates/2026-12-08/#twin) · 2026-12-08
   - [Splice：依赖保持式推理修复](../../updates/2026-12-08/#splice) · 2026-12-08
   - [Hedge：概率依赖式推理修复](../../updates/2026-12-08/#hedge) · 2026-12-08
   - [SparseCheck：稀疏错误定位与修复](../../updates/2026-12-05/#sparsecheck) · 2026-12-05
   - [SemCDCL：冲突驱动语义回跳](../../updates/2026-12-05/#semcdcl) · 2026-12-05
   - [CAIR：反例感知影响路由](../../updates/2026-12-05/#cair) · 2026-12-05
   - [WLTS：限宽可回溯树搜索](../../updates/2026-12-03/#wlts) · 2026-12-03
   - [QC：段落质检与无快照回退](../../updates/2026-12-03/#item-69) · 2026-12-03
   - [Tractus：温控双模决策](../../updates/2026-12-02/#tractus) · 2026-12-02
   - [EpiArb：层级残差级联路由](../../updates/2026-12-02/#epiarb) · 2026-12-02
   - [SparseRepairer：熵触发KV刷新](../../updates/2026-12-01/#sparserepairer-kv) · 2026-12-01
   - [PIC重访：位移校正式缓存复用](../../updates/2026-12-01/#pic) · 2026-12-01
   - [PGM：预览引导式选择重读](../../updates/2026-12-01/#pgm) · 2026-12-01
   - [BLaDe：贝叶斯计划引导决策](../../updates/2026-11-30/#blade) · 2026-11-30
   - [DFly2：共享目标稀疏性的推测解码](../../updates/2026-11-26/#dfly2) · 2026-11-26
   - [层级执行控制：中间状态驱动计算分配](../../updates/2026-11-25/#item-128) · 2026-11-25
   - [Turnout：自适应注意力切换](../../updates/2026-11-23/#turnout) · 2026-11-23
   - [RoCoKV：置信冗余感知缓存压缩](../../updates/2026-11-20/#rocokv) · 2026-11-20
5. **最小充分推理状态**：视觉、空间与长链状态应保留任务注意、答案可读性、执行语义及依赖闭包；长文档可先压成笔记再切断原KV，以降低逐步解码成本。循环纠错须更新有效上下文。
   - [SceneCompiler：按需三维场景编译](../../updates/2026-12-19/#scenecompiler) · 2026-12-19
   - [Closed-Book Thinking：笔记切断KV读取](../../updates/2026-12-19/#closed-book-thinking-kv) · 2026-12-19
   - [LiveSpace：在线空间记忆推理](../../updates/2026-12-15/#livespace) · 2026-12-15
   - [ProofKV：完整证据链KV记忆](../../updates/2026-12-10/#proofkv-kv) · 2026-12-10
   - [Push：记忆驱动循环纠错](../../updates/2026-12-09/#push) · 2026-12-09
   - [LT/FLT：跨循环更新揭示冻结KV瓶颈](../../updates/2026-12-09/#lt-flt-kv) · 2026-12-09
   - [LIFE-VLR：视觉潜态全周期优化](../../updates/2026-12-03/#life-vlr) · 2026-12-03
   - [一步记忆：提升自博弈容错](../../updates/2026-12-02/#item-64) · 2026-12-02
   - [TruSuCo：局部续写驱动的状态压缩](../../updates/2026-11-25/#trusuco) · 2026-11-25
   - [Markovian Reasoning LLM：结构化状态缓存压缩](../../updates/2026-11-24/#markovian-reasoning-llm) · 2026-11-24
   - [ORION：精确规范状态监督](../../updates/2026-11-23/#orion) · 2026-11-23
6. **预算塑造停止策略**：长度上限与自蒸馏会内化停止策略；效率奖励须以任务成功为门控。早停可用答案分布稳定性生成候选停点，再按预期纠错收益分配预算；短链不等于有效计算。
   - [SkipStop：无验证器自蒸馏早停](../../updates/2026-12-17/#skipstop) · 2026-12-17
   - [仅惩罚正确答案的长度塑形](../../updates/2026-12-17/#item-95) · 2026-12-17
   - [Kerf：配对评估轨迹级早停](../../updates/2026-12-16/#kerf) · 2026-12-16
   - [SteerNavy：小导航器动态验收修复](../../updates/2026-12-15/#steernavy) · 2026-12-15
   - [OPSD：自动化诱发思维坍缩](../../updates/2026-12-12/#opsd) · 2026-12-12
   - [Sophon-Realtime v2：主播—制片人边想边说](../../updates/2026-12-10/#sophon-realtime-v2) · 2026-12-10
   - [Commit Then Explore：推理早承诺晚探索](../../updates/2026-12-08/#commit-then-explore) · 2026-12-08
   - [SeDER：自教学推理重定向与早停](../../updates/2026-12-03/#seder) · 2026-12-03
   - [RLD：潜动态校正式循环推理](../../updates/2026-12-03/#rld) · 2026-12-03
   - [Budget Forcing：强制续想收益审计](../../updates/2026-12-03/#budget-forcing) · 2026-12-03
   - [Forget Faster, Think Shorter：记忆衰减缩短推理](../../updates/2026-12-01/#forget-faster-think-shorter) · 2026-12-01
   - [推理强度训练：密集目标分离强度层级](../../updates/2026-11-25/#item-56) · 2026-11-25
   - [Budget Internalization：固定预算内化约束](../../updates/2026-11-20/#budget-internalization) · 2026-11-20
7. **强化学习起飞条件**：SFT须建立输出结构、排除捷径并匹配任务配比；RLVR验证器应增加独立行为约束，而非堆叠冗余测试。RL起飞取决于步骤依赖与奖励跃迁阶，采样按成本或不确定性分配。
   - [约束计数：多样验证器提升RLVR](../../updates/2026-12-19/#rlvr) · 2026-12-19
   - [Matched-Outcome Paradox：奖励跃迁刻画信用分配](../../updates/2026-12-18/#matched-outcome-paradox) · 2026-12-18
   - [ReaDMi：任务感知推理数据配比](../../updates/2026-12-10/#readmi) · 2026-12-10
   - [CARAT：对比感知逐词元分配](../../updates/2026-12-09/#carat) · 2026-12-09
   - [AlgeScope：协调质量决定RL潜力](../../updates/2026-12-08/#algescope-rl) · 2026-12-08
   - [AGN：自适应组数抑制遗忘](../../updates/2026-12-08/#agn) · 2026-12-08
   - [MATH-Perturb：RLVR放大旧答案偏置](../../updates/2026-12-04/#math-perturb-rlvr) · 2026-12-04
   - [PAC后训练理论：刻画可学性边界](../../updates/2026-12-03/#pac) · 2026-12-03
   - [解耦基座与强化学习贡献](../../updates/2026-12-03/#item-81) · 2026-12-03
   - [Steepest Paths First：Fisher几何解耦推理强化](../../updates/2026-12-02/#steepest-paths-first-fisher) · 2026-12-02
   - [不可约监督驱动组合泛化](../../updates/2026-12-01/#item-136) · 2026-12-01
   - [U-Statistics-Powered LLM Reasoning：悲观估计自适应组规模](../../updates/2026-11-26/#u-statistics-powered-llm-reasoning) · 2026-11-26
   - [强化学习解耦推理形式与功能](../../updates/2026-11-23/#item-53) · 2026-11-23
   - [成功组数预测强化学习起飞](../../updates/2026-11-20/#item-44) · 2026-11-20
8. **策略多样性维护**：对已会题目继续做离模探索并自蒸馏不同正确解，可将冗余正确奖励转成策略多样性，避免坍缩到单一路径。
   - [ROAM-GRPO：离模策略挖掘](../../updates/2026-11-20/#roam-grpo) · 2026-11-20
9. **局部信用分配**：信用粒度须受同尺度估值保真度约束；奖励应对齐规划、步骤、分叉与修正时机，避免密集误差或终局补救掩盖漏检。结果奖励的增益主要来自对轨迹上游token的隐式过程监督，末段监督近乎冗余，显式步级奖励宜补其盲区而非全程加密；内部信号须由独立优势与错误检测校准。
   - [SUTRA：RLVR 实为强化上游可靠推理](../../updates/2026-12-31/#sutra-rlvr) · 2026-12-31
   - [RCTS：反思条件化的测试时强化学习](../../updates/2026-12-30/#rcts) · 2026-12-30
   - [VDRA：价值分散引导的推演分配](../../updates/2026-12-18/#vdra) · 2026-12-18
   - [GEMTA：推理几何信用分配](../../updates/2026-12-17/#gemta) · 2026-12-17
   - [Fidelity-Resolution Principle：信用粒度匹配估值保真度](../../updates/2026-12-17/#fidelity-resolution-principle) · 2026-12-17
   - [CA-VAL：自生信用信号评测](../../updates/2026-12-17/#ca-val) · 2026-12-17
   - [PRM互补性：学习式分步融合](../../updates/2026-12-15/#prm) · 2026-12-15
   - [推理修正时机三因素分解](../../updates/2026-12-15/#item-81) · 2026-12-15
   - [显式裁决驱动自纠错](../../updates/2026-12-15/#item-129) · 2026-12-15
   - [ProcessLID：内在维度逐步奖励](../../updates/2026-12-12/#processlid) · 2026-12-12
   - [Double Take：可验证感知与多轮GRPO](../../updates/2026-12-10/#double-take-grpo) · 2026-12-10
   - [VISOR：分段强化与自反思蒸馏](../../updates/2026-12-09/#visor) · 2026-12-09
   - [ReLPO：共享势能信用分配](../../updates/2026-12-09/#relpo) · 2026-12-09
   - [PAIRS：配对动作因果适应](../../updates/2026-12-09/#pairs) · 2026-12-09
   - [VERST：可验证结构过程监督](../../updates/2026-12-08/#verst) · 2026-12-08
   - [兄弟动作价值：局部搜索信用分配](../../updates/2026-12-08/#item-90) · 2026-12-08
   - [ARG：结果门控重读信用分配](../../updates/2026-12-08/#arg) · 2026-12-08
   - [4B Lean Prover：等预算比较EI与GRPO](../../updates/2026-12-08/#4b-lean-prover-ei-grpo) · 2026-12-08
   - [RLVR：胜率提升不等于可靠推理](../../updates/2026-12-05/#rlvr) · 2026-12-05
   - [Duet-PRM：规划与步骤奖励解耦](../../updates/2026-12-03/#duet-prm) · 2026-12-03
   - [SPRM：合作博弈式过程奖励归因](../../updates/2026-12-01/#sprm) · 2026-12-01
   - [RECAST：分块信用驱动递归自改进](../../updates/2026-12-01/#recast) · 2026-12-01
   - [上下文价值学习：词元级信用分配](../../updates/2026-11-30/#item-31) · 2026-11-30
   - [VeriLogic：可验证逻辑轨迹强化学习](../../updates/2026-11-28/#verilogic) · 2026-11-28
   - [SAEPO：稀疏自编码器引导信用分配](../../updates/2026-11-28/#saepo) · 2026-11-28
   - [BRIAR：分岔引导的信念平滑](../../updates/2026-11-26/#briar) · 2026-11-26
   - [MSPO：模块特定信用分配](../../updates/2026-11-25/#mspo) · 2026-11-25
   - [AnchorCredit：输出锚定式信用分配](../../updates/2026-11-25/#anchorcredit) · 2026-11-25
   - [CreditFilter：熵秩校准的词元信用分配](../../updates/2026-11-23/#creditfilter) · 2026-11-23
10. **优化信号共适应**：优化对象应对齐测试时采样器；离线专家还须与当前策略分布统计一致。控熵须分账状态访问与状态内更新；策略漂移时用低方差稳健目标，内部信号仅作平局裁决。
    - [BDRL：按采样预算分布优化](../../updates/2026-12-16/#bdrl) · 2026-12-16
    - [MO3：奖励触发式专家监督](../../updates/2026-12-15/#mo3) · 2026-12-15
    - [Entropy Ledger：状态内与选择熵分账](../../updates/2026-12-15/#entropy-ledger) · 2026-12-15
    - [APEX：离策略引导与在策略探索平衡](../../updates/2026-12-15/#apex) · 2026-12-15
    - [Stopped-Sum：自适应采样目标控制](../../updates/2026-12-10/#stopped-sum) · 2026-12-10
    - [VISTA：约束轨迹逻辑恢复](../../updates/2026-12-08/#vista) · 2026-12-08
    - [PAC：预训练对齐价值建模](../../updates/2026-12-08/#pac) · 2026-12-08
    - [FT-GRPO：平局奖励注意力探针](../../updates/2026-12-08/#ft-grpo) · 2026-12-08
    - [偏好信号消融：欠优化掩盖推理迁移](../../updates/2026-12-05/#item-125) · 2026-12-05
    - [Olmo 3：强化学习认知选择机制](../../updates/2026-12-03/#olmo-3) · 2026-12-03
    - [Sampler Replay：采样器状态重放](../../updates/2026-12-01/#sampler-replay) · 2026-12-01
    - [RFPO：无比率稳健策略优化](../../updates/2026-12-01/#rfpo) · 2026-12-01
    - [RECAST：分块信用驱动递归自改进](../../updates/2026-12-01/#recast) · 2026-12-01
    - [Beyond Sharpening：适当评分策略优化](../../updates/2026-12-01/#beyond-sharpening) · 2026-12-01
    - [Advantage Matching：策略比率与软优势对齐](../../updates/2026-12-01/#advantage-matching) · 2026-12-01
    - [Bregman Tilting：散度几何引导解码](../../updates/2026-11-30/#bregman-tilting) · 2026-11-30
    - [VOPD：验证器引导的稠密蒸馏](../../updates/2026-11-25/#vopd) · 2026-11-25
    - [EPRO：不完美预测下的鲁棒策略优化](../../updates/2026-11-25/#epro) · 2026-11-25
    - [ELGO：循环外推自教师强化学习](../../updates/2026-11-25/#elgo) · 2026-11-25
    - [PAIR-MED：策略奖励交替优化](../../updates/2026-11-21/#pair-med) · 2026-11-21
11. **推理过程忠实性**：答案正确、可读思维链、形式核验或可微数值读出都不能单独证明过程忠实；应以反事实编辑和一致性约束联合检查文字理由、内部依赖与最终结论。
    - [OpenAI：896 页证明 BSD 秩猜想](../../updates/2026-12-22/#openai-896-bsd) · 2026-12-22
    - [数值读出：一致性正则化概率预测](../../updates/2026-12-16/#item-50) · 2026-12-16
    - [RiverBio：反事实生态推理评测](../../updates/2026-12-15/#riverbio) · 2026-12-15
    - [WISE-GRPO：弱模型证据可恢复奖励](../../updates/2026-12-13/#wise-grpo) · 2026-12-13
    - [OpenAI数学手稿：算术张量几何证猜想](../../updates/2026-12-13/#openai) · 2026-12-13
    - [思维链错误自激级联诊断](../../updates/2026-12-09/#item-116) · 2026-12-09
    - [Tandem Training：弱伙伴协同训练](../../updates/2026-12-08/#tandem-training) · 2026-12-08
    - [光滑四维庞加莱猜想：AI辅助形式化反证](../../updates/2026-12-08/#item-22) · 2026-12-08
    - [Tracepiler：程序语义化推理验证](../../updates/2026-12-05/#tracepiler) · 2026-12-05
    - [RLVR：胜率提升不等于可靠推理](../../updates/2026-12-05/#rlvr) · 2026-12-05
    - [高阶符号引导：忠实团队行为预测](../../updates/2026-12-05/#item-123) · 2026-12-05
    - [CUMath：本科数学逐步推理评测](../../updates/2026-12-05/#cumath) · 2026-12-05
    - [zk-CoT：弱PRF隐藏思维链](../../updates/2026-12-03/#zk-cot-prf) · 2026-12-03
    - [ReGAP：时序证据依赖评测](../../updates/2026-12-02/#regap) · 2026-12-02
    - [Gemini 4 Carbon：阴影边界证明覆盖猜想](../../updates/2026-12-01/#gemini-4-carbon) · 2026-12-01
    - [VeriLogic：可验证逻辑轨迹强化学习](../../updates/2026-11-28/#verilogic) · 2026-11-28
    - [置信度注入揭示自监控失效](../../updates/2026-11-28/#item-28) · 2026-11-28
    - [FOL-Proof：确定性语义验证](../../updates/2026-11-26/#fol-proof) · 2026-11-26
    - [CLR：无痕隐藏目标推理](../../updates/2026-11-25/#clr) · 2026-11-25
    - [APRM：内部注意力过程奖励](../../updates/2026-11-25/#aprm) · 2026-11-25
    - [二维推理：语义图量化推理忠实与效率](../../updates/2026-11-24/#item-67) · 2026-11-24
12. **外部能力内化**：外部轨迹与教师标注可作脚手架；自身轨迹逐词自监督可取代稀疏终局奖励。增益须过随机奖励对照，排除裁剪放大先验；教师偏好压难题Pass@k，须护难题覆盖与探索熵。
    - [RLVR高引Top10：在策略自蒸馏成新主线](../../updates/2026-12-31/#rlvr-top10) · 2026-12-31
    - [在策略自蒸馏：KL逐点裁剪与训练后期漂移](../../updates/2026-12-30/#item-63) · 2026-12-30
    - [在策略蒸馏：泛化界与Pass@k权衡](../../updates/2026-12-26/#pass-k) · 2026-12-26
    - [Jupiter：思维模式评审式自蒸馏](../../updates/2026-12-26/#jupiter) · 2026-12-26
    - [SAFER：饱和感知监督分配](../../updates/2026-12-19/#safer) · 2026-12-19
    - [Sumeru-4B：熵保留式多教师蒸馏](../../updates/2026-12-16/#sumeru-4b) · 2026-12-16
    - [MinCPSD：最小对比式在策略自蒸馏](../../updates/2026-12-16/#mincpsd) · 2026-12-16
    - [BubbleTune：服务空闲算力蒸馏经验](../../updates/2026-12-15/#bubbletune) · 2026-12-15
    - [Knack：异步教师在线蒸馏](../../updates/2026-12-10/#knack) · 2026-12-10
    - [IPD：迭代提示蒸馏域适配](../../updates/2026-12-08/#ipd) · 2026-12-08
    - [Echo Distillation：重复提示自蒸馏](../../updates/2026-12-08/#echo-distillation) · 2026-12-08
    - [SSA：选择性自锚定蒸馏](../../updates/2026-12-03/#ssa) · 2026-12-03
    - [SeDo：步骤丢弃增强隐式推理](../../updates/2026-12-03/#sedo) · 2026-12-03
    - [ReMVP：轨迹反馈递归技能生成](../../updates/2026-12-02/#remvp) · 2026-12-02
    - [TRA：反向教师对齐激活深思考](../../updates/2026-12-01/#tra) · 2026-12-01
    - [τ-OPSD：行为特质特权蒸馏](../../updates/2026-12-01/#opsd-2) · 2026-12-01
    - [OPSD：错误轨迹也能自蒸馏](../../updates/2026-12-01/#opsd) · 2026-12-01
    - [BaseRSI：免训练框架内化](../../updates/2026-12-01/#basersi) · 2026-12-01
    - [S-Mind：空间令牌内化多视图几何](../../updates/2026-11-26/#s-mind) · 2026-11-26
    - [Tool-to-Self：视觉工具能力内化](../../updates/2026-11-24/#tool-to-self) · 2026-11-24
    - [GLiDE：推理蒸馏单遍决策](../../updates/2026-11-20/#glide) · 2026-11-20
13. **领域推理脚手架**：领域与模态推理不会仅靠规模或后训练自动迁移；可执行规则先行的任务生成能兼顾开放性、标签核验与捷径抑制，冻结骨干时再搜索或预测证据与动作结果。
    - [RuleZero：规则优先视觉自博弈](../../updates/2026-12-17/#rulezero) · 2026-12-17
    - [VideoGym：七级视频推理泛化评测](../../updates/2026-12-16/#videogym) · 2026-12-16
    - [Vectaix C1：双语化学推理融合](../../updates/2026-12-10/#vectaix-c1) · 2026-12-10
    - [AGER：证书引导证据复查](../../updates/2026-12-09/#ager) · 2026-12-09
    - [Passive VLMs：证据预测式主动感知](../../updates/2026-12-05/#passive-vlms) · 2026-12-05
    - [SpatialDarwin：空间推理脚手架演化](../../updates/2026-12-04/#spatialdarwin) · 2026-12-04
    - [Quartet4D：问题对齐的相对轨迹](../../updates/2026-12-04/#quartet4d) · 2026-12-04
    - [LLM-GRCR：批评中心式规划精炼](../../updates/2026-12-03/#llm-grcr) · 2026-12-03
    - [Solve Vision with Code：程序合成式视觉推理](../../updates/2026-11-28/#solve-vision-with-code) · 2026-11-28
    - [ThinkMorph-SSL：前置任务扩展交错推理](../../updates/2026-11-26/#thinkmorph-ssl) · 2026-11-26
    - [科学论证迁移：显式脚手架训练](../../updates/2026-11-23/#item-25) · 2026-11-23
    - [Space-X：证据链驱动空间自进化](../../updates/2026-11-21/#space-x) · 2026-11-21
14. **参数适配几何**：参数适配应匹配预训练结构的可达更新流形；改变计算方式可冻结骨干重接图，或把递归执行作为训练偏置——循环精度与短思维链收益应归因逐词元计算扩展而非参数复用，参数绑定仅是省显存手段。持续合并宜对齐生成潜空间，严格稳定会排除周期能力。
    - [循环收益来自计算扩展非参数复用](../../updates/2027-01-02/#item-3) · 2027-01-02
    - [LoopBit：低比特循环精炼](../../updates/2026-12-12/#loopbit) · 2026-12-12
    - [MiMiMo：专家绑定式循环架构](../../updates/2026-12-11/#mimimo) · 2026-12-11
    - [Latent Depth Recursion：递归感知后训练](../../updates/2026-12-08/#latent-depth-recursion) · 2026-12-08
    - [严格稳定性：可靠计数能力上限](../../updates/2026-12-08/#item-64) · 2026-12-08
    - [APT：冻结骨干的架构后训练](../../updates/2026-12-03/#apt) · 2026-12-03
    - [Latent Merger：潜空间LoRA合并](../../updates/2026-11-26/#latent-merger-lora) · 2026-11-26
    - [Structure Over Scale：结构化适配防秩坍缩](../../updates/2026-11-23/#structure-over-scale) · 2026-11-23
15. **成本、稳健与溯源评测**：评测须同时披露测试框架、准确率、Token、时延、显存、单位成本与采样预算；能力扩展要超过精确盲猜基线。用扰动、消融、因果干预和跨模型迁移查捷径，并开放过程资产。
    - [When Agents Can Rewrite Model Weights：权重编辑能控行为、不能增能力](../../updates/2026-12-30/#when-agents-can-rewrite-model-weights) · 2026-12-30
    - [在策略自蒸馏：KL逐点裁剪与训练后期漂移](../../updates/2026-12-30/#item-63) · 2026-12-30
    - [GPT-6.3 Astra：框架敏感的ARC新纪录](../../updates/2026-12-17/#gpt-6-3-astra-arc) · 2026-12-17
    - [精确运气基线判别能力扩展](../../updates/2026-12-15/#item-128) · 2026-12-15
    - [Beyond Loop Escape：循环视野截断编辑](../../updates/2026-12-15/#beyond-loop-escape) · 2026-12-15
    - [FM-Pochi-32B：全流程开放数学推理](../../updates/2026-12-12/#fm-pochi-32b) · 2026-12-12
    - [Explain First, Abstain Less：解释前置绕过拒答](../../updates/2026-12-12/#explain-first-abstain-less) · 2026-12-12
    - [LoopMax：循环深度推测解码](../../updates/2026-12-09/#loopmax) · 2026-12-09
    - [Commit Then Explore：推理早承诺晚探索](../../updates/2026-12-08/#commit-then-explore) · 2026-12-08
    - [Blind RL：无视觉训练检验视觉接地](../../updates/2026-12-08/#blind-rl) · 2026-12-08
    - [小模型RLVR：多维评测揭示隐性失效](../../updates/2026-12-05/#rlvr-2) · 2026-12-05
    - [MATH-Perturb：RLVR放大旧答案偏置](../../updates/2026-12-04/#math-perturb-rlvr) · 2026-12-04
    - [Logical Equivariance：等价表述一致性训练](../../updates/2026-12-02/#logical-equivariance) · 2026-12-02
    - [PIC重访：位移校正式缓存复用](../../updates/2026-12-01/#pic) · 2026-12-01
    - [Online Learning for LLMs：激活保留免重放训练](../../updates/2026-12-01/#online-learning-for-llms) · 2026-12-01
    - [Gemini 4 Neon：低成本高分推理](../../updates/2026-11-25/#gemini-4-neon) · 2026-11-25
    - [Gemini 4 Hydrogen：半量Token高分推理](../../updates/2026-11-21/#gemini-4-hydrogen-token) · 2026-11-21
<!-- experience-seen: 2026-12-26/jupiter 2026-12-26/pass-k 2026-12-30/contrastflow 2026-12-30/item-63 2026-12-30/past 2026-12-30/rcts 2026-12-30/when-agents-can-rewrite-model-weights 2026-12-31/c2w 2026-12-31/rlvr-top10 2026-12-31/sutra-rlvr 2026-12-31/ttl 2027-01-02/item-3 -->
<!-- research-experience:end -->

## 相关工作

**代码 / 框架**
- [LASER](https://github.com/pratyushasharma/laser) — 层选择性降秩：去除权重 SVD 高阶分量可提升推理精度，仅前向自适应代表工作的对比基线
- [MeZO](https://github.com/princeton-nlp/MeZO) — 仅用前向传播的零阶优化微调 LLM
- [Transformer²（self-adaptive-llms）](https://github.com/SakanaAI/self-adaptive-llms) — Sakana AI：推理时调整权重奇异值实现自适应

**论文：推理服务中的自适应**
- [Efficient LLM Adaptation with Forward-Only Passes (NeurIPS 2026)](https://arxiv.org/abs/2611.10610) — 利用 SVD 分量激活的角度集中度做仅前向搜索，定位并降秩权重矩阵；[NeurIPS 页面](https://neurips.cc/virtual/2026/loc/atlanta/poster/148809)
- [Backpropagation-Free Learning: On the Emergence of Forward-Only Algorithms](https://doi.org/10.36227/techrxiv.176739859.93468234/v1) — 同一团队的仅前向学习综述（TechRxiv 2026）
- [The Truth is in There: Layer-Selective Rank Reduction (LASER)](https://arxiv.org/abs/2312.13558) — 选择性降秩提升 LLM 推理能力
- [Fine-Tuning Language Models with Just Forward Passes (MeZO)](https://arxiv.org/abs/2305.17333) — 零阶优化，显存与推理相当
- [Revisiting Zeroth-Order Optimization for Memory-Efficient LLM Fine-Tuning: A Benchmark](https://arxiv.org/abs/2402.11592) — 零阶优化微调 LLM 的系统基准
- [Evolution Strategies at Scale: LLM Fine-Tuning Beyond Reinforcement Learning](https://arxiv.org/abs/2509.24372) — 进化策略在十亿级参数上直接微调 LLM
- [The Forward-Forward Algorithm](https://arxiv.org/abs/2212.13345) — Hinton 提出的以两次前向替代反向传播的学习算法
- [Transformer-Squared: Self-adaptive LLMs](https://arxiv.org/abs/2501.06252) — 推理时按任务调节奇异值的自适应 LLM
- [Self-Adapting Language Models (SEAL)](https://arxiv.org/abs/2506.10943) — 模型自生成微调数据与更新指令实现自适应
- [Test-Time Training on Nearest Neighbors for LLMs](https://arxiv.org/abs/2305.18466) — 测试时检索近邻并微调的 TTT 方法
- [Tent: Fully Test-time Adaptation by Entropy Minimization](https://arxiv.org/abs/2006.10726) — 经典测试时自适应
- [Learning to (Learn at Test Time): RNNs with Expressive Hidden States](https://arxiv.org/abs/2407.04620) — 把测试时训练内化为序列层
- [Titans: Learning to Memorize at Test Time](https://arxiv.org/abs/2501.00663) — 测试时学习记忆的神经记忆模块
- [ASVD: Activation-aware SVD for Compressing LLMs](https://arxiv.org/abs/2312.05821) — 激活感知的 SVD 压缩
- [SVD-LLM: Truncation-aware SVD for LLM Compression](https://arxiv.org/abs/2403.07378) — 截断感知的 SVD 压缩
- [PiSSA: Principal Singular Values and Singular Vectors Adaptation](https://arxiv.org/abs/2404.02948) — 基于主奇异分量的 PEFT
- [LoRA: Low-Rank Adaptation of Large Language Models](https://arxiv.org/abs/2106.09685) — 依赖反向传播的低秩适配基线

**论文：思维推理中的自进化**
- [STaR: Bootstrapping Reasoning With Reasoning](https://arxiv.org/abs/2203.14465) — 用自己生成的正确推理自举训练，推理自进化的经典起点
- [DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via RL](https://arxiv.org/abs/2501.12948) — 纯 RL 激发长链推理与自我反思
- [TTRL: Test-Time Reinforcement Learning](https://arxiv.org/abs/2504.16084) — 在无标注测试数据上以多数投票为奖励进行 RL
- [Learning to Reason without External Rewards](https://arxiv.org/abs/2505.19590) — 以模型自信度为内在奖励强化推理
- [Absolute Zero: Reinforced Self-play Reasoning with Zero Data](https://arxiv.org/abs/2505.03335) — 自我出题、自我求解的零数据推理自进化
- [The Entropy Mechanism of RL for Reasoning Language Models](https://arxiv.org/abs/2505.22617) — 推理 RL 中的熵坍缩与探索机制
- [Scaling LLM Test-Time Compute Optimally](https://arxiv.org/abs/2408.03314) — 推理时算力的最优扩展可胜过扩大参数
- [Can 1B LLM Surpass 405B LLM? Rethinking Compute-Optimal Test-Time Scaling](https://arxiv.org/abs/2502.06703) — 计算最优的测试时扩展策略
- [s1: Simple test-time scaling](https://arxiv.org/abs/2501.19393) — 预算强制（budget forcing）控制思考长度
- [Do NOT Think That Much for 2+3=? On the Overthinking of o1-Like LLMs](https://arxiv.org/abs/2412.21187) — 推理模型的过度思考问题
- [Self-Refine: Iterative Refinement with Self-Feedback](https://arxiv.org/abs/2303.17651) — 推理时自我反馈迭代改进
- [Reflexion: Language Agents with Verbal Reinforcement Learning](https://arxiv.org/abs/2303.11366) — 以语言反思形式积累经验
- [Buffer of Thoughts: Thought-Augmented Reasoning with LLMs](https://arxiv.org/abs/2406.04271) — 沉淀并复用高层思维模板
- [Dynamic Cheatsheet: Test-Time Learning with Adaptive Memory](https://arxiv.org/abs/2504.07952) — 推理时持续积累可复用解题策略
- [ReasoningBank: Scaling Agent Self-Evolving with Reasoning Memory](https://arxiv.org/abs/2509.25140) — 从成功与失败中提炼推理记忆，实现测试时自进化

**综述 / 报道**
- [NeurIPS 2026 | 如何让LLM在推理中不断进化](https://mp.weixin.qq.com/s/WgJNWHiUImUiQmKu-mYevQ) — 机器之心对 *Efficient LLM Adaptation with Forward-Only Passes* 的中文解读，属于本方向"推理服务"一侧。需注意：论文方法是一次性的仅前向搜索与降秩，"服务期间在线实时适应、持续进化"是文末对未来应用的展望，而非论文已验证的结果
