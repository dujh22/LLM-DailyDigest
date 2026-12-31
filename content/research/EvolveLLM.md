+++
title = 'EvolveLLM'
proposer = '杜晋华'
since = '2026-08-12'
date = 2026-08-12T00:00:00+08:00
draft = false
toc = true
+++

# EvolveLLM

> 研究方向：**大语言模型（LLM）的自我进化 / 自我改进**——在尽量少依赖人工标注的前提下，让基础模型持续提升自身能力。与聚焦"推理"的 [[EvolveLRM]] 互补，覆盖更通用的基础模型自进化。

## 研究范畴

EvolveLLM 是关于**大语言模型自我进化 / 自我改进**的通用研究方向，涵盖：自生成数据 / 自指令、自我奖励与偏好学习（Self-Rewarding、RLAIF、迭代 DPO）、自我博弈（Self-Play）、自我精炼 / 自我纠正（Self-Refine、CRITIC）、推理时自我改进（ITSI），以及持续学习与遗忘。社区关注的核心问题包括：自我改进的边界（提升是否单调、是否存在上限或退化）、自我奖励 / 自评判的系统性偏差如何度量与缓解、合成数据与自迭代是否引发模型崩溃（model collapse）、持续学习中如何平衡新能力与灾难性遗忘，以及推理时自我改进（不重训）的可靠性与成本。

## 研究挑战

- 奖励作弊（reward hacking）与退化解。
- 偏差、幻觉与错误沿迭代累积。
- 自我进化系统的对齐、安全与可控性。
- 评测有效性：如何评估一个持续变化的系统。
- 算力与数据成本随迭代轮次膨胀。

## 自研项目

- [EvolveLLM](https://github.com/dujh22/EvolveLLM) — 博士课题《Toward True ASI / 走向真正的 ASI》承载仓库，含开题材料与综述《大语言模型复杂推理的自我进化机制：研究综述与前沿展望》。
- [Daily-Work-Log-Public](https://github.com/dujh22/Daily-Work-Log-Public) — 公开个人工作日志：每日日志、LLM 学习笔记、工作记录、获奖与运动（中文撰写、英文 kebab-case 目录）。
- [Daily-Work-Log-Private](https://github.com/dujh22/Daily-Work-Log-Private) — 私有科研知识库 / 个人科研操作系统，以 AI 学术研究（LLM 逻辑推理、自进化、评估、RLVR、蒸馏、推理时计算）为主线，含草稿、方法论 SOP 与沟通记录。
- [Dujinhua-wiki](https://github.com/dujh22/Dujinhua-wiki) — 基于 MkDocs 的个人知识库 wiki。
- [Dujinhua-wiki-Source](https://github.com/dujh22/Dujinhua-wiki-Source) — 上述 wiki 的源码仓库。
- [MetaEvaluation](https://github.com/dujh22/MetaEvaluation) — 元评测（meta-evaluation）相关仓库。
- [AutoLLM](https://github.com/dujh22/AutoLLM) — LLM 自动化相关仓库。

## 自研洞察

<!-- human-only:start 自研洞察｜仅限人类手动编辑：AI 与自动化流程不得修改，确需修改必须先询问人类并获得同意 -->

1. 可衡量 + Looping = 持续进化

<!-- human-only:end 自研洞察 -->

## 自研经验

<!-- human-only:start 自研经验｜仅限人类手动编辑：AI 与自动化流程不得修改，确需修改必须先询问人类并获得同意 -->

*（待人工补充）*

<!-- human-only:end 自研经验 -->

## 研究经验

<!-- research-experience:start｜随日报整备自动更新：每条经验是面向整个研究社区的洞察或方法论，后附支撑它的具体工作。可人工修订，下次自动更新会在此基础上增量合并 -->
1. **可审计改进闭环**：递归改进宜以改进能力而非任务表现为目标；更优答案未带来更快学习，瓶颈在巩固与干扰；单独有益机制共享学习者可联合致退化而自评仍显进展，审计须以耦合系统为单位。
   - [ReAscent：蒸馏重启递归自我改进](../../updates/2026-12-30/#reascent) · 2026-12-30
   - [Do Better Answers Make Better Learners?：自答巩固式递归自我改进检验](../../updates/2026-12-29/#do-better-answers-make-better-learners) · 2026-12-29
   - [RSD：多机制耦合致递归自退化](../../updates/2026-12-22/#rsd) · 2026-12-22
   - [R^3：改写改进者自身的递归自改进](../../updates/2026-12-22/#r-3) · 2026-12-22
   - [Sage Evolve：黑盒动态观测自进化](../../updates/2026-12-17/#sage-evolve) · 2026-12-17
   - [Variable-Loop Transformer：深层自教浅层](../../updates/2026-12-15/#variable-loop-transformer) · 2026-12-15
   - [M-RSI：元研究双循环自进化](../../updates/2026-12-15/#m-rsi) · 2026-12-15
   - [RSI元分析：递归增益不加速](../../updates/2026-12-11/#rsi) · 2026-12-11
   - [ZGCM-1.5-27B：环境任务递归后训练](../../updates/2026-12-08/#zgcm-1-5-27b) · 2026-12-08
   - [裁判视野审计：可见答案改变测量构念](../../updates/2026-12-05/#item-77) · 2026-12-05
   - [Gemini：智能体驱动模型自迭代](../../updates/2026-12-04/#gemini) · 2026-12-04
   - [Taught Alike, Graded Alike：共享评测偏差溯源](../../updates/2026-12-03/#taught-alike-graded-alike) · 2026-12-03
   - [TAME：自改进更新的统计验收](../../updates/2026-12-01/#tame) · 2026-12-01
   - [Resolution Blind Spot：代理评测盲区审计](../../updates/2026-12-01/#resolution-blind-spot) · 2026-12-01
   - [可执行环境持续学习：执行验证式技能积累](../../updates/2026-12-01/#item-72) · 2026-12-01
   - [Gemini：研发流水线递归自改进](../../updates/2026-12-01/#gemini) · 2026-12-01
   - [801：小闭环驱动前沿预训练](../../updates/2026-11-29/#801) · 2026-11-29
   - [GLM-5.5：多模型后训练汇流式RSI](../../updates/2026-11-25/#glm-5-5-rsi) · 2026-11-25
   - [E2L：梯度对齐经验演化](../../updates/2026-11-25/#e2l) · 2026-11-25
   - [TrainExplorer：规划解耦式后训练探索](../../updates/2026-11-17/#trainexplorer) · 2026-11-17
   - [Post-Training RSI：后训练全栈递归](../../updates/2026-11-17/#post-training-rsi) · 2026-11-17
   - [No Second Run：预训练RSI炼出801-30B-A3B模型](../../updates/2026-11-14/#no-second-run-rsi-801-30b-a3b) · 2026-11-14
   - [Third Eye：递归自我改进的长期效用评估](../../updates/2026-11-12/#third-eye) · 2026-11-12
   - [百度披露 ERNIE Evolve 递归自我改进进展，已用于文心 5.5 Flash 研发](../../updates/2026-11-12/#ernie-evolve-5-5-flash) · 2026-11-12
   - [Recursa：递归自我改进的基础模型系统](../../updates/2026-11-06/#recursa) · 2026-11-06
   - [CARE：面向生产客服智能体的证据驱动递归自我改进](../../updates/2026-11-06/#care) · 2026-11-06
   - [RSI-Master：受控实验驱动的自主模型改进](../../updates/2026-10-30/#rsi-master) · 2026-10-30
   - [RKI：状态感知的递归知识改进框架](../../updates/2026-10-29/#rki) · 2026-10-29
2. **自适应任务刷新**：零数据自训练宜先探针定位知识缺口，按主题与难度生成可验证任务、预算投薄弱区；无验证器时以能力边界选任务、进度排序造奖励；无参考解时宜先自生成可执行环境定义改进度量，以击败自设基线代对答案，防能力锁死与奖励退化。题池以未见任务迁移增益刷新，同质加难会耗尽信号。
   - [CREST：无参考解的自进化优化环境](../../updates/2026-12-31/#crest) · 2026-12-31
   - [CoEMA：技能环境双向共进化](../../updates/2026-12-30/#coema) · 2026-12-30
   - [RIPPLE：无监督三角色递归自改进](../../updates/2026-12-22/#ripple) · 2026-12-22
   - [EVERA：可验证经验驱动的免数据自进化](../../updates/2026-12-22/#evera) · 2026-12-22
   - [SENS：需求驱动数据自演化](../../updates/2026-12-15/#sens) · 2026-12-15
   - [C-Vis：自主课程定向自进化](../../updates/2026-12-11/#c-vis) · 2026-12-11
   - [ZGCM-1.5-27B：环境任务递归后训练](../../updates/2026-12-08/#zgcm-1-5-27b) · 2026-12-08
   - [GRSP：跨任务泛化奖励自博弈](../../updates/2026-12-08/#grsp) · 2026-12-08
   - [CASE：能力边界靶向课程生成](../../updates/2026-12-08/#case) · 2026-12-08
   - [OPSE：零数据在策略自进化](../../updates/2026-12-03/#opse) · 2026-12-03
   - [可执行环境持续学习：执行验证式技能积累](../../updates/2026-12-01/#item-72) · 2026-12-01
   - [The Frontier Must Grow：验证前沿扩展训练](../../updates/2026-11-17/#the-frontier-must-grow) · 2026-11-17
   - [A-RSI：零数据多模态递归自我改进的自适应任务刷新](../../updates/2026-10-31/#a-rsi) · 2026-10-31
3. **奖励与更新校准**：固定或仅看结果的奖励易放大捷径与后门，准则宜随策略演化；快模式纯自算奖励无法纠系统性错误，须外部锚定——单标签识别正确候选可重建全量真值奖励；可验证域中可靠验证常已存于权重、只是快模式访问不到，把深思算力下的自我验证编译进权重，零标签可反超真值监督。无验证器开放域中递归优化令评判共识自我强化、与人类偏好脱钩，跨模型一致不能充当锚定；融合异质信号前审计误差相关性，按作用粒度校正。锚定宜以程序验证为主并据此削减奖励模型、critic等学习型中间部件——部件越少偏差源越少，长程工具轨迹可直接按完成度评价。
   - [C2W：把深思验证编译进权重](../../updates/2026-12-31/#c2w) · 2026-12-31
   - [RL 后训练综述：从 RLHF 到 Kimi K3 的演进](../../updates/2026-12-28/#rl-rlhf-kimi-k3) · 2026-12-28
   - [SlopBench：递归修订暴露评判盲区](../../updates/2026-12-25/#slopbench) · 2026-12-25
   - [DTR：单标签识别而非监督](../../updates/2026-12-24/#dtr) · 2026-12-24
   - [Rubric-as-a-Variable：受控改写审计评判可靠性](../../updates/2026-12-15/#rubric-as-a-variable) · 2026-12-15
   - [RA-Eval：四重校准消解训练伪象](../../updates/2026-12-15/#ra-eval) · 2026-12-15
   - [Double Take：可验证感知与多轮GRPO](../../updates/2026-12-10/#double-take-grpo) · 2026-12-10
   - [按词元能力增益优化](../../updates/2026-12-08/#item-165) · 2026-12-08
   - [SeqSC：序列级分数中心化](../../updates/2026-12-05/#seqsc) · 2026-12-05
   - [CrossExam：状态读出修复视觉误判](../../updates/2026-12-05/#crossexam) · 2026-12-05
   - [MOPA：概率优势三信号融合](../../updates/2026-12-03/#mopa) · 2026-12-03
   - [Scrutinizing the Scrutinizer：奖励对齐诱发评判博弈](../../updates/2026-12-01/#scrutinizing-the-scrutinizer) · 2026-12-01
   - [良性强化学习放大潜伏后门](../../updates/2026-11-30/#item-37) · 2026-11-30
   - [STEP-GRM：监督生成式奖励评估过程](../../updates/2026-11-28/#step-grm) · 2026-11-28
   - [SRO：保真度诊断与投影解耦](../../updates/2026-11-24/#sro) · 2026-11-24
   - [自幻觉记忆：后训练固化错误事实](../../updates/2026-11-23/#item-49) · 2026-11-23
   - [RLCDR：校准式决策奖励](../../updates/2026-11-20/#rlcdr) · 2026-11-20
   - [盲点迁移：评判偏见类别泛化](../../updates/2026-11-20/#item-65) · 2026-11-20
   - [临床AI评估即干预](../../updates/2026-11-16/#item-18) · 2026-11-16
   - [EmoReward：情感视频生成的自进化奖励校准](../../updates/2026-11-06/#emoreward) · 2026-11-06
   - [RcRL：利用生成—验证鸿沟改进开放域强化学习](../../updates/2026-11-05/#rcrl) · 2026-11-05
   - [Self-Evolving Rubrics：自进化准则驱动强化学习](../../updates/2026-11-02/#self-evolving-rubrics) · 2026-11-02
   - [RACE：策略与评分准则的奖励自适应协同演化](../../updates/2026-10-30/#race) · 2026-10-30
4. **跨任务更新隔离**：多任务自迭代宜用适配器路由、并行学习器或稀疏坐标隔离更新；共享单一LoRA比全量微调更学不动也更易遗忘。无任务标签时，可按表示覆盖与残差编码收益在线发现专家边界。
   - [CoLES：LLM后训练持续学习评测套件](../../updates/2026-12-26/#coles-llm) · 2026-12-26
   - [SLED-LoRA：无元数据流式专家发现](../../updates/2026-12-09/#sled-lora) · 2026-12-09
   - [APT：冻结骨干的架构后训练](../../updates/2026-12-03/#apt) · 2026-12-03
   - [LiT：随机权重坐标训练](../../updates/2026-12-02/#lit) · 2026-12-02
   - [Crossfeed：零外部数据音频自进化](../../updates/2026-12-01/#crossfeed) · 2026-12-01
   - [CSPD：可组合软提示蒸馏](../../updates/2026-11-25/#cspd) · 2026-11-25
   - [DiVE：小模型多样性递归改进](../../updates/2026-11-24/#dive) · 2026-11-24
   - [奖励范围之外：多语言后训练中的能力漂移](../../updates/2026-11-14/#item-46) · 2026-11-14
   - [Recursa：递归自我改进的基础模型系统](../../updates/2026-11-06/#recursa) · 2026-11-06
   - [跨任务耦合驱动无监督 RLVR 策略坍缩](../../updates/2026-10-29/#rlvr) · 2026-10-29
   - [CaLLM：基于非参数适配器路由的持续适应](../../updates/2026-10-29/#callm) · 2026-10-29
5. **巩固与能力回放**：持续更新先区分表征平移、读出错配、塑性丧失与真实遗忘；遗忘取决于新任务梯度在旧敏感参数的集中度而非共享，可按近期梯度主导方向在线预测，以投影或回放保护旧能力；RL自改进平台期即遗忘速率追上习得速率，宜先蒸馏继承上代策略、再探索新解。
   - [ReAscent：蒸馏重启递归自我改进](../../updates/2026-12-30/#reascent) · 2026-12-30
   - [CoLES：LLM后训练持续学习评测套件](../../updates/2026-12-26/#coles-llm) · 2026-12-26
   - [DiGPro：主导方向梯度投影抗遗忘](../../updates/2026-12-25/#digpro) · 2026-12-25
   - [L-IPG：熵正交投影防跨任务坍缩](../../updates/2026-12-22/#l-ipg) · 2026-12-22
   - [Tangent Geometry：切线几何预判微调遗忘](../../updates/2026-12-19/#tangent-geometry) · 2026-12-19
   - [GSD：梯度技能方向防遗忘](../../updates/2026-12-17/#gsd) · 2026-12-17
   - [Coordinate Mortality：坐标级偏好漂移控制](../../updates/2026-12-17/#coordinate-mortality) · 2026-12-17
   - [TASR：任务感知自回放](../../updates/2026-12-15/#tasr) · 2026-12-15
   - [TopoLearner：拓扑引导持续学习](../../updates/2026-12-12/#topolearner) · 2026-12-12
   - [R³-LoRA：LoRA方向动态重配](../../updates/2026-12-12/#r-lora-lora) · 2026-12-12
   - [Erasure Index：以重学成本审计机器遗忘](../../updates/2026-12-11/#erasure-index) · 2026-12-11
   - [RGSP：原则保持式递归自博弈](../../updates/2026-12-10/#rgsp) · 2026-12-10
   - [TRSD：信赖域约束自蒸馏](../../updates/2026-12-09/#trsd) · 2026-12-09
   - [Recentering：推理时激活再中心化](../../updates/2026-12-09/#recentering) · 2026-12-09
   - [AscendLLM：经验驱动内核后训练](../../updates/2026-12-08/#ascendllm) · 2026-12-08
   - [GRC：残差闭包统一持续学习](../../updates/2026-12-05/#grc) · 2026-12-05
   - [RETENTION PROBE：后训练鲁棒性的几何选择性](../../updates/2026-12-01/#retention-probe) · 2026-12-01
   - [kunekune：曲率匹配保持塑性](../../updates/2026-12-01/#kunekune) · 2026-12-01
   - [CFA：无内容锚点抗遗忘](../../updates/2026-12-01/#cfa) · 2026-12-01
   - [ASFT：加权锚定递归自训练](../../updates/2026-12-01/#asft) · 2026-12-01
   - [Endogenous Forgetting：成功轨迹回放抑制遗忘](../../updates/2026-11-30/#endogenous-forgetting) · 2026-11-30
   - [双时间尺度遗忘：行为快抑制、表征慢漂移](../../updates/2026-11-28/#item-21) · 2026-11-28
   - [Shift Adapter：逐层恒定偏移适配](../../updates/2026-11-26/#shift-adapter) · 2026-11-26
   - [增益保留联合调参](../../updates/2026-11-26/#item-34) · 2026-11-26
   - [三接口持续学习诊断](../../updates/2026-11-25/#item-109) · 2026-11-25
   - [InstructReplay：自答回放保留通用能力](../../updates/2026-11-25/#instructreplay) · 2026-11-25
   - [CurvDelta：低曲率约束式学习遗忘](../../updates/2026-11-20/#curvdelta) · 2026-11-20
   - [Model Annealing：历史自我回顾巩固](../../updates/2026-11-16/#model-annealing) · 2026-11-16
   - [G-CAST：治理式持续自训练](../../updates/2026-11-16/#g-cast) · 2026-11-16
   - [RL训练：大模型能力漂移](../../updates/2026-11-15/#item-1) · 2026-11-15
   - [奖励范围之外：多语言后训练中的能力漂移](../../updates/2026-11-14/#item-46) · 2026-11-14
   - [FireGate：持续强化学习微调前的行为变化界定](../../updates/2026-11-12/#firegate) · 2026-11-12
   - [特征干扰视角下的 SFT 普遍能力退化理论与 AEGIS 损失](../../updates/2026-11-06/#sft-aegis) · 2026-11-06
   - [在策略蒸馏用于强化学习后能力巩固的泛化局限](../../updates/2026-11-06/#item-14) · 2026-11-06
   - [Google「睡眠框架」缓解大模型灾难性遗忘](../../updates/2026-10-31/#google) · 2026-10-31
   - [Google 为大模型引入「睡眠」机制，缓解灾难性遗忘](../../updates/2026-10-30/#google) · 2026-10-30
6. **合成数据与奖励锚定**：合成数据短期增益非新增信息；递归回用侵蚀稀有知识，根源在采样而非目标——教师承担可解析部分、样本只估残差可保尾部；为稳定而删梯度会静默吞掉稀有成功，宜以权重封顶代删。扩增与奖励须锚定真实分布稀有模式，表面唯一性、KL正则是假多样性。
   - [TAM：梯度封顶防长尾知识坍缩](../../updates/2026-12-30/#tam) · 2026-12-30
   - [残差验证器权重蒸馏：抑制自训练模型坍缩](../../updates/2026-12-22/#item-67) · 2026-12-22
   - [GroupOT：锚定人类参考的奖励重分配](../../updates/2026-12-22/#groupot) · 2026-12-22
   - [Filter, Learn, Anchor：锚定式验证转移扩增](../../updates/2026-12-19/#filter-learn-anchor) · 2026-12-19
   - [AWARE：递归学习隐式检查点集成](../../updates/2026-12-15/#aware) · 2026-12-15
   - [Sampler Drift：解耦采样漂移与学习误差](../../updates/2026-12-02/#sampler-drift) · 2026-12-02
   - [反向自训练：熵几何判定采样补偿](../../updates/2026-12-02/#item-49) · 2026-12-02
   - [单代校准预测稀有模式坍缩](../../updates/2026-11-25/#item-90) · 2026-11-25
   - [自消费训练：稀疏特征解释性退化](../../updates/2026-11-18/#item-59) · 2026-11-18
   - [自训练中的有序 Rényi 熵交叉：丰富度不等于均匀度](../../updates/2026-11-12/#r-nyi) · 2026-11-12
   - [谁为模型复制的知识买单？Rogers 悖论下的模型坍缩](../../updates/2026-11-05/#rogers) · 2026-11-05
   - [重新审视合成数据预预训练](../../updates/2026-10-30/#item-52) · 2026-10-30
7. **可审计选择性蒸馏**：蒸馏应按学生收益选轨迹与词元，保留教师策略多样性——KL更新提Pass@1压Pass@k；后续强化须锚定更新。在策略自蒸馏中看似有害的逐点KL裁剪被「修复」后反而更差，梯度实现细节比损失形式更定成败；超参宜留出集选、报告最终检查点，防训练后期退化被掩盖。奖励作弊时先外显可审计语言洞见，表征不兼容时在共享输出空间验收。
   - [在策略自蒸馏：KL逐点裁剪与训练后期漂移](../../updates/2026-12-30/#item-63) · 2026-12-30
   - [在策略蒸馏：泛化界与Pass@k权衡](../../updates/2026-12-26/#pass-k) · 2026-12-26
   - [SAFER：饱和感知监督分配](../../updates/2026-12-19/#safer) · 2026-12-19
   - [EvoDRL：稀疏反馈三阶段压缩](../../updates/2026-12-17/#evodrl) · 2026-12-17
   - [CORE Alignment：语言洞见可控蒸馏](../../updates/2026-12-16/#core-alignment) · 2026-12-16
   - [WaveRL：波形桥接式语音蒸馏](../../updates/2026-12-15/#waverl) · 2026-12-15
   - [Delay-Aware OPD：时延感知蒸馏调度](../../updates/2026-12-15/#delay-aware-opd) · 2026-12-15
   - [OPSD：自动化诱发思维坍缩](../../updates/2026-12-12/#opsd) · 2026-12-12
   - [Knack：异步教师在线蒸馏](../../updates/2026-12-10/#knack) · 2026-12-10
   - [ECOS：探索校准式在策略自蒸馏](../../updates/2026-12-09/#ecos) · 2026-12-09
   - [按词元能力增益优化](../../updates/2026-12-08/#item-165) · 2026-12-08
   - [Echo Distillation：重复提示自蒸馏](../../updates/2026-12-08/#echo-distillation) · 2026-12-08
   - [SSA：选择性自锚定蒸馏](../../updates/2026-12-03/#ssa) · 2026-12-03
   - [RECAST：分块信用驱动递归自改进](../../updates/2026-12-01/#recast) · 2026-12-01
   - [τ-OPSD：行为特质特权蒸馏](../../updates/2026-12-01/#opsd-2) · 2026-12-01
   - [OPSD：错误轨迹也能自蒸馏](../../updates/2026-12-01/#opsd) · 2026-12-01
   - [IT-RFT：推理时弱到强蒸馏](../../updates/2026-11-30/#it-rft) · 2026-11-30
   - [AutoMaster：技能引导式自主后训练](../../updates/2026-11-20/#automaster) · 2026-11-20
   - [RSI-Prime：决策级损失掩码训练](../../updates/2026-11-19/#rsi-prime) · 2026-11-19
   - [B-OPSD：自生成简报蒸馏](../../updates/2026-11-17/#b-opsd) · 2026-11-17
   - [P²-MOPD：参数先验加速多教师在策略蒸馏](../../updates/2026-11-12/#p-mopd) · 2026-11-12
   - [推测式自蒸馏实现高效知识内化](../../updates/2026-11-12/#item-114) · 2026-11-12
   - [BOPD：自举式在策略蒸馏](../../updates/2026-11-12/#bopd) · 2026-11-12
   - [TOPSD：从可教前缀进行多语言推理蒸馏](../../updates/2026-11-08/#topsd) · 2026-11-08
   - [Shuffled OPSD：语义一致性何时损害在策略自蒸馏](../../updates/2026-11-06/#shuffled-opsd) · 2026-11-06
   - [在策略蒸馏用于强化学习后能力巩固的泛化局限](../../updates/2026-11-06/#item-14) · 2026-11-06
   - [O³PD：仅基于排序的在策略蒸馏](../../updates/2026-11-04/#o-pd) · 2026-11-04
   - [Youtu-Parsing-Omni：统一编码器与模式的全模态解析器](../../updates/2026-10-31/#youtu-parsing-omni) · 2026-10-31
   - [RISE：交错 RLVR 与在策略蒸馏实现递归自我改进](../../updates/2026-10-31/#rise-rlvr) · 2026-10-31
8. **选择性持续更新**：持续适应应先按领域接入与时间漂移判断知识是否必须写入权重；外部支架足够时冻结主干，仅将查询相关更新写入有界适配器并验收版本。
   - [When Does Continual Learning Require Learning：双轴持续学习评测](../../updates/2026-12-17/#when-does-continual-learning-require-lea) · 2026-12-17
   - [Online Learning for LLMs：激活保留免重放训练](../../updates/2026-12-01/#online-learning-for-llms) · 2026-12-01
   - [CLAM：单次前向权重记忆固化](../../updates/2026-11-17/#clam) · 2026-11-17
   - [Recursive SALM：基于持久潜在状态的预训练语言模型适配](../../updates/2026-11-14/#recursive-salm) · 2026-11-14
   - [NCP：验证器引导的权重空间控制策略优化](../../updates/2026-11-12/#ncp) · 2026-11-12
   - [LatentWeave：面向多模态推理的测试时潜变量优化](../../updates/2026-10-30/#latentweave) · 2026-10-30
   - [Select-TTT：查询条件化的选择性快速权重更新](../../updates/2026-10-29/#select-ttt) · 2026-10-29
9. **验证驱动测试扩展**：长上下文先局部草拟再整体重写；单题适应用失败反馈重塑解码。验证可靠时显式裁决、边际与一致性可减少误接受；显式推理令对错答案同更自信，自我评估宜用隐式循环计算。
   - [Looped LLM：循环深度改善自我评估](../../updates/2026-12-24/#looped-llm) · 2026-12-24
   - [MBCC：答案竞争式内部纠偏](../../updates/2026-12-17/#mbcc) · 2026-12-17
   - [显式裁决驱动自纠错](../../updates/2026-12-15/#item-129) · 2026-12-15
   - [CoRed：失败驱动的分布重塑](../../updates/2026-12-11/#cored) · 2026-12-11
   - [文档级翻译：草稿重写缓解上下文退化](../../updates/2026-12-09/#item-71) · 2026-12-09
   - [QC：段落质检与无快照回退](../../updates/2026-12-03/#item-69) · 2026-12-03
   - [CogArch：候选答案选择式自我改进](../../updates/2026-12-03/#cogarch) · 2026-12-03
   - [多立场递归反思](../../updates/2026-12-02/#item-45) · 2026-12-02
   - [Bregman Tilting：散度几何引导解码](../../updates/2026-11-30/#bregman-tilting) · 2026-11-30
   - [置信度注入揭示自监控失效](../../updates/2026-11-28/#item-28) · 2026-11-28
   - [TT-RSI：测试时递归自我改进](../../updates/2026-11-25/#tt-rsi) · 2026-11-25
   - [STONE：踏脚石式无标签自蒸馏](../../updates/2026-11-17/#stone) · 2026-11-17
   - [TRUER：面向测试时强化学习的错误感知奖励校正](../../updates/2026-11-12/#truer) · 2026-11-12
   - [实时捕获并纠正 LLM 推理错误](../../updates/2026-11-12/#llm-2) · 2026-11-12
   - [多数投票伪标签在测试时强化学习中的可靠性](../../updates/2026-11-12/#item-176) · 2026-11-12
   - [核定律预测多数投票测试时强化学习的答案锁定](../../updates/2026-11-12/#item-143) · 2026-11-12
   - [Test-Time Self-Play：无需验证器的测试时扩展](../../updates/2026-11-06/#test-time-self-play) · 2026-11-06
   - [验证器引导的自一致性：不完美生成器与验证器下的测试时推理](../../updates/2026-11-06/#item-32) · 2026-11-06
10. **外部语料自主学习**：面对长篇外部语料，仅扩大上下文不足以形成能力；用导航检索配合细粒度过程奖励，才能训练知识定位、吸收与迁移。
    - [强化学习激励大语言模型从长篇教材中自我学习](../../updates/2026-11-13/#item-7) · 2026-11-13
    - [强化学习激励大语言模型自主学习长篇教材](../../updates/2026-10-30/#item-61) · 2026-10-30
11. **生产失败反馈闭环**：真实交互反馈应先判别任务是否真正成功，再做故障归因；每次在策略更新须受累积能力契约和分阶段验证约束，避免噪声与新需求破坏旧行为。
    - [VFR：验证式失败驱动修复](../../updates/2026-11-26/#vfr) · 2026-11-26
    - [FinEvo：同模自博弈递归改进](../../updates/2026-11-24/#finevo) · 2026-11-24
    - [Learning through Discernment：辨别式反馈学习](../../updates/2026-11-19/#learning-through-discernment) · 2026-11-19
    - [G-CAST：治理式持续自训练](../../updates/2026-11-16/#g-cast) · 2026-11-16
    - [DriveFoundry：数据与模型协同演化的自动驾驶闭环框架](../../updates/2026-11-12/#drivefoundry) · 2026-11-12
    - [CARE：面向生产客服智能体的证据驱动递归自我改进](../../updates/2026-11-06/#care) · 2026-11-06
    - [百度搜索通过在线反馈闭环实现递归自我进化](../../updates/2026-11-01/#item-1) · 2026-11-01
12. **多模态可靠自教学**：无标签多模态自教学应优先用可执行规则生成可验证任务，或估计生成链可靠性并采用扰动—验证—修复闭环；样本价值须外部验证背书而非自评判，避免伪轨迹与视觉捷径。
    - [EVERA：可验证经验驱动的免数据自进化](../../updates/2026-12-22/#evera) · 2026-12-22
    - [RuleZero：规则优先视觉自博弈](../../updates/2026-12-17/#rulezero) · 2026-12-17
    - [PROVE：自博弈视觉-语言验证器的组合理解训练](../../updates/2026-11-06/#prove) · 2026-11-06
    - [Prism：统一多模态模型的双向自教学](../../updates/2026-11-06/#prism) · 2026-11-06
    - [Timbre：面向无标签多模态测试时强化学习的可靠性感知调和共识](../../updates/2026-10-30/#timbre) · 2026-10-30
13. **权重编辑需可回滚**：稀疏权重编辑多在重分配已有读出，公平重测后多数增益消失；受表征覆盖所限难创造新推理能力，上限随编辑者能力而升；准确率增益须先排除格式与截断修复，编辑前先以真实前向试跑验证候选，提交后审计迁移、保留回滚版本。
    - [When Agents Can Rewrite Model Weights：权重编辑能控行为、不能增能力](../../updates/2026-12-30/#when-agents-can-rewrite-model-weights) · 2026-12-30
    - [ForesightEdit：前向试跑式权重自编辑](../../updates/2026-12-30/#foresightedit) · 2026-12-30
    - [权重空间编程：大模型直接读写神经网络权重](../../updates/2026-12-21/#item-3) · 2026-12-21
    - [WSP：终止与格式修复](../../updates/2026-12-17/#wsp) · 2026-12-17
    - [AstraForge：行为引导式权重修复](../../updates/2026-12-15/#astraforge) · 2026-12-15
    - [WSP：无梯度权重编辑](../../updates/2026-12-01/#wsp) · 2026-12-01
    - [权重修复：同坐标植入触发行为](../../updates/2026-12-01/#item-138) · 2026-12-01
    - [Altum：权重重写扩展循环深度](../../updates/2026-12-01/#altum) · 2026-12-01
    - [Scalpel and Brush：智能体稀疏权重编辑](../../updates/2026-11-26/#scalpel-and-brush) · 2026-11-26
    - [FWSP：确定性前向权重编辑](../../updates/2026-11-26/#fwsp) · 2026-11-26
    - [Weight Coding：智能体直接编辑模型权重](../../updates/2026-11-25/#weight-coding) · 2026-11-25
    - [SELFWRITE：无梯度自写权重编辑](../../updates/2026-11-25/#selfwrite) · 2026-11-25
    - [Self-WSP：权重空间自我编程](../../updates/2026-11-24/#self-wsp) · 2026-11-24
    - [Weight-Space Programming：无梯度写入ICL](../../updates/2026-11-23/#weight-space-programming-icl) · 2026-11-23
    - [Keel：智能体改权消除视觉循环](../../updates/2026-11-20/#keel) · 2026-11-20
    - [BaseRSI：免训练脚手架内化](../../updates/2026-11-20/#basersi) · 2026-11-20
    - [Weight Space Programming：低位痕迹引导权重修复](../../updates/2026-11-19/#weight-space-programming) · 2026-11-19
    - [Self-Rewriting：无梯度自改权重](../../updates/2026-11-18/#self-rewriting) · 2026-11-18
    - [Tree-Ising：基于位级 Ising 编辑的语言模型修复](../../updates/2026-11-12/#tree-ising-ising) · 2026-11-12
    - [权重空间编程的能力、泛化与局限](../../updates/2026-11-12/#item-192) · 2026-11-12
    - [机制干预：AI动态改写Transformer架构实现自我改进](../../updates/2026-11-12/#ai-transformer) · 2026-11-12
14. **生命周期可监控性**：能力提升、架构变更和自生成数据蒸馏会改变思维链与特征的可观测性；不能沿用旧监控器，须跨版本重测规避与解释失效。
    - [自消费训练：稀疏特征解释性退化](../../updates/2026-11-18/#item-59) · 2026-11-18
    - [OpenAI：模型生命周期因素如何影响 CoT 可监控性](../../updates/2026-11-12/#openai-cot) · 2026-11-12
15. **模型脚手架共演化**：模型与脚手架应联合迭代，让环境侧持续暴露模型未解决的漂移难题、从延迟稀疏反馈中提取可靠信号；按更新效应与历史干预动态归因经验、避免噪声错配；轨迹式改进是一次性消费，宜把成功经验抽象为可复用技能协同演化，稳定增益经升级后系统验收再内化。
    - [CoEMA：技能环境双向共进化](../../updates/2026-12-30/#coema) · 2026-12-30
    - [Experience-Guided Behavior Adaptation：不确定性感知经验复用](../../updates/2026-12-24/#experience-guided-behavior-adaptation) · 2026-12-24
    - [Skill-π：技能-策略协同演化](../../updates/2026-12-22/#skill) · 2026-12-22
    - [Zevo：反馈驱动的自主模型演化](../../updates/2026-12-16/#zevo) · 2026-12-16
    - [CoEvo-RSI：干预归因式模型脚手架共演化](../../updates/2026-12-08/#coevo-rsi) · 2026-12-08
    - [ReMVP：轨迹反馈递归技能生成](../../updates/2026-12-02/#remvp) · 2026-12-02
    - [MLLM-as-an-Annotator：在线闭环视频标注](../../updates/2026-12-01/#mllm-as-an-annotator) · 2026-12-01
    - [CoEvoBench：模型与脚手架协同演化](../../updates/2026-11-23/#coevobench) · 2026-11-23
    - [Piccolo：模型数据协同自进化](../../updates/2026-11-20/#piccolo) · 2026-11-20
    - [Evo²：权重与Harness协同进化](../../updates/2026-11-20/#evo-harness) · 2026-11-20
<!-- experience-seen: 2026-12-24/dtr 2026-12-24/experience-guided-behavior-adaptation 2026-12-24/looped-llm 2026-12-25/digpro 2026-12-25/slopbench 2026-12-26/coles-llm 2026-12-26/pass-k 2026-12-28/rl-rlhf-kimi-k3 2026-12-29/do-better-answers-make-better-learners 2026-12-30/coema 2026-12-30/foresightedit 2026-12-30/item-63 2026-12-30/reascent 2026-12-30/tam 2026-12-30/when-agents-can-rewrite-model-weights 2026-12-31/c2w 2026-12-31/crest -->
<!-- research-experience:end -->

## 相关工作

**代码 / 框架 / 资源仓库**

- [Awesome-Self-Improving-Agents](https://github.com/selfimproving-agent/Awesome-Self-Improving-Agents) — 基础模型智能体自我改进的精选清单（★347）
- [Awesome-LLM-Self-Improvement](https://github.com/dongxiangjue/Awesome-LLM-Self-Improvement) — LLM 推理时自我改进（ITSI）论文与资源整理（★110）
- [awesome-agent-evolution](https://github.com/Shiyao-Huang/awesome-agent-evolution) — 智能体进化 / 自进化 / 记忆系统的开放综述与证据图谱（★174）
- [self-improvement-llm](https://github.com/Zesearch/self-improvement-llm) — 系统级自我改进语言模型技术整理

**论文（经典与方法）**

- [A Survey on Self-Evolution of Large Language Models](https://arxiv.org/abs/2404.14387) — LLM 自我进化方法综述（被引 996+）
- [Self-Rewarding Language Models](https://arxiv.org/abs/2401.10020) — LLM 作为自身裁判生成偏好数据自我改进（ICML 2024）
- [Self-Play Fine-Tuning (SPIN)](https://arxiv.org/abs/2401.01335) — 自我博弈微调，弱模型变强模型，无需额外人类标注（ICML 2024）
- [Self-Refine: Iterative Refinement with Self-Feedback](https://arxiv.org/abs/2303.17651) — 单模型自我反馈迭代精炼（NeurIPS 2023）
- [Large Language Models Can Self-Improve](https://arxiv.org/abs/2210.11610) — 仅用自身生成的推理作为训练信号实现自我改进（EMNLP 2023）
- [CRITIC: Self-Correction with Tool-Interactive Critiquing](https://arxiv.org/abs/2305.11738) — 与外部工具交互的自我批评与纠正（ICLR 2024）
- [Self-Instruct: Aligning LMs with Self-Generated Instructions](https://arxiv.org/abs/2212.10560) — 用模型自身生成的指令对齐语言模型（ACL 2023）
- [Constitutional AI: Harmlessness from AI Feedback](https://arxiv.org/abs/2212.08073) — 用 AI 反馈（RLAIF）实现无害化对齐

**论文（前沿与边界）**

- [On the Limits of Self-Improving in Large Language Models](https://arxiv.org/abs/2601.05280) — 自我改进的理论极限分析
