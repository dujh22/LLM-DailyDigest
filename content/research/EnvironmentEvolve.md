+++
title = 'EnvironmentEvolve'
proposer = '杜晋华'
since = '2026-09-24'
date = 2026-09-24T00:00:00+08:00
draft = false
toc = true
+++

# EnvironmentEvolve

> 研究方向：**环境自进化**——智能体训练环境的自动合成、难度进化与智能体—环境协同演化。

## 研究范畴

环境自进化（environment self-evolution / environment engineering）把训练环境本身当作可进化对象：环境 E 由任务生成器、执行载体和验证器组成，是一台可扩展的经验数据生产机器（d = (E, q, τ, v)）。本方向涵盖：训练环境与任务的自动合成（API 池 / 工具图 / 代码化环境）、环境逐组件自纠错、同一策略兼任环境生成器与求解器的协同进化（EvoEnv 类）、存量 benchmark 的插件化改装复用，以及 Environment-as-a-Service 等基础设施形态。社区关注的核心问题包括：环境必须同时满足可执行与可验证这一质量底线、任务难度如何持续对准模型能力边界（自动课程）、环境规模是否存在 scaling law，以及智能体进化与环境进化如何形成稳定的共同进化闭环。

## 研究挑战

- 可执行性与可验证性保障：破坏任一条，环境产出的就不是数据而是噪声。
- 全自动环境生成的质量控制——LLM 直接造环境的可靠性仍不过关，需逐组件自纠错与验证棘轮。
- 难度对准能力边界：自进化可行的关键是模型能为"自己解不出的题"写出可靠验证代码。
- 验证器被钻空子（reward hacking）：奖励作弊会随环境规模放大。
- 环境池与策略协同进化的非平稳性、多样性坍缩与成本膨胀。
- 合成环境与真实任务分布的对齐（sim-to-real gap）。

## 自研项目

- [CLUB-benchmark (LogicEvolve)](https://github.com/dujh22/CLUB-benchmark) — 元数据驱动的可验证任务合成平台（Sudoku/迷宫/Knights&Knaves/Zebra/代码推理等），任务生成器＋验证器的可编程环境雏形。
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
1. **执行验证共设计**：规模化合成任务须环境可执行、结果可验证、信息依赖可追踪，以必要状态变化而非预设轨迹定义成功。任务与动作皆代码化时，二值奖励即可免示教涌现；进步需隔离考试迁移。
   - [AVeG：可验证任务感知环境生成](../../updates/2026-12-31/#aveg) · 2026-12-31
   - [TraceCraft：可执行环境轨迹合成与验证](../../updates/2026-12-25/#tracecraft) · 2026-12-25
   - [LLScenes：智能体建模可编辑3D场景](../../updates/2026-12-23/#llscenes-3d) · 2026-12-23
   - [PRIME：可编程物理世界多轮强化学习](../../updates/2026-12-22/#prime) · 2026-12-22
   - [PhysAgentGym：物理定律自动验真](../../updates/2026-12-17/#physagentgym) · 2026-12-17
   - [OfficeRL：可验证任务合成训练](../../updates/2026-12-09/#officerl) · 2026-12-09
   - [RoboCodeVerse：仿真验证的关节资产代码化](../../updates/2026-12-08/#robocodeverse) · 2026-12-08
   - [ProgramGen：双向编程环境构造](../../updates/2026-12-04/#programgen) · 2026-12-04
   - [WebRelay：先规划后措辞的可验证任务合成](../../updates/2026-12-03/#webrelay) · 2026-12-03
   - [RoboUniverse-10K：真实视频生成万级环境](../../updates/2026-12-03/#robouniverse-10k) · 2026-12-03
   - [RoboEscape：可验证机器人密室生成](../../updates/2026-12-03/#roboescape) · 2026-12-03
   - [Loop2Scenic：闭环视觉反馈场景生成](../../updates/2026-12-03/#loop2scenic) · 2026-12-03
   - [CUAnything：语义契约式界面合成](../../updates/2026-12-03/#cuanything) · 2026-12-03
   - [RIFT：交互世界重建评测](../../updates/2026-12-02/#rift) · 2026-12-02
   - [StateForge：状态变化监督合成长程数据](../../updates/2026-12-01/#stateforge) · 2026-12-01
   - [SciGenesis：可执行科学世界构建](../../updates/2026-12-01/#scigenesis) · 2026-12-01
   - [可执行环境持续学习：执行验证式技能积累](../../updates/2026-12-01/#item-72) · 2026-12-01
   - [3DCodeFactory：实机验证式3D数据合成](../../updates/2026-11-26/#3dcodefactory-3d) · 2026-11-26
   - [RoboUniverse-10K：万级可验证具身环境](../../updates/2026-11-25/#robouniverse-10k) · 2026-11-25
   - [CrossEnv：跨环境可验证任务合成](../../updates/2026-11-19/#crossenv) · 2026-11-19
   - [ScenarioForge：资源锚定与执行验证](../../updates/2026-11-18/#scenarioforge) · 2026-11-18
   - [EmbedGym：虚拟硬件闭环调试](../../updates/2026-11-18/#embedgym) · 2026-11-18
   - [VAST：可验证漏洞场景编译](../../updates/2026-11-17/#vast) · 2026-11-17
   - [奖励驱动的对撞机物理挑战：强化学习推动科研智能体自我改进](../../updates/2026-11-14/#item-42) · 2026-11-14
   - [WildAWM：用合成“个人电脑”训练计算机使用智能体](../../updates/2026-11-08/#wildawm) · 2026-11-08
   - [Scientist World：面向 AI 科学家的可执行研究世界](../../updates/2026-11-08/#scientist-world-ai) · 2026-11-08
   - [ToolSpace：面向长程智能体的工具中心环境合成](../../updates/2026-11-05/#toolspace) · 2026-11-05
   - [LegoEnv：通过模块化重组实现智能体环境自演化](../../updates/2026-11-03/#legoenv) · 2026-11-03
   - [WorkRover：递归环境演化扩展长程协同智能体训练](../../updates/2026-10-30/#workrover) · 2026-10-30
   - [WorkFactory：将职业意图转化为可执行任务以规模化训练智能体](../../updates/2026-10-29/#workfactory) · 2026-10-29
2. **先探索后生成**：先执行 API、轨迹或工具图以识别真实依赖，再反向生成任务，比从文本意图直接出题更易获得长程接地交互。
   - [CodeWM-RL：验证器反馈训练可执行世界模型](../../updates/2026-12-30/#codewm-rl) · 2026-12-30
   - [Memphis：真实尝试播种仿真评测](../../updates/2026-11-28/#memphis) · 2026-11-28
   - [Firefly：先探索后出题的可验证工具调用数据合成](../../updates/2026-11-08/#firefly) · 2026-11-08
   - [ToolSpace：面向长程智能体的工具中心环境合成](../../updates/2026-11-05/#toolspace) · 2026-11-05
   - [Trajectory2Gym：面向工具智能体的决策接地交互合成](../../updates/2026-11-03/#trajectory2gym) · 2026-11-03
   - [Trajectory2Gym：面向工具使用智能体的决策驱动交互合成](../../updates/2026-10-29/#trajectory2gym) · 2026-10-29
3. **组件化环境重组**：将意图、规则、数据、服务与工具拆成可复用原子，通过重组扩展环境；跨载体迁移时用可标定几何接口解耦设备动作映射。
   - [Hypa：复用代码智能体脚手架驱动机器人](../../updates/2026-12-30/#hypa) · 2026-12-30
   - [RoMA：标定推理式零样本迁移](../../updates/2026-12-11/#roma) · 2026-12-11
   - [MIGAR：基元图智能体精炼](../../updates/2026-12-09/#migar) · 2026-12-09
   - [DayAfter：组合式网络靶场合成](../../updates/2026-12-08/#dayafter) · 2026-12-08
   - [CUAnything：语义契约式界面合成](../../updates/2026-12-03/#cuanything) · 2026-12-03
   - [OriGent：可执行硬件环境合成](../../updates/2026-12-01/#origent) · 2026-12-01
   - [LegoEnv：通过模块化重组实现智能体环境自演化](../../updates/2026-11-03/#legoenv) · 2026-11-03
   - [从手工到自进化：Agent 环境扩展五篇论文](../../updates/2026-10-30/#agent) · 2026-10-30
4. **闭环环境修复**：环境上线前用探测执行、质量锚点、对抗审计排查缺陷；按反事实影响排序修复，训练中异步修补验证器。沉淀的经验模板须带显式适用边界、子句级触发范围化更新，过期「已验证」抑制复核、静默致损。
   - [BenchSage：从自然语言请求构建可执行基准](../../updates/2026-12-26/#benchsage) · 2026-12-26
   - [局部漂移下记忆卡的选择性更新](../../updates/2026-12-25/#item-55) · 2026-12-25
   - [CSForge：自动构建可验证科研环境](../../updates/2026-12-23/#csforge) · 2026-12-23
   - [VibeArena：代码构建的自进化可执行世界](../../updates/2026-12-22/#vibearena) · 2026-12-22
   - [AuraWorld：智能体审修式世界演化](../../updates/2026-12-17/#auraworld) · 2026-12-17
   - [RSI-Audit：可执行反例式环境审计](../../updates/2026-12-15/#rsi-audit) · 2026-12-15
   - [PhysCoder：智能体发现重建算法](../../updates/2026-12-12/#physcoder) · 2026-12-12
   - [数字孪生验证驱动自进化](../../updates/2026-12-09/#item-108) · 2026-12-09
   - [RoboCodeVerse：仿真验证的关节资产代码化](../../updates/2026-12-08/#robocodeverse) · 2026-12-08
   - [USDCraft v2：物理类型化自改进建模](../../updates/2026-12-05/#usdcraft-v2) · 2026-12-05
   - [Harbor：门禁探针式环境合成](../../updates/2026-12-05/#harbor) · 2026-12-05
   - [Loop2Scenic：闭环视觉反馈场景生成](../../updates/2026-12-03/#loop2scenic) · 2026-12-03
   - [优势变化查询：按学习信号筛查错误](../../updates/2026-12-01/#item-175) · 2026-12-01
   - [EnvOpt：闭环环境优化](../../updates/2026-12-01/#envopt) · 2026-12-01
   - [EnRealWorld：智能体式4D世界构建](../../updates/2026-12-01/#enrealworld-4d) · 2026-12-01
   - [Counterfactual Debugging：因果定位迁移失效](../../updates/2026-11-30/#counterfactual-debugging) · 2026-11-30
   - [Online Environment Repair：在线修复验证环境](../../updates/2026-11-25/#online-environment-repair) · 2026-11-25
   - [Openhagen Worlds：校准式科学发现环境](../../updates/2026-11-20/#openhagen-worlds) · 2026-11-20
   - [Benchmark Factory：无标签质量锚点造基准](../../updates/2026-11-17/#benchmark-factory) · 2026-11-17
   - [WorkRover：递归环境演化扩展长程协同智能体训练](../../updates/2026-10-30/#workrover) · 2026-10-30
   - [Gym-Anything：用编程智能体规模化构建机器人仿真](../../updates/2026-10-30/#gym-anything) · 2026-10-30
   - [WorkFactory：将职业意图转化为可执行任务以规模化训练智能体](../../updates/2026-10-29/#workfactory) · 2026-10-29
5. **生成求解协同演化**：任务提出者、求解器、验证器、环境模型、脚手架及协作制度分工演化，以执行反馈更新任务分布与决策动力学；自训练无教师与参考解时，改进前先固定自设基线、以击败基线替代对答案，可防能力锁死与奖励退化；环境模型须按程序部件匹配来源不同的监督信号，并以对求解者的有用性而非预测精度筛选，生成者可模拟求解者动作兼任环境；已标注实例互换求解与评判角色可零成本派生对偶任务，联合训练优于单侧；须审计接口偏差与归因失真。
   - [CREST：无参考解的自进化优化环境](../../updates/2026-12-31/#crest) · 2026-12-31
   - [SWE-Flip：补丁测试角色互换派生测试任务](../../updates/2026-12-30/#swe-flip) · 2026-12-30
   - [CoEMA：技能环境双向共进化](../../updates/2026-12-30/#coema) · 2026-12-30
   - [CodeWM-RL：验证器反馈训练可执行世界模型](../../updates/2026-12-30/#codewm-rl) · 2026-12-30
   - [GEAR：环境对齐评分规则协同演化](../../updates/2026-12-26/#gear) · 2026-12-26
   - [WorldOPD：教师模拟世界的在策略蒸馏](../../updates/2026-12-22/#worldopd) · 2026-12-22
   - [Intellect-4：模型-脚手架联合后训练](../../updates/2026-12-22/#intellect-4) · 2026-12-22
   - [Code2Anything：世界模型与脚手架协同演化](../../updates/2026-12-22/#code2anything) · 2026-12-22
   - [AMMA：机制规则驱动集体搜索](../../updates/2026-12-19/#amma) · 2026-12-19
   - [AOE：动力学驱动的虚实协同演化](../../updates/2026-12-18/#aoe) · 2026-12-18
   - [DriveVerse：闭环驾驶世界模型](../../updates/2026-12-13/#driveverse) · 2026-12-13
   - [AgentOpt：智能体全栈递归优化](../../updates/2026-12-13/#agentopt) · 2026-12-13
   - [BadCoEvo：环境接口操纵植入后门](../../updates/2026-12-08/#badcoevo) · 2026-12-08
   - [EVA：虚实环境递归自我改进](../../updates/2026-12-02/#eva) · 2026-12-02
   - [Seed-Evolve-X：多策略演化任务合成](../../updates/2026-12-01/#seed-evolve-x) · 2026-12-01
   - [CUA-SEE：任务验证器协同演化](../../updates/2026-11-25/#cua-see) · 2026-11-25
   - [Search-RSI：能力前沿驱动搜索扩展](../../updates/2026-11-23/#search-rsi) · 2026-11-23
   - [PlayCraft：基于游玩经验的游戏迭代](../../updates/2026-11-20/#playcraft) · 2026-11-20
   - [Game2Player：环境玩家协同演化](../../updates/2026-11-20/#game2player) · 2026-11-20
   - [CUA-Master：开放世界双循环递归改进计算机使用智能体](../../updates/2026-11-04/#cua-master) · 2026-11-04
   - [ZEST-Search：零标签异构协同演化训练工具高效搜索智能体](../../updates/2026-10-30/#zest-search) · 2026-10-30
   - [The Trinity：能力驱动的多模态智能体递归自我改进](../../updates/2026-10-29/#the-trinity) · 2026-10-29
6. **学习信号驱动课程**：按技能覆盖、失败率和策略—专家差距选题；验证器反事实变异可确定性定位盲区，摆脱评判依赖；题池以任务描述符传播稀疏反馈，可解失败反例改作边界练习，停滞时刷新题池。
   - [CDUP：无环境轨迹学习的瓶颈上采样](../../updates/2026-12-25/#cdup) · 2026-12-25
   - [WitnessPlay：验证器反事实变异自博弈](../../updates/2026-12-22/#witnessplay) · 2026-12-22
   - [RTE：按模型弱点递归构建任务](../../updates/2026-12-22/#rte) · 2026-12-22
   - [Cirrus-Search：策略引导任务合成](../../updates/2026-12-18/#cirrus-search) · 2026-12-18
   - [Apriel Agent：可验证任务驱动后训练](../../updates/2026-12-18/#apriel-agent) · 2026-12-18
   - [VisualReasoningGym：自适应可验证题目生成](../../updates/2026-12-17/#visualreasoninggym) · 2026-12-17
   - [TraceGym：失败驱动环境合成](../../updates/2026-12-17/#tracegym) · 2026-12-17
   - [GIST：描述符泛化成功追踪](../../updates/2026-12-16/#gist) · 2026-12-16
   - [Evo-MAPF：性能差距引导场景演化](../../updates/2026-12-16/#evo-mapf) · 2026-12-16
   - [ArtRL：在线自适应任务重写](../../updates/2026-12-15/#artrl) · 2026-12-15
   - [ZGCM-1.5-27B：环境任务递归后训练](../../updates/2026-12-08/#zgcm-1-5-27b) · 2026-12-08
   - [RTE：学习者引导的递归任务构造](../../updates/2026-12-08/#rte) · 2026-12-08
   - [Prompt, Prove, Patch：反例驱动策略合成](../../updates/2026-12-08/#prompt-prove-patch) · 2026-12-08
   - [CASE：能力边界靶向课程生成](../../updates/2026-12-08/#case) · 2026-12-08
   - [BehaviorPilot：行为引导式工具数据合成](../../updates/2026-12-01/#behaviorpilot) · 2026-12-01
   - [SPG-Select：潜在画像引导任务选择](../../updates/2026-11-17/#spg-select) · 2026-11-17
   - [A-RSI：零数据多模态递归自我改进的自适应任务刷新](../../updates/2026-10-31/#a-rsi) · 2026-10-31
   - [EnvSched：面向高效 Rollout 的环境感知智能体强化学习调度](../../updates/2026-10-29/#envsched-rollout) · 2026-10-29
7. **自适应课程防退化**：自适应环境课程不保证优于简单起点，还可能导致参数膨胀、价值排序退化与表征坍缩；需用稳定学习器和统一预算对照。
   - [自适应课程下的强化学习训练稳定性](../../updates/2026-11-12/#item-209) · 2026-11-12
   - [四足机器人无监督环境设计与课程学习基准](../../updates/2026-10-30/#item-41) · 2026-10-30
8. **内在难度与过程**：长程任务应用必要工作量、结构耦合和最短交互深度等内在指标度量；代码审计还须控制缺陷结构并分析探索穷尽性，避免只看终态结果。
   - [CyberMaze：多主机CTF自动合成](../../updates/2026-12-17/#cybermaze-ctf) · 2026-12-17
   - [CyberPlayground：可控仓库漏洞评测](../../updates/2026-12-15/#cyberplayground) · 2026-12-15
   - [DayAfter：组合式网络靶场合成](../../updates/2026-12-08/#dayafter) · 2026-12-08
   - [RepoFactory：低成本代理指标驱动环境进化](../../updates/2026-11-27/#repofactory) · 2026-11-27
   - [BuggyMLE：可控注错扩展工程难度](../../updates/2026-11-20/#buggymle) · 2026-11-20
   - [RepoFactory：代码训练环境演化](../../updates/2026-11-18/#repofactory) · 2026-11-18
   - [终端长程任务的真实深度测量与合成](../../updates/2026-11-03/#item-30) · 2026-11-03
   - [Trajectory2Gym：面向工具使用智能体的决策驱动交互合成](../../updates/2026-10-29/#trajectory2gym) · 2026-10-29
9. **可控多样性缩放**：应分别控制世界结构、工具、任务和数据库多样性，以归因环境规模的泛化收益并规划预算；导航中扩展结构分布通常优于固定世界重复采样。
   - [MIGAR：基元图智能体精炼](../../updates/2026-12-09/#migar) · 2026-12-09
   - [LightNav-0.5：程序化世界扩展导航](../../updates/2026-12-04/#lightnav-0-5) · 2026-12-04
   - [可控环境合成揭示工具使用智能体缩放定律](../../updates/2026-10-29/#item-58) · 2026-10-29
10. **动态证据验证**：动态环境中应组合界面探索、代码检查、数据库状态与领域规则取证，并区分智能体失误、环境漂移和评分器错误；并发写入还需由事务锁与提交前安全门兜底。
    - [EnterpriseSim：并发事务可靠性评测](../../updates/2026-12-05/#enterprisesim) · 2026-12-05
    - [CUA-SEE：任务验证器协同演化](../../updates/2026-11-25/#cua-see) · 2026-11-25
    - [BenchMint：任务与评分联合构建](../../updates/2026-11-25/#benchmint) · 2026-11-25
    - [Gandalf：量规驱动的环境对齐验证](../../updates/2026-11-19/#gandalf) · 2026-11-19
    - [LiveGeo：持续演化地理世界中的智能体评测](../../updates/2026-11-14/#livegeo) · 2026-11-14
    - [SynthCorp：面向数据智能体的可定制基准生成平台](../../updates/2026-11-13/#synthcorp) · 2026-11-13
    - [Veritas：面向智能体任务的自动验证器生成框架](../../updates/2026-11-12/#veritas) · 2026-11-12
    - [VeriCUA：以智能体探索验证计算机操作智能体](../../updates/2026-10-30/#vericua) · 2026-10-30
    - [EnvOS：动态环境下计算机使用智能体的审计与证据评估](../../updates/2026-10-30/#envos) · 2026-10-30
11. **真实来源合成**：从真实轨迹、工作流、文件、扫描及科研会话与论文资产回溯合成，兼顾规模、真实性与分布外迁移；科研域忠实回放、以复现为奖励锚，产物代码化、按原始观测验证、可编辑。
    - [VisionCoder：把世界重建为可执行代码](../../updates/2027-01-02/#visioncoder) · 2027-01-02
    - [SciEnv-Paper：顶刊论文规模化合成可验证环境](../../updates/2026-12-29/#scienv-paper) · 2026-12-29
    - [Sci-Universe：轨迹回溯构建可验证科学环境](../../updates/2026-12-29/#sci-universe) · 2026-12-29
    - [LLScenes：智能体建模可编辑3D场景](../../updates/2026-12-23/#llscenes-3d) · 2026-12-23
    - [CSForge：自动构建可验证科研环境](../../updates/2026-12-23/#csforge) · 2026-12-23
    - [EES：手册驱动企业环境合成](../../updates/2026-12-17/#ees) · 2026-12-17
    - [Real2Worlds2Real：自建仿真反哺真机](../../updates/2026-12-12/#real2worlds2real) · 2026-12-12
    - [ProgramGen：双向编程环境构造](../../updates/2026-12-04/#programgen) · 2026-12-04
    - [RoboUniverse-10K：真实视频生成万级环境](../../updates/2026-12-03/#robouniverse-10k) · 2026-12-03
    - [TensorOrbit：十秒生成具身训练场](../../updates/2026-12-01/#tensororbit) · 2026-12-01
    - [Memphis：真实尝试播种仿真评测](../../updates/2026-11-28/#memphis) · 2026-11-28
    - [VADE：专业源可验证任务合成](../../updates/2026-11-25/#vade) · 2026-11-25
    - [RoboUniverse-10K：万级可验证具身环境](../../updates/2026-11-25/#robouniverse-10k) · 2026-11-25
    - [BenchMint：任务与评分联合构建](../../updates/2026-11-25/#benchmint) · 2026-11-25
    - [WildAWM：用合成“个人电脑”训练计算机使用智能体](../../updates/2026-11-08/#wildawm) · 2026-11-08
    - [Firefly：先探索后出题的可验证工具调用数据合成](../../updates/2026-11-08/#firefly) · 2026-11-08
    - [Agent-R²：基于真实来源数据合成扩展生产力智能体](../../updates/2026-11-08/#agent-r) · 2026-11-08
    - [ToolSpace：面向长程智能体的工具中心环境合成](../../updates/2026-11-05/#toolspace) · 2026-11-05
    - [WorkFactory：将职业意图转化为可执行任务以规模化训练智能体](../../updates/2026-10-29/#workfactory) · 2026-10-29
12. **状态化服务底座**：用确定性控制面调度容器或微虚拟机，统一管理隔离、持久化、分岔与回滚；状态、权限、奖励资格和任务版本须可追溯重建。
    - [Nacra：确定性智能体评测控制面](../../updates/2026-12-08/#nacra) · 2026-12-08
    - [γ-Scape：智能体中心具身世界](../../updates/2026-11-24/#scape) · 2026-11-24
    - [SiliconGym：跨工具链EDA强化学习环境](../../updates/2026-11-21/#silicongym-eda) · 2026-11-21
    - [CubeSandbox：状态化微虚拟机沙箱](../../updates/2026-11-18/#cubesandbox) · 2026-11-18
    - [WebHarbor：面向 GUI 智能体的真实网站环境套件](../../updates/2026-11-06/#webharbor-gui) · 2026-11-06
    - [RSIGym：面向递归自我改进的真实训练环境](../../updates/2026-11-05/#rsigym) · 2026-11-05
13. **可验证奖励闭环**：长程奖励应基于不可篡改、可离线复算的结果或事件证据，并归因到回合；目标探索与奖励实现解耦，执行奖励再经反事实实例复核；无真值时按校准置信度调度昂贵复核算力。
    - [S1bylSense：S1 作为计算投资者改进验证器](../../updates/2026-12-25/#s1bylsense-s1) · 2026-12-25
    - [CreSTAL：晶体材料强化编辑](../../updates/2026-12-12/#crestal) · 2026-12-12
    - [OfficeRL：可验证任务合成训练](../../updates/2026-12-09/#officerl) · 2026-12-09
    - [Harbor：门禁探针式环境合成](../../updates/2026-12-05/#harbor) · 2026-12-05
    - [Signed RL Environments：签名轨迹保障奖励完整性](../../updates/2026-12-01/#signed-rl-environments) · 2026-12-01
    - [CF Reward：反事实执行防奖励作弊](../../updates/2026-11-26/#cf-reward) · 2026-11-26
    - [多玩家社交游戏：可验证社会智能训练](../../updates/2026-11-25/#item-63) · 2026-11-25
    - [Habitats：开放式智能体目标演化](../../updates/2026-11-25/#habitats) · 2026-11-25
    - [WATERFALL：进化式奖励发现](../../updates/2026-11-19/#waterfall) · 2026-11-19
    - [奖励驱动的对撞机物理挑战：强化学习推动科研智能体自我改进](../../updates/2026-11-14/#item-42) · 2026-11-14
    - [WorkRover：递归环境演化扩展长程协同智能体训练](../../updates/2026-10-30/#workrover) · 2026-10-30
14. **持续状态评测**：静态终态或单项演示不足以评估适应性；应持久维护对象级状态，并用跨分支一致性、闭环重访和跨活动隐藏测试检验环境记忆与功能复用。
    - [3DSceneBench：功能型三维世界评测](../../updates/2026-12-19/#3dscenebench) · 2026-12-19
    - [JiT-World：对象框驱动即时世界](../../updates/2026-12-16/#jit-world) · 2026-12-16
    - [Seoul Drive Model：可编程真实交通世界](../../updates/2026-12-09/#seoul-drive-model) · 2026-12-09
    - [CohereWorld：双重奖励强化时空一致性](../../updates/2026-12-03/#cohereworld) · 2026-12-03
    - [γ-Scape：智能体中心具身世界](../../updates/2026-11-24/#scape) · 2026-11-24
    - [TuringSpace：交互验证码训练空间行动](../../updates/2026-11-21/#turingspace) · 2026-11-21
    - [WorldRuler：可配置规则世界建模](../../updates/2026-11-20/#worldruler) · 2026-11-20
    - [相对动态目标生成驾驶场景](../../updates/2026-11-20/#item-73) · 2026-11-20
    - [RoboFinals RL Envs：物理可信长程仿真](../../updates/2026-11-17/#robofinals-rl-envs) · 2026-11-17
    - [LiveGeo：持续演化地理世界中的智能体评测](../../updates/2026-11-14/#livegeo) · 2026-11-14
    - [TSSDA：自主构建时序 Text-to-SQL 基准的智能体](../../updates/2026-11-06/#tssda-text-to-sql) · 2026-11-06
    - [GameVerse：面向长时程交互式世界建模的分钟级游戏数据集](../../updates/2026-11-06/#gameverse) · 2026-11-06
    - [Gym-Anything-RT：视觉语言智能体实时交互评测基准](../../updates/2026-10-29/#gym-anything-rt) · 2026-10-29
15. **固定环境优化**：固定环境可裁剪无关功能或联合设计任务、验证器与可访问信息以低成本训练；环境适配经验与成熟代码脚手架因人类约定相通可跨环境乃至物理域复用，接口须暴露完备观测、隐藏特权信息；须保留搜索空间与奖励路径防预过滤泄露。
    - [Hypa：复用代码智能体脚手架驱动机器人](../../updates/2026-12-30/#hypa) · 2026-12-30
    - [MetaEnv：经验迁移构建智能体原生环境](../../updates/2026-12-25/#metaenv) · 2026-12-25
    - [DR Tulu 2：任务环境协同合成](../../updates/2026-12-03/#dr-tulu-2) · 2026-12-03
    - [Argus：栅格自博弈迁移实景驾驶](../../updates/2026-12-01/#argus) · 2026-12-01
    - [MobileGym-Lite：完整覆盖与功能裁剪](../../updates/2026-11-19/#mobilegym-lite) · 2026-11-19
    - [RISE：全图交互环境扩展](../../updates/2026-11-17/#rise) · 2026-11-17
    - [EnvOpt：自动优化智能体的固定环境](../../updates/2026-11-06/#envopt) · 2026-11-06
<!-- experience-seen: 2026-12-26/benchsage 2026-12-26/gear 2026-12-29/sci-universe 2026-12-29/scienv-paper 2026-12-30/codewm-rl 2026-12-30/coema 2026-12-30/hypa 2026-12-30/swe-flip 2026-12-31/aveg 2026-12-31/crest 2027-01-02/visioncoder -->
<!-- research-experience:end -->

## 相关工作

**代码 / 框架**
- [AgentGym](https://github.com/WooooDyy/AgentGym) — 跨多样环境进化 LLM 智能体的框架与环境套件
- [meta-agents-research-environments](https://github.com/facebookresearch/meta-agents-research-environments) — Meta 智能体研究环境平台
- [AgentEvolver](https://github.com/modelscope/AgentEvolver) — 阿里 ModelScope 自进化 Agent 系统，含任务/环境自主构造
- [R-Zero](https://github.com/Chengsong-Huang/R-Zero) — 零数据自进化：同一模型兼任出题者与求解者
- [Awesome-Self-Evolving-Agents](https://github.com/XMUDeepLIT/Awesome-Self-Evolving-Agents) — 含环境进化专题的自进化 Agent 合集

**论文**
- [EnvGen: Generating and Adapting Environments via LLMs for Training Embodied Agents](https://arxiv.org/abs/2403.12014) — LLM 按智能体弱项动态生成训练环境
- [OMNI-EPIC: Open-endedness via Models of human Notions of Interestingness with Environments Programmed in Code](https://arxiv.org/abs/2405.15568) — 代码化环境的开放式生成
- [Eurekaverse: Environment Curriculum Generation via LLM](https://arxiv.org/abs/2411.01775) — LLM 环境课程生成
- [Genie: Generative Interactive Environments](https://arxiv.org/abs/2402.15391) — 神经路线的可交互生成环境（世界模型）
- [Absolute Zero: Reinforced Self-play Reasoning with Zero Data](https://arxiv.org/abs/2505.03335) — 自博弈出题—求解闭环，任务分布随能力进化
- [CogEvol：迈向高效可靠的学习环境生成](https://huggingface.co/papers/2608.30968) — 交互式学习环境单次生成 + GRPO 训练，修复"视觉逼真但不可玩"的奖励作弊

**综述 / 报道**
- [Agentic Environment Engineering：智能体环境工程综述](https://mp.weixin.qq.com/s/FAqFpQw6MZoM9iph9Fu_4w) — 以环境生命周期为主线，提出智能体—环境共同进化闭环与 Environment-as-a-Service
- [从手工构建到自进化：Agent 环境扩展五篇论文（RLVE / AgentScaler / AWM / EvoEnv / EnvHarness）](https://mp.weixin.qq.com/s/zEge9AxeQXJFxjmYOD74FA) — 统一形式化框架下的环境扩展演进线：人工构建 → 自动合成 → 自纠错生成 → 协同进化 → 存量改装
