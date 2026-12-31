+++
title = 'AgentTrainEvolve'
proposer = '杜晋华'
since = '2026-10-18'
date = 2026-10-18T00:00:00+08:00
draft = false
toc = true
+++

# AgentTrainEvolve

> 研究方向：**Agent 训练侧自进化**——通过多轮 Agentic RL、自博弈与自生成课程，让 Agent 的参数在与环境交互中持续进化。

## 研究范畴

Agent 训练侧自进化（training-time agent self-evolution）关注如何把 Agent 在环境中的交互经验稳定地转化为参数更新：从早期的轨迹蒸馏 / 指令微调（AgentTuning），走向多轮、长程、带工具调用的 Agentic 强化学习，再到由 Agent 自己提出任务、构造课程、合成经验并自我博弈的零数据训练范式（Absolute Zero、SPIRAL、WebRL 的自进化在线课程）。本方向涵盖：面向 Agent 的 RL 训练框架与基础设施（verl、SkyRL、rLLM、Agent Lightning）、多轮交互下的信用分配与回合级奖励、自博弈与对抗式课程生成、经验合成与模拟环境放大（DreamGym 类）、训练-评测环境生态（AgentGym），以及 Agent RL 中的自进化动力学诊断（RAGEN 揭示的"回声陷阱"等失败模式）。社区关注的核心问题包括：长程稀疏奖励下训练是否稳定、自生成任务的难度与多样性如何自适应、训练出的能力能否跨环境迁移、以及 Agent RL 的算力与环境吞吐瓶颈如何突破。

## 研究挑战

- 多轮长程交互的信用分配与稀疏 / 延迟奖励。
- 自博弈与自生成课程的难度失控、多样性坍缩与"回声陷阱"。
- 环境吞吐与 rollout 成本成为训练瓶颈，异步与解耦训练框架仍在演进。
- 训练环境过拟合：在训练环境上提升但跨环境泛化差。
- 奖励作弊与评估器被攻陷（尤其在使用 LLM 作为奖励时）。

## 自研项目

- [EvolveLLM](https://github.com/dujh22/EvolveLLM) — 博士课题《Toward True ASI》承载仓库，训练侧自进化是《大语言模型复杂推理的自我进化机制》综述的核心路线之一。
- [CLUB-benchmark (LogicEvolve)](https://github.com/dujh22/CLUB-benchmark) — 复杂逻辑推理智能体评测与自进化平台，提供可程序化验证的任务族，可作为 Agent RL 训练环境。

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
1. **可验证环境闭环**：扩展任务前先保证环境、权限与版本可追溯重建；判分应依赖执行证据、提交后状态与独立行为约束，而非测试数量或多数投票；无参考解时先自定改进度量、以击败自设基线判分。修复奖励捷径，安全控制置于智能体权限外，并用未见攻击验收。
   - [CREST：无参考解的自进化优化环境](../../updates/2026-12-31/#crest) · 2026-12-31
   - [SUPACODER：执行反馈强化学习生成 GPU 内核](../../updates/2026-12-29/#supacoder-gpu) · 2026-12-29
   - [RL 后训练综述：从 RLHF 到 Kimi K3 的演进](../../updates/2026-12-28/#rl-rlhf-kimi-k3) · 2026-12-28
   - [TraceCraft：可执行环境轨迹合成与验证](../../updates/2026-12-25/#tracecraft) · 2026-12-25
   - [S1bylSense：S1 作为计算投资者改进验证器](../../updates/2026-12-25/#s1bylsense-s1) · 2026-12-25
   - [ACE：以代码执行锚定自进化](../../updates/2026-12-25/#ace) · 2026-12-25
   - [约束计数：多样验证器提升RLVR](../../updates/2026-12-19/#rlvr) · 2026-12-19
   - [Apriel Agent：可验证任务驱动后训练](../../updates/2026-12-18/#apriel-agent) · 2026-12-18
   - [PhysAgentGym：物理定律自动验真](../../updates/2026-12-17/#physagentgym) · 2026-12-17
   - [DualContract-Bench：双契约安全审计](../../updates/2026-12-15/#dualcontract-bench) · 2026-12-15
   - [OfficeRL：可验证任务合成训练](../../updates/2026-12-09/#officerl) · 2026-12-09
   - [数字孪生验证驱动自进化](../../updates/2026-12-09/#item-108) · 2026-12-09
   - [Nacra：确定性智能体评测控制面](../../updates/2026-12-08/#nacra) · 2026-12-08
   - [TMin：自适应任务池高效后训练](../../updates/2026-12-05/#tmin) · 2026-12-05
   - [Harbor：门禁探针式环境合成](../../updates/2026-12-05/#harbor) · 2026-12-05
   - [GPL：反事实屏幕状态策略学习](../../updates/2026-12-05/#gpl) · 2026-12-05
   - [EviPilot：证据支撑式具身后训练](../../updates/2026-12-05/#evipilot) · 2026-12-05
   - [EnterpriseSim：并发事务可靠性评测](../../updates/2026-12-05/#enterprisesim) · 2026-12-05
   - [ProgramGen：双向编程环境构造](../../updates/2026-12-04/#programgen) · 2026-12-04
   - [WebRelay：先规划后措辞的可验证任务合成](../../updates/2026-12-03/#webrelay) · 2026-12-03
   - [VideoRSI：程序级四维验证自改进](../../updates/2026-12-03/#videorsi) · 2026-12-03
   - [DR Tulu 2：任务环境协同合成](../../updates/2026-12-03/#dr-tulu-2) · 2026-12-03
   - [SLAI T-Rex-V2：求解器闭环式运筹后训练](../../updates/2026-12-02/#slai-t-rex-v2) · 2026-12-02
   - [StateForge：状态变化监督合成长程数据](../../updates/2026-12-01/#stateforge) · 2026-12-01
   - [Signed RL Environments：签名轨迹保障奖励完整性](../../updates/2026-12-01/#signed-rl-environments) · 2026-12-01
   - [EnvOpt：闭环环境优化](../../updates/2026-12-01/#envopt) · 2026-12-01
   - [CF Reward：反事实执行防奖励作弊](../../updates/2026-11-26/#cf-reward) · 2026-11-26
   - [VADE：专业源可验证任务合成](../../updates/2026-11-25/#vade) · 2026-11-25
   - [SWE-Gym-Verified：执行证据式数据审计](../../updates/2026-11-25/#swe-gym-verified) · 2026-11-25
   - [Online Environment Repair：在线修复验证环境](../../updates/2026-11-25/#online-environment-repair) · 2026-11-25
   - [Search-RSI：能力前沿驱动搜索扩展](../../updates/2026-11-23/#search-rsi) · 2026-11-23
   - [Game2Player：环境玩家协同演化](../../updates/2026-11-20/#game2player) · 2026-11-20
   - [Let Execution Do the Teaching：执行反馈驱动代码训练](../../updates/2026-11-17/#let-execution-do-the-teaching) · 2026-11-17
   - [奖励驱动的对撞机物理挑战：强化学习推动科研智能体自我改进](../../updates/2026-11-14/#item-42) · 2026-11-14
   - [SLIC：强化微调小语言模型实现多轮模拟电路优化](../../updates/2026-11-12/#slic) · 2026-11-12
   - [WildAWM：用合成“个人电脑”训练计算机使用智能体](../../updates/2026-11-08/#wildawm) · 2026-11-08
   - [Firefly：先探索后出题的可验证工具调用数据合成](../../updates/2026-11-08/#firefly) · 2026-11-08
   - [WebHarbor：面向 GUI 智能体的真实网站环境套件](../../updates/2026-11-06/#webharbor-gui) · 2026-11-06
   - [ToolSpace：面向长程智能体的工具中心环境合成](../../updates/2026-11-05/#toolspace) · 2026-11-05
   - [CUA-Master：开放世界双循环递归改进计算机使用智能体](../../updates/2026-11-04/#cua-master) · 2026-11-04
   - [LegoEnv：通过模块化重组实现智能体环境自演化](../../updates/2026-11-03/#legoenv) · 2026-11-03
   - [WorkRover：递归环境演化扩展长程协同智能体训练](../../updates/2026-10-30/#workrover) · 2026-10-30
   - [VeriCUA：以智能体探索验证计算机操作智能体](../../updates/2026-10-30/#vericua) · 2026-10-30
   - [WorkFactory：将职业意图转化为可执行任务以规模化训练智能体](../../updates/2026-10-29/#workfactory) · 2026-10-29
   - [The Trinity：能力驱动的多模态智能体递归自我改进](../../updates/2026-10-29/#the-trinity) · 2026-10-29
2. **环境结构扩展**：数据扩展优先增加可测量行为、工具、任务与环境覆盖，保持真实状态依赖；难样本须在生成阶段保住，轨迹先行、精炼代过滤；小模型宜结构化工具封装，避免自由编程取证不稳。
   - [SWE-Flip：补丁测试角色互换派生测试任务](../../updates/2026-12-30/#swe-flip) · 2026-12-30
   - [PostTrainBench-Pro：受控算力下的智能体后训练评测](../../updates/2026-12-26/#posttrainbench-pro) · 2026-12-26
   - [BRIT：轨迹先行、精炼代替过滤](../../updates/2026-12-26/#brit) · 2026-12-26
   - [PRIME：可编程物理世界多轮强化学习](../../updates/2026-12-22/#prime) · 2026-12-22
   - [Phycoder：代码化物理世界推演](../../updates/2026-12-11/#phycoder) · 2026-12-11
   - [OfficeRL：可验证任务合成训练](../../updates/2026-12-09/#officerl) · 2026-12-09
   - [VideoPkg：代码即行动视频工具包](../../updates/2026-12-08/#videopkg) · 2026-12-08
   - [ProgramGen：双向编程环境构造](../../updates/2026-12-04/#programgen) · 2026-12-04
   - [WebRelay：先规划后措辞的可验证任务合成](../../updates/2026-12-03/#webrelay) · 2026-12-03
   - [ReleaseSynth：版本演化任务合成](../../updates/2026-12-03/#releasesynth) · 2026-12-03
   - [DR Tulu 2：任务环境协同合成](../../updates/2026-12-03/#dr-tulu-2) · 2026-12-03
   - [TensorOrbit：十秒生成具身训练场](../../updates/2026-12-01/#tensororbit) · 2026-12-01
   - [Seed-Evolve-X：多策略演化任务合成](../../updates/2026-12-01/#seed-evolve-x) · 2026-12-01
   - [OriGent：可执行硬件环境合成](../../updates/2026-12-01/#origent) · 2026-12-01
   - [BehaviorPilot：行为引导式工具数据合成](../../updates/2026-12-01/#behaviorpilot) · 2026-12-01
   - [智能体强化学习：三轴数据缩放定律](../../updates/2026-11-25/#item-20) · 2026-11-25
   - [SiliconGym：跨工具链EDA强化学习环境](../../updates/2026-11-21/#silicongym-eda) · 2026-11-21
   - [CrossEnv：跨环境可验证任务合成](../../updates/2026-11-19/#crossenv) · 2026-11-19
   - [RepoFactory：代码训练环境演化](../../updates/2026-11-18/#repofactory) · 2026-11-18
   - [RISE：全图交互环境扩展](../../updates/2026-11-17/#rise) · 2026-11-17
   - [WildAWM：用合成“个人电脑”训练计算机使用智能体](../../updates/2026-11-08/#wildawm) · 2026-11-08
   - [Firefly：先探索后出题的可验证工具调用数据合成](../../updates/2026-11-08/#firefly) · 2026-11-08
   - [Agent-R²：基于真实来源数据合成扩展生产力智能体](../../updates/2026-11-08/#agent-r) · 2026-11-08
   - [ToolSpace：面向长程智能体的工具中心环境合成](../../updates/2026-11-05/#toolspace) · 2026-11-05
   - [终端长程任务的真实深度测量与合成](../../updates/2026-11-03/#item-30) · 2026-11-03
   - [Trajectory2Gym：面向工具使用智能体的决策驱动交互合成](../../updates/2026-10-29/#trajectory2gym) · 2026-10-29
   - [可控环境合成揭示工具使用智能体缩放定律](../../updates/2026-10-29/#item-58) · 2026-10-29
3. **信息增益课程**：优先采样能力边界、低覆盖或仍可能改变结果的任务，并为弱能力保留机会配额；从关键状态分支，用中间进度定位瓶颈，监测价值排序与表征多样性退化；无验证器时按进度排序自造奖励。
   - [A⁴：按步方差分解自适应分配采样预算](../../updates/2026-12-26/#item-23) · 2026-12-26
   - [CDUP：无环境轨迹学习的瓶颈上采样](../../updates/2026-12-25/#cdup) · 2026-12-25
   - [RTE：按模型弱点递归构建任务](../../updates/2026-12-22/#rte) · 2026-12-22
   - [RIPPLE：无监督三角色递归自改进](../../updates/2026-12-22/#ripple) · 2026-12-22
   - [EvoSynth：能力诊断式数据自演化](../../updates/2026-12-19/#evosynth) · 2026-12-19
   - [Cirrus-Search：策略引导任务合成](../../updates/2026-12-18/#cirrus-search) · 2026-12-18
   - [Apriel Agent：可验证任务驱动后训练](../../updates/2026-12-18/#apriel-agent) · 2026-12-18
   - [OpenFrogNano：循环强化学习训练编码智能体](../../updates/2026-12-11/#openfrognano) · 2026-12-11
   - [C-Vis：自主课程定向自进化](../../updates/2026-12-11/#c-vis) · 2026-12-11
   - [RTE：学习者引导的递归任务构造](../../updates/2026-12-08/#rte) · 2026-12-08
   - [PaRe：能力边界快照重采样](../../updates/2026-12-08/#pare) · 2026-12-08
   - [CASE：能力边界靶向课程生成](../../updates/2026-12-08/#case) · 2026-12-08
   - [Neso：课程强化学习解锁机器人操控](../../updates/2026-12-04/#neso) · 2026-12-04
   - [FrontierSD：前沿对齐式自蒸馏](../../updates/2026-12-01/#frontiersd) · 2026-12-01
   - [FEAST：公平高效自适应采样](../../updates/2026-11-26/#feast) · 2026-11-26
   - [ReFocus：进度引导式瓶颈加练](../../updates/2026-11-25/#refocus) · 2026-11-25
   - [WEIR：分水岭探索与前缀收缩](../../updates/2026-11-23/#weir) · 2026-11-23
   - [Depth Before Breadth：反向课程与优势分解](../../updates/2026-11-20/#depth-before-breadth) · 2026-11-20
   - [SPG-Select：潜在画像引导任务选择](../../updates/2026-11-17/#spg-select) · 2026-11-17
   - [自适应课程下的强化学习训练稳定性](../../updates/2026-11-12/#item-209) · 2026-11-12
   - [ICRPM以前瞻风险预测优化Rollout任务采样](../../updates/2026-11-08/#icrpm-rollout) · 2026-11-08
   - [FADE：面向在线 RLVR 的能力—难度分解调度](../../updates/2026-11-06/#fade-rlvr) · 2026-11-06
   - [SWE-Trail：历史引导的编码智能体轨迹收集](../../updates/2026-11-04/#swe-trail) · 2026-11-04
   - [R²Orch：通过技能内化与自博弈实现智能体编排的递归自我改进](../../updates/2026-11-03/#r-orch) · 2026-11-03
   - [GUI 智能体的高效自适应训练：学习位置与 rollout 范围联合优化](../../updates/2026-10-30/#gui-rollout) · 2026-10-30
   - [EnvSched：面向高效 Rollout 的环境感知智能体强化学习调度](../../updates/2026-10-29/#envsched-rollout) · 2026-10-29
4. **状态复用与版本隔离**：采样与训练皆可复用KV：采样另复用检查点、续程，或弱模型提议、目标策略采纳；训练在稀疏监督下共享KV读取、只更新监督位。跨历史须验状态等价，跨引擎以数值契约定语义，异步单轨迹保策略一致。
   - [LossSlice：解耦上下文访问与词元更新](../../updates/2026-12-31/#lossslice) · 2026-12-31
   - [EGAS：经验池引导动作选择](../../updates/2026-12-24/#egas) · 2026-12-24
   - [IsoExec：契约式确定性执行](../../updates/2026-12-19/#isoexec) · 2026-12-19
   - [SAKI-RL：提议验证解耦采样](../../updates/2026-12-18/#saki-rl) · 2026-12-18
   - [QwenKeep：两阶段工作集调度](../../updates/2026-12-16/#qwenkeep) · 2026-12-16
   - [ST-DAG：验证状态转移缓存](../../updates/2026-12-15/#st-dag) · 2026-12-15
   - [CoRoll：混合版本轨迹批处理](../../updates/2026-12-13/#coroll) · 2026-12-13
   - [Tree-MSA：树式前缀共享训练](../../updates/2026-12-12/#tree-msa) · 2026-12-12
   - [G-RFT：跨轨迹图引导续采样](../../updates/2026-12-10/#g-rft) · 2026-12-10
   - [PaRe：能力边界快照重采样](../../updates/2026-12-08/#pare) · 2026-12-08
   - [WEIR：分水岭探索与前缀收缩](../../updates/2026-11-23/#weir) · 2026-11-23
   - [BunshinRL：面向智能体强化学习的低内存工作空间分叉系统](../../updates/2026-11-12/#bunshinrl) · 2026-11-12
   - [TriGRPO：面向智能体强化学习的树上后见信用分配](../../updates/2026-11-06/#trigrpo) · 2026-11-06
   - [Octopus：基于潜在 KV 分支的单模型多智能体强化学习框架](../../updates/2026-11-06/#octopus-kv) · 2026-11-06
   - [SWE-Trail：历史引导的编码智能体轨迹收集](../../updates/2026-11-04/#swe-trail) · 2026-11-04
   - [GUI 智能体的高效自适应训练：学习位置与 rollout 范围联合优化](../../updates/2026-10-30/#gui-rollout) · 2026-10-30
   - [ConCal：通过续程共享校准长程智能体动作价值](../../updates/2026-10-29/#concal) · 2026-10-29
5. **长程信用细化**：先用奖励跃迁阶刻画依赖拓扑；信用粒度须匹配估值保真度，估值不准时以环境评价准则作特权信息只喂批评家。步骤奖励看完整后续因果，借里程碑或同状态比较下沉，局部惩罚由失败门控；无过程奖励时，回合结果经动作词元加权即可自学。
   - [Privileged PPO：评价准则注入价值网络](../../updates/2026-12-31/#privileged-ppo) · 2026-12-31
   - [Multi-Turn FlowBalance：回合级结果自改进](../../updates/2026-12-31/#multi-turn-flowbalance) · 2026-12-31
   - [Chronicle：双脑语音智能体训练评测一体化](../../updates/2026-12-30/#chronicle) · 2026-12-30
   - [RICA：回顾式多粒度信用归因](../../updates/2026-12-29/#rica) · 2026-12-29
   - [VIVID：细粒度轨迹记忆自蒸馏](../../updates/2026-12-24/#vivid) · 2026-12-24
   - [FocalRL：局部修复式长程信用分配](../../updates/2026-12-24/#focalrl) · 2026-12-24
   - [ReelBranch：缓存续轨局部信用分配](../../updates/2026-12-19/#reelbranch) · 2026-12-19
   - [Lyncia-o1：交互强化学习咨询](../../updates/2026-12-19/#lyncia-o1) · 2026-12-19
   - [GSVPO：跨轨迹自验证定位](../../updates/2026-12-19/#gsvpo) · 2026-12-19
   - [FOLIA：免额外展开的信用重归因](../../updates/2026-12-19/#folia) · 2026-12-19
   - [CodeVerifier：生成式代码状态验证](../../updates/2026-12-19/#codeverifier) · 2026-12-19
   - [Matched-Outcome Paradox：奖励跃迁刻画信用分配](../../updates/2026-12-18/#matched-outcome-paradox) · 2026-12-18
   - [HPRM：全轨迹后见过程奖励](../../updates/2026-12-17/#hprm) · 2026-12-17
   - [Hinge：压缩边界信用分配](../../updates/2026-12-17/#hinge) · 2026-12-17
   - [GEMTA：推理几何信用分配](../../updates/2026-12-17/#gemta) · 2026-12-17
   - [Fidelity-Resolution Principle：信用粒度匹配估值保真度](../../updates/2026-12-17/#fidelity-resolution-principle) · 2026-12-17
   - [VEL：可验证经验学习](../../updates/2026-12-15/#vel) · 2026-12-15
   - [HintTrees：反事实引导信用分配](../../updates/2026-12-15/#hinttrees) · 2026-12-15
   - [Rubric Reward：超越正确性的奖励设计](../../updates/2026-12-12/#rubric-reward) · 2026-12-12
   - [CF-MoE：决策对齐信用分解](../../updates/2026-12-12/#cf-moe) · 2026-12-12
   - [PESTO：论文代理任务训练](../../updates/2026-12-11/#pesto) · 2026-12-11
   - [AnyTool-Agent：API引导的执行优化](../../updates/2026-12-09/#anytool-agent-api) · 2026-12-09
   - [Skill Adherence：技能遵循度奖励](../../updates/2026-12-08/#skill-adherence) · 2026-12-08
   - [PAC：预训练对齐价值建模](../../updates/2026-12-08/#pac) · 2026-12-08
   - [LHCA：学习式事后信用分配](../../updates/2026-12-08/#lhca) · 2026-12-08
   - [兄弟动作价值：局部搜索信用分配](../../updates/2026-12-08/#item-90) · 2026-12-08
   - [ARG：结果门控重读信用分配](../../updates/2026-12-08/#arg) · 2026-12-08
   - [SPACE：任务进度与动作对齐](../../updates/2026-12-05/#space) · 2026-12-05
   - [AgentEvolver：提问导航归因式自进化](../../updates/2026-12-05/#agentevolver) · 2026-12-05
   - [CRISP：历史决策对比信用分配](../../updates/2026-12-04/#crisp) · 2026-12-04
   - [KuaFu-Credit：奖惩解耦逐轮信用分配](../../updates/2026-12-03/#kuafu-credit) · 2026-12-03
   - [不完美过程奖励：有限预算反馈反转](../../updates/2026-12-03/#item-107) · 2026-12-03
   - [TAP：尾部风险感知后训练](../../updates/2026-12-02/#tap) · 2026-12-02
   - [SuffiCE：后缀兼容性稠密监督](../../updates/2026-12-01/#suffice) · 2026-12-01
   - [ProCAP：多维行为信用分配](../../updates/2026-12-01/#procap) · 2026-12-01
   - [MiRA：子目标里程碑奖励](../../updates/2026-12-01/#mira) · 2026-12-01
   - [FACT：受控轨迹动作归因](../../updates/2026-12-01/#fact) · 2026-12-01
   - [ATPO：树采样双层信用分配](../../updates/2026-12-01/#atpo) · 2026-12-01
   - [上下文价值学习：词元级信用分配](../../updates/2026-11-30/#item-31) · 2026-11-30
   - [OOAS：聚合反馈驱动的动态转向](../../updates/2026-11-28/#ooas) · 2026-11-28
   - [DFPO：单轨迹直接反馈优化](../../updates/2026-11-28/#dfpo) · 2026-11-28
   - [SPLICE：学习者条件选项拼接](../../updates/2026-11-26/#splice) · 2026-11-26
   - [RLVB：可验证信念奖励决策时机](../../updates/2026-11-25/#rlvb) · 2026-11-25
   - [MSPO：模块特定信用分配](../../updates/2026-11-25/#mspo) · 2026-11-25
   - [FGL：修复器似然引导代码定位](../../updates/2026-11-25/#fgl) · 2026-11-25
   - [SH-PRM：语义分段短程监督](../../updates/2026-11-23/#sh-prm) · 2026-11-23
   - [DM-PRM：决策模型零样本过程奖励](../../updates/2026-11-23/#dm-prm) · 2026-11-23
   - [ECA：证据增益式信用分配](../../updates/2026-11-19/#eca) · 2026-11-19
   - [OPSD4MAS：将多智能体通信转化为词元级信用](../../updates/2026-11-14/#opsd4mas) · 2026-11-14
   - [OMA：控制多轮智能体强化学习中的长度依赖轨迹影响](../../updates/2026-11-14/#oma) · 2026-11-14
   - [行动者、评判者还是教师？长时程智能体中的决策模型](../../updates/2026-11-14/#item-11) · 2026-11-14
   - [TreeOPSD：树式信用分配提升深度研究智能体准确率](../../updates/2026-11-13/#treeopsd) · 2026-11-13
   - [TACA：面向工具调用转移的信用分配](../../updates/2026-11-12/#taca) · 2026-11-12
   - [MCPO：基于边际犹豫度的 Token 信用分配](../../updates/2026-11-12/#mcpo-token) · 2026-11-12
   - [即插即用验证器解耦过程奖励，稳定长程智能体推理](../../updates/2026-11-12/#item-167) · 2026-11-12
   - [AgentOPSD：递归信念修正实现轮次级信用分配](../../updates/2026-11-12/#agentopsd) · 2026-11-12
   - [AttnSR：基于注意力的长程智能体步级奖励分配](../../updates/2026-11-08/#attnsr) · 2026-11-08
   - [TurnWise：回合级信用分配推进流式视频强化学习](../../updates/2026-11-06/#turnwise) · 2026-11-06
   - [TriGRPO：面向智能体强化学习的树上后见信用分配](../../updates/2026-11-06/#trigrpo) · 2026-11-06
   - [SGR-OPSD：基于子目标规划与图正则信用分配的智能体强化学习](../../updates/2026-11-06/#sgr-opsd) · 2026-11-06
   - [ORSD：动态过程准则驱动的特权词元级信用分配](../../updates/2026-11-06/#orsd) · 2026-11-06
   - [Octopus：基于潜在 KV 分支的单模型多智能体强化学习框架](../../updates/2026-11-06/#octopus-kv) · 2026-11-06
   - [BLPO：面向长程 LLM 智能体的跨任务策略优化](../../updates/2026-11-06/#blpo-llm) · 2026-11-06
   - [CREDO：面向时序推理智能体的证据条件信用分配](../../updates/2026-11-03/#credo) · 2026-11-03
   - [CivHarness：以回放反馈训练长程 Freeciv 智能体](../../updates/2026-11-02/#civharness-freeciv) · 2026-11-02
   - [WorkRover：递归环境演化扩展长程协同智能体训练](../../updates/2026-10-30/#workrover) · 2026-10-30
   - [ConCal：通过续程共享校准长程智能体动作价值](../../updates/2026-10-29/#concal) · 2026-10-29
6. **训练要素共演**：任务、观测、奖励、脚手架与状态管理应随策略能力共演；技能取舍须以同任务同策略带/不带配对对照评估，与任务难度解耦，逐步撤除可作课程信号。辅助预测与动作目标因果对齐并分开归一化。
   - [SwitchPoint：反事实分支学策略切换时机](../../updates/2026-12-30/#switchpoint) · 2026-12-30
   - [RSI-Galaxy：智能体脚手架的演进与内化](../../updates/2026-12-26/#rsi-galaxy) · 2026-12-26
   - [GEAR：环境对齐评分规则协同演化](../../updates/2026-12-26/#gear) · 2026-12-26
   - [R²Orch：技能撤除驱动的递归自我对弈](../../updates/2026-12-23/#r-orch) · 2026-12-23
   - [Intellect-4：模型-脚手架联合后训练](../../updates/2026-12-22/#intellect-4) · 2026-12-22
   - [动作观测解耦与目标对齐](../../updates/2026-12-19/#item-65) · 2026-12-19
   - [EvoSynth：能力诊断式数据自演化](../../updates/2026-12-19/#evosynth) · 2026-12-19
   - [MORL：多编排联合强化学习](../../updates/2026-12-17/#morl) · 2026-12-17
   - [RACER：角色对齐式探索规则构造](../../updates/2026-12-16/#racer) · 2026-12-16
   - [CAMEL：可演化多智能体框架](../../updates/2026-12-16/#camel) · 2026-12-16
   - [CoWISE：任务结果驱动世界建模](../../updates/2026-12-15/#cowise) · 2026-12-15
   - [ColorGUI：模型脚手架协同演化](../../updates/2026-12-15/#colorgui) · 2026-12-15
   - [CoGrow：规划与控制协同演化](../../updates/2026-12-15/#cogrow) · 2026-12-15
   - [AutoRL：多智能体闭环自治训练](../../updates/2026-12-15/#autorl) · 2026-12-15
   - [ArtRL：在线自适应任务重写](../../updates/2026-12-15/#artrl) · 2026-12-15
   - [Emelia：探索精通蒸馏闭环](../../updates/2026-12-12/#emelia) · 2026-12-12
   - [EvoHint：可学习提示协同演化](../../updates/2026-12-11/#evohint) · 2026-12-11
   - [SPM：诊断驱动的定向可塑性维护](../../updates/2026-12-09/#spm) · 2026-12-09
   - [CoTaP：工具策略协同演化](../../updates/2026-12-08/#cotap) · 2026-12-08
   - [B-Skill：贝叶斯更新式技能生成](../../updates/2026-12-08/#b-skill) · 2026-12-08
   - [PAT：自举训练本地VLA](../../updates/2026-12-05/#pat-vla) · 2026-12-05
   - [AgentEvolver：提问导航归因式自进化](../../updates/2026-12-05/#agentevolver) · 2026-12-05
   - [一步记忆：提升自博弈容错](../../updates/2026-12-02/#item-64) · 2026-12-02
   - [TeachRSI²：师导双环视觉关系学习](../../updates/2026-12-01/#teachrsi) · 2026-12-01
   - [MemRSI：递归策略脚手架共演](../../updates/2026-12-01/#memrsi) · 2026-12-01
   - [EPGA：像素驱动开放世界策略学习](../../updates/2026-12-01/#epga) · 2026-12-01
   - [Sports Agent：反馈驱动闭环自进化](../../updates/2026-11-26/#sports-agent) · 2026-11-26
   - [Habitats：开放式智能体目标演化](../../updates/2026-11-25/#habitats) · 2026-11-25
   - [Sage-Evolve-Preview：自适应观测驱动持续改进](../../updates/2026-11-20/#sage-evolve-preview) · 2026-11-20
   - [Piccolo：模型数据协同自进化](../../updates/2026-11-20/#piccolo) · 2026-11-20
   - [Evo²：权重与Harness协同进化](../../updates/2026-11-20/#evo-harness) · 2026-11-20
   - [WATERFALL：进化式奖励发现](../../updates/2026-11-19/#waterfall) · 2026-11-19
   - [ModHarness-RL：可学习演化脚手架](../../updates/2026-11-16/#modharness-rl) · 2026-11-16
   - [RuACT：将失活评分准则转化为自适应批评者与教师](../../updates/2026-11-12/#ruact) · 2026-11-12
   - [ORSD：动态过程准则驱动的特权词元级信用分配](../../updates/2026-11-06/#orsd) · 2026-11-06
   - [Self-Evolving Rubrics：自进化准则驱动强化学习](../../updates/2026-11-02/#self-evolving-rubrics) · 2026-11-02
   - [RACE：策略与评分准则的奖励自适应协同演化](../../updates/2026-10-30/#race) · 2026-10-30
7. **分工通信共演**：高约束任务宜用角色、预算与不确定点复核约束分工；实时异构分工可用共享奖励自博弈内化，免阻塞编排。评测须拆分信息共享与成员推理，防通信增益误判为能力进化或合谋。
   - [SpeedCUA：非对称自博弈实时操作](../../updates/2026-12-30/#speedcua) · 2026-12-30
   - [TutorForge：援助历史驱动学习归因](../../updates/2026-12-17/#tutorforge) · 2026-12-17
   - [AutoRL：多智能体闭环自治训练](../../updates/2026-12-15/#autorl) · 2026-12-15
   - [RCI：共享与推理解耦](../../updates/2026-12-11/#rci) · 2026-12-11
   - [Solly：正则化自博弈诈唬](../../updates/2026-12-09/#solly) · 2026-12-09
   - [LOrE：多智能体探索编排](../../updates/2026-12-09/#lore) · 2026-12-09
   - [CoMO：反事实消息信用分配](../../updates/2026-12-08/#como) · 2026-12-08
   - [NavBrain-VLN：自演化协作式视觉导航](../../updates/2026-12-05/#navbrain-vln) · 2026-12-05
   - [AutoCon：多智能体临床后训练](../../updates/2026-12-05/#autocon) · 2026-12-05
   - [Alpha-Kitten：联赛自博弈破解隐信息牌局](../../updates/2026-12-02/#alpha-kitten) · 2026-12-02
   - [PROVE：证据驱动的协议强化](../../updates/2026-11-26/#prove) · 2026-11-26
   - [多玩家社交游戏：可验证社会智能训练](../../updates/2026-11-25/#item-63) · 2026-11-25
   - [Avalon-M1：集体奖励组织训练](../../updates/2026-11-25/#avalon-m1) · 2026-11-25
   - [s³：通过协作式多智能体强化学习扩展智能体群体](../../updates/2026-11-12/#item-215) · 2026-11-12
   - [R²Orch：通过技能内化与自博弈实现智能体编排的递归自我改进](../../updates/2026-11-03/#r-orch) · 2026-11-03
   - [ZEST-Search：零标签异构协同演化训练工具高效搜索智能体](../../updates/2026-10-30/#zest-search) · 2026-10-30
   - [The Trinity：能力驱动的多模态智能体递归自我改进](../../updates/2026-10-29/#the-trinity) · 2026-10-29
8. **失败恢复训练**：多轮RL应显式训练错误恢复：保留失败现场与续跑结果，从根因定向恢复；自产修正可作监督、常优于同算力纯RL；转正须独立执行认证或已验证动作救援，不能仅凭局部测试。
   - [Dr. Scout：从失败回溯学改搜方向](../../updates/2026-12-29/#dr-scout) · 2026-12-29
   - [AuroRUA：反思引导的错误恢复自训练](../../updates/2026-12-24/#aurorua) · 2026-12-24
   - [TraceGym：失败驱动环境合成](../../updates/2026-12-17/#tracegym) · 2026-12-17
   - [STIR：状态引导式轨迹修复](../../updates/2026-12-17/#stir) · 2026-12-17
   - [RESCUE：执行认证式事后重标](../../updates/2026-12-15/#rescue) · 2026-12-15
   - [HARVEST：验证经验类比救援](../../updates/2026-12-15/#harvest) · 2026-12-15
   - [闭环RLVR：多轮工具轨迹训练](../../updates/2026-12-09/#rlvr) · 2026-12-09
   - [EviPilot：证据支撑式具身后训练](../../updates/2026-12-05/#evipilot) · 2026-12-05
   - [失败成本：错误历史的持续代价](../../updates/2026-12-01/#item-214) · 2026-12-01
   - [Repair Witnesses：自举见证监督代码修复](../../updates/2026-11-30/#repair-witnesses) · 2026-11-30
   - [SPLICE：学习者条件选项拼接](../../updates/2026-11-26/#splice) · 2026-11-26
   - [DeLoop：重复动作自监督脱环](../../updates/2026-11-17/#deloop) · 2026-11-17
   - [SteerDistill：闭环教师引导的 LLM 智能体量化](../../updates/2026-11-13/#steerdistill-llm) · 2026-11-13
   - [TopoVerus：基于学习反例与课程奖励的形式化证明修复](../../updates/2026-11-12/#topoverus) · 2026-11-12
   - [AutoScaffold：AI 自动生成自适应训练脚手架](../../updates/2026-11-12/#autoscaffold-ai) · 2026-11-12
   - [Harness-S：从同源脚手架学习实现可泛化智能体训练](../../updates/2026-11-06/#harness-s) · 2026-11-06
   - [多轮强化学习究竟提升了 LLM 智能体的什么能力？](../../updates/2026-11-05/#llm-3) · 2026-11-05
   - [ReTerm：让Code Agent从失败恢复中递归自我改进](../../updates/2026-11-04/#reterm-code-agent) · 2026-11-04
9. **长程会话与记忆**：长程策略要混合交互预算、渐进式rollout、无重置会话及上下文缺失；记忆检索按难度与证据充分性多轮探索。缺失增强须过滤无监督依据动作，并按领域和掌握度配额。
   - [Messi：记忆保留态信用分配](../../updates/2026-12-22/#messi) · 2026-12-22
   - [MemForage：强化学习记忆觅食](../../updates/2026-12-17/#memforage) · 2026-12-17
   - [VeilGRPO：观测掩码与响应过滤](../../updates/2026-12-05/#veilgrpo) · 2026-12-05
   - [No Reset：无重置序列强化学习](../../updates/2026-12-01/#no-reset) · 2026-12-01
   - [Maco-RL：配额调度与三缓冲采样](../../updates/2026-11-26/#maco-rl) · 2026-11-26
   - [多轮强化学习究竟提升了 LLM 智能体的什么能力？](../../updates/2026-11-05/#llm-3) · 2026-11-05
   - [GUI 智能体的高效自适应训练：学习位置与 rollout 范围联合优化](../../updates/2026-10-30/#gui-rollout) · 2026-10-30
10. **在策略经验蒸馏**：蒸馏应在学生实际访问的状态上，以执行证据和下游进展校准监督；外推目标须限制探索熵过快收缩，前缀回放须校正可达性与生成一致性。只用部署可见信息，不复制隐藏思维链。
    - [Learning to Surpass：锚定比较反馈超越示范](../../updates/2026-12-24/#learning-to-surpass) · 2026-12-24
    - [WorldOPD：教师模拟世界的在策略蒸馏](../../updates/2026-12-22/#worldopd) · 2026-12-22
    - [CoCo-Alpha：长程技能在策略自蒸馏](../../updates/2026-12-17/#coco-alpha) · 2026-12-17
    - [Nanbeige4.3-3B：奖励加权在策略蒸馏](../../updates/2026-12-15/#nanbeige4-3-3b) · 2026-12-15
    - [ECOS：探索校准式在策略自蒸馏](../../updates/2026-12-09/#ecos) · 2026-12-09
    - [ADM：前瞻偏好动作决策](../../updates/2026-12-09/#adm) · 2026-12-09
    - [ReActOPSD：重思标记恢复动作蒸馏](../../updates/2026-12-08/#reactopsd) · 2026-12-08
    - [OPHD：离策略回溯蒸馏](../../updates/2026-12-08/#ophd) · 2026-12-08
    - [AdaOPD：自适应前缀回放蒸馏](../../updates/2026-12-03/#adaopd) · 2026-12-03
    - [LookAheadOPD：进度引导式在策略蒸馏](../../updates/2026-12-01/#lookaheadopd) · 2026-12-01
    - [H-Search：状态化搜索与决策训练](../../updates/2026-12-01/#h-search) · 2026-12-01
    - [CoT-Factory：动作条件式思维链补全](../../updates/2026-12-01/#cot-factory) · 2026-12-01
    - [OEAR：在策略经验蒸馏](../../updates/2026-11-30/#oear) · 2026-11-30
    - [CoT-Proxy：跨格式长程策略蒸馏](../../updates/2026-11-26/#cot-proxy) · 2026-11-26
    - [CARE-OPD：覆盖采集与证据回放](../../updates/2026-11-26/#care-opd) · 2026-11-26
    - [CGSI：上下文对齐技能内化](../../updates/2026-11-25/#cgsi) · 2026-11-25
    - [Tool-to-Self：视觉工具能力内化](../../updates/2026-11-24/#tool-to-self) · 2026-11-24
    - [ADAPT：成本感知求助后训练](../../updates/2026-11-24/#adapt) · 2026-11-24
    - [SEED：自进化在策略蒸馏](../../updates/2026-11-19/#seed) · 2026-11-19
    - [COPD：通信式黑箱在策略蒸馏](../../updates/2026-11-19/#copd) · 2026-11-19
    - [SWE-OPD：仓库交互式在策略蒸馏](../../updates/2026-11-18/#swe-opd) · 2026-11-18
    - [HARNESS-ZERO：智能体驱动的脚手架蒸馏](../../updates/2026-11-17/#harness-zero) · 2026-11-17
    - [JudgeMix：评判器引导的混合轨迹智能体数据合成](../../updates/2026-11-14/#judgemix) · 2026-11-14
    - [Reframe：观测对齐的多教师在策略蒸馏提升智能体视觉推理](../../updates/2026-11-12/#reframe) · 2026-11-12
    - [哪些成功轨迹适合作为参考？面向多轮在策略蒸馏的动作序列对齐](../../updates/2026-11-12/#item-95) · 2026-11-12
    - [ECOS：环境校准的智能体在策略自蒸馏](../../updates/2026-11-12/#ecos) · 2026-11-12
    - [CAMP-II：通过在策略蒸馏释放文件操作的长期记忆潜力](../../updates/2026-11-12/#camp-ii) · 2026-11-12
    - [SCOPE：从局部技能渐进探索长程网页任务](../../updates/2026-11-06/#scope) · 2026-11-06
    - [RLiD：在决策平面强化学习语言智能体](../../updates/2026-11-06/#rlid) · 2026-11-06
    - [MDSKILL：多视图蒸馏实现技能记忆内化与智能体自进化](../../updates/2026-11-06/#mdskill) · 2026-11-06
    - [稳定智能体强化学习中的在策略定向引导](../../updates/2026-11-06/#item-53) · 2026-11-06
    - [ActionOPD：面向智能体决策的动作级在策略蒸馏](../../updates/2026-11-01/#actionopd) · 2026-11-01
11. **轨迹预热强化**：先用能力卡驱动的持续预训练补齐领域语义、知识与工具交互，再以可执行、覆盖部署接口的轨迹SFT塑形；保留调用前推理，筛除坏习惯后再做执行奖励RL。
    - [SUPACODER：执行反馈强化学习生成 GPU 内核](../../updates/2026-12-29/#supacoder-gpu) · 2026-12-29
    - [Web2LongTraj：网络语料构建长时程轨迹](../../updates/2026-12-22/#web2longtraj) · 2026-12-22
    - [daVinci-Searcher：循环感知轨迹筛选](../../updates/2026-12-19/#davinci-searcher) · 2026-12-19
    - [MolmoWeb2：实时网站强化训练](../../updates/2026-12-17/#molmoweb2) · 2026-12-17
    - [Agentic CPT：能力卡驱动持续预训练](../../updates/2026-12-16/#agentic-cpt) · 2026-12-16
    - [Harness Adapters：轻量权重适配Agent工具](../../updates/2026-12-09/#harness-adapters-agent) · 2026-12-09
    - [MolmoWeb 2：异步强化长程浏览](../../updates/2026-12-03/#molmoweb-2) · 2026-12-03
    - [PRIOR：调用前推理保留工具能力](../../updates/2026-11-26/#prior) · 2026-11-26
    - [Harness Rehearsal：任务与接口能力解耦](../../updates/2026-11-25/#harness-rehearsal) · 2026-11-25
    - [AutoMaster：技能引导式自主后训练](../../updates/2026-11-20/#automaster) · 2026-11-20
    - [RSI-Prime：决策级损失掩码训练](../../updates/2026-11-19/#rsi-prime) · 2026-11-19
    - [Agent-R²：基于真实来源数据合成扩展生产力智能体](../../updates/2026-11-08/#agent-r) · 2026-11-08
    - [Axion 1.0：简化训练的开放智能体基础模型](../../updates/2026-11-05/#axion-1-0) · 2026-11-05
    - [HarnessSQL：面向真实数据库的长程交互 SQL Agent 训练框架](../../updates/2026-11-04/#harnesssql-sql-agent) · 2026-11-04
    - [Trajectory2Gym：面向工具智能体的决策接地交互合成](../../updates/2026-11-03/#trajectory2gym) · 2026-11-03
    - [WorkFactory：将职业意图转化为可执行任务以规模化训练智能体](../../updates/2026-10-29/#workfactory) · 2026-10-29
12. **递归更新审计**：每轮用隔离独立演化的黑盒考试、对照与轨迹审计查遗忘、操控、饱和与盲区；防污染须由训练基建事前拦截，事后审计已晚；敏感度与保护价值分估，不可信节点按规则选样审计。
    - [TAM：梯度封顶防长尾知识坍缩](../../updates/2026-12-30/#tam) · 2026-12-30
    - [ReAscent：蒸馏重启递归自我改进](../../updates/2026-12-30/#reascent) · 2026-12-30
    - [PostTrainBench-Pro：受控算力下的智能体后训练评测](../../updates/2026-12-26/#posttrainbench-pro) · 2026-12-26
    - [Sage Evolve：黑盒动态观测自进化](../../updates/2026-12-17/#sage-evolve) · 2026-12-17
    - [Who Selects?：轨迹筛选隐蔽操控](../../updates/2026-12-16/#who-selects) · 2026-12-16
    - [COMPASS：组件级诊断与定向保护](../../updates/2026-12-16/#compass) · 2026-12-16
    - [AstraForge：行为引导式权重修复](../../updates/2026-12-15/#astraforge) · 2026-12-15
    - [RSIGames-PlayBench：版本化游戏评测审计](../../updates/2026-12-13/#rsigames-playbench) · 2026-12-13
    - [RGSP：原则保持式递归自博弈](../../updates/2026-12-10/#rgsp) · 2026-12-10
    - [闭环RLVR：多轮工具轨迹训练](../../updates/2026-12-09/#rlvr) · 2026-12-09
    - [EHP-Bench：探索操纵倾向评测](../../updates/2026-12-09/#ehp-bench) · 2026-12-09
    - [Nacra：确定性智能体评测控制面](../../updates/2026-12-08/#nacra) · 2026-12-08
    - [SeqSC：序列级分数中心化](../../updates/2026-12-05/#seqsc) · 2026-12-05
    - [RLVR：胜率提升不等于可靠推理](../../updates/2026-12-05/#rlvr) · 2026-12-05
    - [AUTOEMBED：编码智能体训练嵌入](../../updates/2026-12-05/#autoembed) · 2026-12-05
    - [CogArch：候选答案选择式自我改进](../../updates/2026-12-03/#cogarch) · 2026-12-03
    - [Sampler Replay：采样器状态重放](../../updates/2026-12-01/#sampler-replay) · 2026-12-01
    - [RFPO：无比率稳健策略优化](../../updates/2026-12-01/#rfpo) · 2026-12-01
    - [可执行环境持续学习：执行验证式技能积累](../../updates/2026-12-01/#item-72) · 2026-12-01
    - [优势变化查询：按学习信号筛查错误](../../updates/2026-12-01/#item-175) · 2026-12-01
    - [ASFT：加权锚定递归自训练](../../updates/2026-12-01/#asft) · 2026-12-01
    - [AgenticRL-Bench：真实事故式强化学习评测](../../updates/2026-12-01/#agenticrl-bench) · 2026-12-01
    - [AutoRL：多智能体自治强化学习](../../updates/2026-11-28/#autorl) · 2026-11-28
    - [U-Statistics-Powered LLM Reasoning：悲观估计自适应组规模](../../updates/2026-11-26/#u-statistics-powered-llm-reasoning) · 2026-11-26
    - [Online Environment Repair：在线修复验证环境](../../updates/2026-11-25/#online-environment-repair) · 2026-11-25
    - [EPRO：不完美预测下的鲁棒策略优化](../../updates/2026-11-25/#epro) · 2026-11-25
    - [AgriManager：农业策略模式迁移评测](../../updates/2026-11-24/#agrimanager) · 2026-11-24
    - [SiliconGym：跨工具链EDA强化学习环境](../../updates/2026-11-21/#silicongym-eda) · 2026-11-21
    - [Stability Gap：持续强化学习稳定性缺口](../../updates/2026-11-20/#stability-gap) · 2026-11-20
    - [Optimistic Verifiers：精确过程预言机审计](../../updates/2026-11-18/#optimistic-verifiers) · 2026-11-18
    - [Jev-as-a-Reward：概率安全评判验证](../../updates/2026-11-18/#jev-as-a-reward) · 2026-11-18
    - [TrainExplorer：规划解耦式后训练探索](../../updates/2026-11-17/#trainexplorer) · 2026-11-17
    - [G-CAST：治理式持续自训练](../../updates/2026-11-16/#g-cast) · 2026-11-16
    - [AutoRL：多智能体闭环强化学习](../../updates/2026-11-16/#autorl) · 2026-11-16
    - [前沿编程 LLM 是在编码还是作弊？](../../updates/2026-11-12/#llm-7) · 2026-11-12
    - [自适应课程下的强化学习训练稳定性](../../updates/2026-11-12/#item-209) · 2026-11-12
    - [基于监控器的强化学习奖励作弊干预设计](../../updates/2026-11-12/#item-177) · 2026-11-12
    - [RL 后训练为何失效：实战教训与排障指南](../../updates/2026-11-12/#item-149) · 2026-11-12
    - [Continual-ARC：衡量智能体终身技能习得](../../updates/2026-11-12/#continual-arc) · 2026-11-12
    - [Agentic-OPD：通过在策略蒸馏恢复智能体遗忘能力](../../updates/2026-11-12/#agentic-opd) · 2026-11-12
    - [群体依赖奖励下，GRPO会演变为零和锦标赛](../../updates/2026-11-06/#grpo) · 2026-11-06
    - [RSI-Master：受控实验驱动的自主模型改进](../../updates/2026-10-30/#rsi-master) · 2026-10-30
    - [RSI Arena：基于人类反馈的递归自我改进实验](../../updates/2026-10-30/#rsi-arena) · 2026-10-30
    - [下一轮部署前：诊断策略更新引发的技能效用变化](../../updates/2026-10-30/#item-72) · 2026-10-30
13. **相对信号恢复**：组内同质或同奖停滞时，用参数扰动、前缀筛选或自修正制造差异，或以未用证据重写任务锚定能力前沿；全组同错分支致优势归零，可叠加有界分支信用；死区改用在策略自蒸馏。
    - [FinBACE：分支感知信用分配](../../updates/2026-12-26/#finbace) · 2026-12-26
    - [Learning at the Frontier：基于未用证据的整任务重写](../../updates/2026-12-25/#learning-at-the-frontier) · 2026-12-25
    - [AF-OPD：在策略自蒸馏破解弃权死区](../../updates/2026-12-22/#af-opd) · 2026-12-22
    - [STIR：状态引导式轨迹修复](../../updates/2026-12-17/#stir) · 2026-12-17
    - [TRACE：上下文自引导轨迹塑形](../../updates/2026-12-11/#trace) · 2026-12-11
    - [SG-GRPO：空间前缀引导策略优化](../../updates/2026-12-11/#sg-grpo) · 2026-12-11
    - [PSN-RLVR：参数空间噪声恢复强化学习模型探索能力](../../updates/2026-10-30/#psn-rlvr) · 2026-10-30
14. **去模型化深度**：用任务工作量、结构复杂度和必要顺序交互深度标注长程难度，不用模型轮数或成功率，避免课程随基座变化而失真。
    - [BuggyMLE：可控注错扩展工程难度](../../updates/2026-11-20/#buggymle) · 2026-11-20
    - [终端长程任务的真实深度测量与合成](../../updates/2026-11-03/#item-30) · 2026-11-03
15. **部署经验飞轮**：真实执行经验按后续增益策展，验证修复后分阶段再训练成飞轮；动力学漂移用无奖励交互适应。存参数或外置脚手架逐批实测择优；内化经安全门控，时机看修正可实现性与跨查询一致性。
    - [MemDist：记忆引导式自蒸馏](../../updates/2026-12-30/#memdist) · 2026-12-30
    - [RSI-Galaxy：智能体脚手架的演进与内化](../../updates/2026-12-26/#rsi-galaxy) · 2026-12-26
    - [SCALE：技能-策略协同演化](../../updates/2026-12-22/#scale) · 2026-12-22
    - [Latch：选择性演化时机预测](../../updates/2026-12-22/#latch) · 2026-12-22
    - [ECA：智能体经验按媒介择优分配](../../updates/2026-12-22/#eca) · 2026-12-22
    - [BubbleTune：服务空闲算力蒸馏经验](../../updates/2026-12-15/#bubbletune) · 2026-12-15
    - [AdaBFM：无奖励持续动力适应](../../updates/2026-12-12/#adabfm) · 2026-12-12
    - [AscendLLM：经验驱动内核后训练](../../updates/2026-12-08/#ascendllm) · 2026-12-08
    - [ReAgent：闭环自愈式工具调用](../../updates/2026-12-03/#reagent) · 2026-12-03
    - [Sleep-Time Training：睡眠期经验内化](../../updates/2026-12-01/#sleep-time-training) · 2026-12-01
    - [G-Skill：图驱动技能演化](../../updates/2026-12-01/#g-skill) · 2026-12-01
    - [SRE：单反馈锚定探索](../../updates/2026-11-30/#sre) · 2026-11-30
    - [vSFT：语言监督式测试时调优](../../updates/2026-11-26/#vsft) · 2026-11-26
    - [E2L：梯度对齐经验演化](../../updates/2026-11-25/#e2l) · 2026-11-25
    - [From Acting to Learning：优化器感知梯度选样](../../updates/2026-11-23/#from-acting-to-learning) · 2026-11-23
    - [Terminal-RSI：递归改写与策略精炼](../../updates/2026-11-17/#terminal-rsi) · 2026-11-17
    - [ACE-RL：基于经验交接强化学习的递归自我改进](../../updates/2026-11-14/#ace-rl) · 2026-11-14
    - [知识在脚手架、可靠性在权重：无教师智能体协同演化](../../updates/2026-11-13/#item-26) · 2026-11-13
    - [NeoHorse-1.5-Flash Preview开启Agent模型RSI第二轮迭代](../../updates/2026-11-12/#neohorse-1-5-flash-preview-agent-rsi) · 2026-11-12
    - [ENGRAM：通过验证式巩固将智能体经验内化为权重](../../updates/2026-11-12/#engram) · 2026-11-12
    - [CARE：面向生产客服智能体的证据驱动递归自我改进](../../updates/2026-11-06/#care) · 2026-11-06
    - [ReTerm：让Code Agent从失败恢复中递归自我改进](../../updates/2026-11-04/#reterm-code-agent) · 2026-11-04
    - [NorthCUA：以规模化经验加速计算机操作智能体](../../updates/2026-11-04/#northcua) · 2026-11-04
    - [CUA-Master：开放世界双循环递归改进计算机使用智能体](../../updates/2026-11-04/#cua-master) · 2026-11-04
    - [百度搜索通过在线反馈闭环实现递归自我进化](../../updates/2026-11-01/#item-1) · 2026-11-01
<!-- experience-seen: 2026-12-24/aurorua 2026-12-24/egas 2026-12-24/focalrl 2026-12-24/learning-to-surpass 2026-12-24/vivid 2026-12-25/ace 2026-12-25/cdup 2026-12-25/learning-at-the-frontier 2026-12-25/s1bylsense-s1 2026-12-25/tracecraft 2026-12-26/brit 2026-12-26/finbace 2026-12-26/gear 2026-12-26/item-23 2026-12-26/posttrainbench-pro 2026-12-26/rsi-galaxy 2026-12-28/rl-rlhf-kimi-k3 2026-12-29/dr-scout 2026-12-29/rica 2026-12-29/supacoder-gpu 2026-12-30/chronicle 2026-12-30/memdist 2026-12-30/reascent 2026-12-30/speedcua 2026-12-30/swe-flip 2026-12-30/switchpoint 2026-12-30/tam 2026-12-31/crest 2026-12-31/lossslice 2026-12-31/multi-turn-flowbalance 2026-12-31/privileged-ppo -->
<!-- research-experience:end -->

## 相关工作

**代码 / 框架**
- [verl](https://github.com/verl-project/verl) — 字节跳动开源的 LLM RL 训练框架，Agentic RL 主流基础设施
- [SkyRL](https://github.com/NovaSky-AI/SkyRL) — 面向长程多轮 Agent 任务的模块化 RL 框架
- [rLLM](https://github.com/rllm-org/rllm) — Agentica 面向语言 Agent 后训练的 RL 框架
- [Agent Lightning](https://github.com/microsoft/agent-lightning) — 微软"训练任意 Agent"的 RL 框架，训练与 Agent 实现解耦
- [ART](https://github.com/OpenPipe/ART) — Agent Reinforcement Trainer，多轮 Agent 的 GRPO 训练
- [AgentGym](https://github.com/WooooDyy/AgentGym) — 多环境 Agent 训练-评测平台与自进化方法 AgentEvol
- [WebRL](https://github.com/THUDM/WebRL) — 自进化在线课程 RL 训练 Web Agent
- [RAGEN](https://github.com/mll-lab-nu/RAGEN) — 多轮 RL 训练 Agent 并诊断自进化失败模式
- [Absolute Zero Reasoner](https://github.com/LeapLabTHU/Absolute-Zero-Reasoner) — 零数据自博弈：模型自己出题、自己解题
- [SPIRAL](https://github.com/spiral-rl/spiral) — 零和博弈自博弈激发推理能力
- [AgentTuning](https://github.com/THUDM/AgentTuning) — 轨迹微调赋予 LLM 通用 Agent 能力
- [AgentEvolver](https://github.com/modelscope/AgentEvolver) — 自进化 Agent 系统：自问、自导航、自归因

**论文**
- [The Landscape of Agentic Reinforcement Learning for LLMs: A Survey](https://arxiv.org/abs/2509.02547) — Agentic RL 全景综述
- [AgentTuning: Enabling Generalized Agent Abilities for LLMs](https://arxiv.org/abs/2310.12823)
- [AgentGym: Evolving Large Language Model-based Agents across Diverse Environments](https://arxiv.org/abs/2406.04151)
- [WebRL: Training LLM Web Agents via Self-Evolving Online Curriculum Reinforcement Learning](https://arxiv.org/abs/2411.02337)
- [RAGEN: Understanding Self-Evolution in LLM Agents via Multi-Turn Reinforcement Learning](https://arxiv.org/abs/2504.20073) — StarPO 框架与"回声陷阱"
- [Absolute Zero: Reinforced Self-play Reasoning with Zero Data](https://arxiv.org/abs/2505.03335)
- [SPIRAL: Self-Play on Zero-Sum Games Incentivizes Reasoning via Multi-Agent Multi-Turn Reinforcement Learning](https://arxiv.org/abs/2506.24119)
- [Self-Play Fine-Tuning Converts Weak Language Models to Strong Language Models](https://arxiv.org/abs/2401.01335) — SPIN
- [SWEET-RL: Training Multi-Turn LLM Agents on Collaborative Reasoning Tasks](https://arxiv.org/abs/2503.15478) — 多轮信用分配
- [Agent Lightning: Train ANY AI Agents with Reinforcement Learning](https://arxiv.org/abs/2508.03680)
- [Scaling Agent Learning via Experience Synthesis](https://arxiv.org/abs/2511.03773) — DreamGym：合成经验放大 Agent RL
- [AgentEvolver: Towards Efficient Self-Evolving Agent System](https://arxiv.org/abs/2511.10395)
