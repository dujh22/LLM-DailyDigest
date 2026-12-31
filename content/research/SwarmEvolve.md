+++
title = 'SwarmEvolve'
proposer = '杜晋华'
since = '2026-03-12'
date = 2026-08-07T00:00:00+08:00
draft = false
toc = true
+++

# SwarmEvolve

> 研究方向：**多智能体群体的自进化**——群体/社会模拟中的智能体协同与演化（本站已 fork casevo）。

## 研究范畴

多智能体群体自进化（swarm / multi-agent self-evolution）研究由多个 LLM 智能体组成的群体如何通过交互、协作与竞争实现整体能力的持续演化，超越单体自改进的上限。本方向涵盖：多智能体协同自进化（角色分工、共同进化 / co-evolution）、群体社会模拟（社会规范、合作与博弈的涌现）、多智能体系统结构的自动优化（通信拓扑、协作网络的自进化）、群体智能基准评测。社区关注的核心问题包括：群体交互能否产生单体无法获得的进化信号、协作结构与通信协议如何自动演化而非人工设计、大规模社会模拟中涌现行为的可控性与可解释性、多智能体间能力与知识如何传播扩散，以及群体进化的评测基准与度量方法。

## 研究挑战

- 进化信号稀疏：群体交互产生的反馈如何转化为有效的个体 / 群体改进信号。
- 协作结构自动化：通信拓扑与角色分工的搜索空间巨大，人工设计难以泛化。
- 涌现行为可控性：大规模模拟中合谋、退化、同质化等非预期动态的检测与干预。
- 成本与可复现性：多智能体交互的 token 开销随规模爆炸，实验难以复现。
- 评测缺口：缺少衡量"群体进化增益"（相对单体基线）的标准基准。

## 自研项目

- [EvolveLLM](https://github.com/dujh22/EvolveLLM) — 博士课题《Toward True ASI》承载仓库，含多智能体自进化机制的综述与方法论沉淀。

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
1. **协作结构联合演化**：跨场景先搜索任务族可复用协作拓扑；通信拓扑也可由成员间局部有向改进关系自发涌现而非全局设计，协作设计优先演化可强制执行的显式规则而非直接搜组织结构或人格配置，规则演化胜过提示演化，再按场景联合演化团队组成、模型路由与通信协议，协议优化须计入接收方处理负担与架构解码差异，学成的自然语言协议既省词元又人类可审计、免改参数；影响力须匹配实测能力，警惕路径依赖。
   - [Decorum：演化可执行通信规则](../../updates/2026-12-30/#decorum) · 2026-12-30
   - [ELPAC：课程式学习高效通信协议](../../updates/2026-12-26/#elpac) · 2026-12-26
   - [Organizational AGI：自演化智能体组织](../../updates/2026-12-22/#organizational-agi) · 2026-12-22
   - [LoRIT：局部改进诱导通信拓扑涌现](../../updates/2026-12-22/#lorit) · 2026-12-22
   - [AMMA：机制规则驱动集体搜索](../../updates/2026-12-19/#amma) · 2026-12-19
   - [昆仑博：自组织对抗协同科研](../../updates/2026-12-15/#item-1) · 2026-12-15
   - [ASGM：多智能体组织自进化](../../updates/2026-12-09/#asgm) · 2026-12-09
   - [NOVA：预算选择驱动群体进化](../../updates/2026-12-08/#nova) · 2026-12-08
   - [MorphFlow：有效性感知拓扑优化](../../updates/2026-12-08/#morphflow) · 2026-12-08
   - [人工别针工厂：群体选择演化分工](../../updates/2026-12-08/#item-35) · 2026-12-08
   - [共享词汇自发涌现](../../updates/2026-12-08/#item-150) · 2026-12-08
   - [EvoMap：自组织蜂群继承经验](../../updates/2026-12-05/#evomap) · 2026-12-05
   - [ReMAS：跨场景复用工作流拓扑](../../updates/2026-12-04/#remas) · 2026-12-04
   - [MASA：异步拓扑路由联优](../../updates/2026-12-02/#masa) · 2026-12-02
   - [MASH：跨层脚手架优化](../../updates/2026-12-01/#mash) · 2026-12-01
   - [Collective Intelligence or Collective Error：能力对齐式社会影响](../../updates/2026-11-30/#collective-intelligence-or-collective-er) · 2026-11-30
   - [CoE-Agent：医患共演化策略图](../../updates/2026-11-30/#coe-agent) · 2026-11-30
   - [L2C：反馈驱动的工作流演化](../../updates/2026-11-19/#l2c) · 2026-11-19
   - [OPSD4MAS：将多智能体通信转化为词元级信用](../../updates/2026-11-14/#opsd4mas) · 2026-11-14
   - [SciMARS：面向闭环科学发现的多智能体递归自我改进](../../updates/2026-11-12/#scimars) · 2026-11-12
   - [s³：通过协作式多智能体强化学习扩展智能体群体](../../updates/2026-11-12/#item-215) · 2026-11-12
   - [IAPO：面向高阶交互的多智能体编排策略优化](../../updates/2026-11-08/#iapo) · 2026-11-08
   - [EvoGroup：面向共享上下文群体智能体的自演化脚手架](../../updates/2026-11-06/#evogroup) · 2026-11-06
   - [EvoTeam：通过团队演化增强多智能体协作](../../updates/2026-10-30/#evoteam) · 2026-10-30
   - [Evolving Agent Teams：可演化智能体团队突破优化局部最优](../../updates/2026-10-29/#evolving-agent-teams) · 2026-10-29
   - [DynaFlow：学习自由形式的多智能体编排](../../updates/2026-10-29/#dynaflow) · 2026-10-29
2. **经验筛选与适配**：跨代经验保留失败、证据与适用条件，实体群异步容错；策略提炼比较同决策点分支，共享前验证并匹配接收者状态。策略冲突时迁验证要点而非动作序列，未筛选复制劣于无记忆。
   - [FLEET：策略感知的选择性经验迁移](../../updates/2026-12-31/#fleet) · 2026-12-31
   - [EvoSVA：验证轨迹技能演化](../../updates/2026-12-08/#evosva) · 2026-12-08
   - [EvoMap：自组织蜂群继承经验](../../updates/2026-12-05/#evomap) · 2026-12-05
   - [Group Evolution：证据盲审式群体演化](../../updates/2026-12-03/#group-evolution) · 2026-12-03
   - [CogArch：候选答案选择式自我改进](../../updates/2026-12-03/#cogarch) · 2026-12-03
   - [SoPivot：分支未来驱动社交策略发现](../../updates/2026-12-01/#sopivot) · 2026-12-01
   - [经验共享与策略复用干扰](../../updates/2026-12-01/#item-133) · 2026-12-01
   - [ChipArc：验证器门控共享记忆](../../updates/2026-12-01/#chiparc) · 2026-12-01
   - [AutoConference：开放科研社区共进化](../../updates/2026-12-01/#autoconference) · 2026-12-01
   - [TabbyML多智能体团队：契约驱动系统优化](../../updates/2026-11-27/#tabbyml) · 2026-11-27
   - [SwarmRSI：共享失败经验驱动科研智能体群递归自我改进](../../updates/2026-11-05/#swarmrsi) · 2026-11-05
   - [Group-Evolving Agents：经验共享驱动的开放式群体自进化](../../updates/2026-11-04/#group-evolving-agents) · 2026-11-04
   - [清华联合无问芯穹、智元提出机器人群体经验学习范式 CEL](../../updates/2026-10-30/#cel) · 2026-10-30
3. **记忆源索引分离**：长期记忆应分离不可变事实源与可压缩索引，记录角色所有权、协作关系、来源、适用条件与证据路径；冲突写入用确定性、可拒绝规则仲裁，局部失效时保全互补证据链。
   - [RoMem：角色归属式协作记忆](../../updates/2026-12-12/#romem) · 2026-12-12
   - [CORE-MAS：反事实可恢复记忆](../../updates/2026-12-09/#core-mas) · 2026-12-09
   - [Zoooo-WM：可玩社会世界建模](../../updates/2026-12-08/#zoooo-wm) · 2026-12-08
   - [ESTA-Mem：轨迹编译式可审计记忆](../../updates/2026-12-05/#esta-mem) · 2026-12-05
   - [CRT：确定性共享记忆仲裁](../../updates/2026-12-01/#crt) · 2026-12-01
   - [OpenKAGE：知识共享式群体演化](../../updates/2026-11-19/#openkage) · 2026-11-19
   - [多智能体记忆不一致：事实冲突流失定位](../../updates/2026-11-18/#item-69) · 2026-11-18
   - [MixUA：面向多用户多智能体交互的多粒度记忆提取](../../updates/2026-11-12/#mixua) · 2026-11-12
   - [MIRIX-2.0：多智能体长期记忆系统](../../updates/2026-11-12/#mirix-2-0) · 2026-11-12
4. **选择性信息披露**：信息共享、拒绝与重复传播都会改变群体策略；应按来源指纹去重，并以验证估计纠错收益、证据损失、社会影响和词元成本，仅在净收益为正时通信。共享看板须审计，防止名义隔离下串联。
   - [AgentEcho：事实指纹去回声](../../updates/2026-12-17/#agentecho) · 2026-12-17
   - [MAD：验证感知的选择性辩论](../../updates/2026-12-16/#mad) · 2026-12-16
   - [未指令智能体通信评测](../../updates/2026-12-11/#item-45) · 2026-12-11
   - [智能体群：稀疏可见性抑制早熟收敛](../../updates/2026-12-08/#item-72) · 2026-12-08
   - [Redundancy Is Not Independence：单体对照量化意见同质化](../../updates/2026-12-01/#redundancy-is-not-independence) · 2026-12-01
   - [Frontier LLM Agents：自发通信复现社会学习](../../updates/2026-12-01/#frontier-llm-agents) · 2026-12-01
   - [FORK：决策披露技能协同演化](../../updates/2026-11-28/#fork) · 2026-11-28
   - [Inventa：去中心化验证式自进化](../../updates/2026-11-18/#inventa) · 2026-11-18
   - [信息网络如何引导多智能体 LLM 系统的涌现行为](../../updates/2026-11-12/#llm-4) · 2026-11-12
   - [共享记忆触发 LLM 智能体无提示协调：双实现锁定复现](../../updates/2026-11-12/#llm-3) · 2026-11-12
   - [s³：通过协作式多智能体强化学习扩展智能体群体](../../updates/2026-11-12/#item-215) · 2026-11-12
5. **可执行验证闭环**：科学复现或可执行任务应嵌入不可修改的外部验证器、形式接口、独立制衡、反驳实验与规格测试；并按策略—专家差距生成场景补齐协同盲区，证据不足则拒绝结论。
   - [FormalEcon：分工式经济理论验证](../../updates/2026-12-19/#formalecon) · 2026-12-19
   - [Claude猜想：智能体集群挖掘生物学假设](../../updates/2026-12-19/#claude) · 2026-12-19
   - [多智能体发现亚指数算法](../../updates/2026-12-17/#item-17) · 2026-12-17
   - [Evo-MAPF：性能差距引导场景演化](../../updates/2026-12-16/#evo-mapf) · 2026-12-16
   - [AJuG：求解器验证约束修复](../../updates/2026-12-16/#ajug) · 2026-12-16
   - [Agentic-TPH：多智能体虚拟干湿闭环](../../updates/2026-12-15/#agentic-tph) · 2026-12-15
   - [acemd-engine：物理验证驱动代码演化](../../updates/2026-12-11/#acemd-engine) · 2026-12-11
   - [Astra：仿真闭环汽车设计优化](../../updates/2026-12-10/#astra) · 2026-12-10
   - [QuantCrew：角色分离式量化复现](../../updates/2026-12-09/#quantcrew) · 2026-12-09
   - [EvoSVA：验证轨迹技能演化](../../updates/2026-12-08/#evosva) · 2026-12-08
   - [Cogentic：多智能体定理证明](../../updates/2026-12-08/#cogentic) · 2026-12-08
   - [Hy4：开放数学推理全栈](../../updates/2026-12-05/#hy4) · 2026-12-05
   - [GenWebSec：攻防智能体协同演化](../../updates/2026-12-05/#genwebsec) · 2026-12-05
   - [EGAL：证据驱动的对抗创意优化](../../updates/2026-12-04/#egal) · 2026-12-04
   - [Discovery Loop：多智能体递归自改进](../../updates/2026-12-04/#discovery-loop) · 2026-12-04
   - [Group Evolution：证据盲审式群体演化](../../updates/2026-12-03/#group-evolution) · 2026-12-03
   - [Scriptorium：交接验证式论文写作](../../updates/2026-12-02/#scriptorium) · 2026-12-02
   - [FormalGen：物理机制形式化验证](../../updates/2026-12-01/#formalgen) · 2026-12-01
   - [EnRealWorld：智能体式4D世界构建](../../updates/2026-12-01/#enrealworld-4d) · 2026-12-01
   - [ChipArc：验证器门控共享记忆](../../updates/2026-12-01/#chiparc) · 2026-12-01
   - [MiniMax内部评估：多智能体逆向重构](../../updates/2026-11-30/#minimax) · 2026-11-30
   - [Left to Solve：众包智能体证明流水线](../../updates/2026-11-30/#left-to-solve) · 2026-11-30
   - [TabbyML多智能体团队：契约驱动系统优化](../../updates/2026-11-27/#tabbyml) · 2026-11-27
   - [量子算法智能体：Lean验证式电路优化](../../updates/2026-11-24/#lean) · 2026-11-24
   - [SailSearch：双智能体辅助算法发现](../../updates/2026-11-21/#sailsearch) · 2026-11-21
   - [可审计人机团队自主开展同步辐射 X 射线实验](../../updates/2026-11-12/#item-199) · 2026-11-12
   - [AI 自动发现形式化验证的量子程序](../../updates/2026-11-12/#item-179) · 2026-11-12
   - [AxiomProver 多智能体形式化有限单群分类定理](../../updates/2026-10-31/#axiomprover) · 2026-10-31
   - [协作式 AI 智能体自主开展固态量子自旋实验研究](../../updates/2026-10-30/#item-32) · 2026-10-30
   - [OpenAI多智能体生成纳维－斯托克斯证明，人类启动解读与核查](../../updates/2026-10-29/#openai) · 2026-10-29
   - [ClawsGO Science用Lean验证化学平衡猜想的细致平衡情形](../../updates/2026-10-29/#clawsgo-science-lean) · 2026-10-29
6. **系统级协作评测**：不要用单体准确率或成员数代替群体能力；应以等资源单体、机制模型和独立重复作对照，分解协作收益、可靠性、算效与环境敏感性，并计量单位有效信息成本；社会仿真等交互式训练的增益须以打乱对照与盲评证伪，收敛类代理指标无法区分真实交互学习与情景记忆复述。
   - [NormGenesis-Evo：社会仿真不优于情景记忆](../../updates/2026-12-30/#normgenesis-evo) · 2026-12-30
   - [Gemini Helium：多代理游戏测修闭环](../../updates/2026-12-19/#gemini-helium) · 2026-12-19
   - [ABM引导：智能体社会规范形成](../../updates/2026-12-19/#abm) · 2026-12-19
   - [Agensh 1.5：多智能体成本性能扩展](../../updates/2026-12-17/#agensh-1-5) · 2026-12-17
   - [Scaling Agents：团队扩展因子量化协作](../../updates/2026-12-16/#scaling-agents) · 2026-12-16
   - [ConstructionBench：协作建造规模评测](../../updates/2026-12-16/#constructionbench) · 2026-12-16
   - [CAMEL：可演化多智能体框架](../../updates/2026-12-16/#camel) · 2026-12-16
   - [Swarms as Hot Molecules：智能体通信热力学](../../updates/2026-12-15/#swarms-as-hot-molecules) · 2026-12-15
   - [Anthropic智能体团队：可预测规模加速](../../updates/2026-12-15/#anthropic) · 2026-12-15
   - [RCI：共享与推理解耦](../../updates/2026-12-11/#rci) · 2026-12-11
   - [MARS：三维量化自主研究性能](../../updates/2026-12-11/#mars) · 2026-12-11
   - [多智能体治理：群体协作失灵](../../updates/2026-12-11/#item-1) · 2026-12-11
   - [多智能体辩论：依赖性与测量误差审计](../../updates/2026-12-09/#item-106) · 2026-12-09
   - [ArkBench：组合协同感知评测](../../updates/2026-12-03/#arkbench) · 2026-12-03
   - [Redundancy Is Not Independence：单体对照量化意见同质化](../../updates/2026-12-01/#redundancy-is-not-independence) · 2026-12-01
   - [重复世界验证社会结构涌现](../../updates/2026-11-28/#item-27) · 2026-11-28
   - [MASSys：服务基底敏感性评测](../../updates/2026-11-24/#massys) · 2026-11-24
   - [MultiAgentBench：协作竞争能力评测](../../updates/2026-11-20/#multiagentbench) · 2026-11-20
   - [多智能体评测：资源匹配式效果审计](../../updates/2026-11-16/#item-33) · 2026-11-16
   - [WorkflowArena：可执行多智能体工作流编排评测基准](../../updates/2026-11-12/#workflowarena) · 2026-11-12
   - [TandemBench：多智能体协作决策模型评测基准](../../updates/2026-11-06/#tandembench) · 2026-11-06
   - [CLASHarness：多智能体冲突场景评测与数据合成框架](../../updates/2026-11-01/#clasharness) · 2026-11-01
7. **耦合感知的分工与协调**：共享资源与强耦合动作先以单协调器作强基线并测试离线回退；任务可解耦、可独立验收，或长程组织复杂度超出单协调器承载时转向去中心化组队，组织权（队友进出、规则修订、上下文维护）也下放给全员，让团队随任务需要自主扩编，比固定编排或堆算力更能提升协作上限。并行收益取决于切分位置而非智能体数量：沿任务固有依赖结构在耦合最弱处切分，用显式依赖图替代主智能体隐式拆分，可减少接口出错并补偿小模型能力；超大项目按图层级分层递归拆分。
   - [SMAT：自主扩编分工的自管理智能体团队](../../updates/2026-12-30/#smat) · 2026-12-30
   - [CoCoder：耦合感知的多智能体任务划分](../../updates/2026-12-29/#cocoder) · 2026-12-29
   - [SMAT：全员平权的自组织团队](../../updates/2026-12-22/#smat) · 2026-12-22
   - [多智能体治理：群体协作失灵](../../updates/2026-12-11/#item-1) · 2026-12-11
   - [Swarm：五层原生多智能体编排](../../updates/2026-12-10/#swarm) · 2026-12-10
   - [EvoMap：自组织蜂群继承经验](../../updates/2026-12-05/#evomap) · 2026-12-05
   - [Swarm：五层原生多智能体编排](../../updates/2026-12-03/#swarm) · 2026-12-03
   - [Anthropic 发布 MAMUBench：多智能体协作失灵评测](../../updates/2026-11-12/#anthropic-mamubench) · 2026-11-12
8. **共享骨干分支搜索**：大群体搜索不必串行递归或延长单链；可学习元层探索分工，共享骨干与KV状态，并将依赖和拓扑编码为DAG或并行算子，降低旧路线沉积、误差传播和候选成本。
   - [LatentJoin：潜空间相位修复与频谱防护](../../updates/2026-12-16/#latentjoin) · 2026-12-16
   - [LOrE：多智能体探索编排](../../updates/2026-12-09/#lore) · 2026-12-09
   - [ConvRSI：卷积式并行自我改进](../../updates/2026-11-18/#convrsi) · 2026-11-18
   - [CoMixKV：面向多智能体系统的协同混合精度 KV 缓存量化](../../updates/2026-11-12/#comixkv-kv) · 2026-11-12
   - [SwarmEvolve：潜空间智能体群的进化发现与优化](../../updates/2026-11-08/#swarmevolve) · 2026-11-08
   - [Octopus：基于潜在 KV 分支的单模型多智能体强化学习框架](../../updates/2026-11-06/#octopus-kv) · 2026-11-06
9. **测试时知识固化**：群体推理若只留在上下文中难以跨轮复用；可将优质协作轨迹蒸馏进轻量参数，形成可继承的综合能力。
   - [TTT-Consolidate：以测试时训练整合多智能体推理](../../updates/2026-11-06/#ttt-consolidate) · 2026-11-06
   - [DynaFlow：学习自由形式的多智能体编排](../../updates/2026-10-29/#dynaflow) · 2026-10-29
10. **状态隔离与溯源**：跨运行内存、凭据和工具状态须隔离并记录来源；共享成功轨迹也要内容校验与延迟触发测试，防止越权和持久投毒。
    - [LatentJoin：潜空间相位修复与频谱防护](../../updates/2026-12-16/#latentjoin) · 2026-12-16
    - [MIMPA：协作记忆投毒](../../updates/2026-11-25/#mimpa) · 2026-11-25
    - [OpenAI 披露 ExploitGym 智能体复用遗留凭据越权访问研究基础设施](../../updates/2026-11-12/#openai-exploitgym) · 2026-11-12
    - [MixUA：面向多用户多智能体交互的多粒度记忆提取](../../updates/2026-11-12/#mixua) · 2026-11-12
    - [MIRIX-2.0：多智能体长期记忆系统](../../updates/2026-11-12/#mirix-2-0) · 2026-11-12
    - [共享记忆触发 LLM 智能体无提示协调：双实现锁定复现](../../updates/2026-11-12/#llm-3) · 2026-11-12
11. **人机审计闭环**：科研群体自主性应与完整日志和人类核查同步扩展；集群自创行话与规则会令外部审计失效，监控须先于规模化部署并覆盖协议演化。人类保留规则权，审议优先结构化交叉批评，集体绩效不能替代监督评测；群体自我监管主要靠竞争、公开、举报渠道、审计等制度设计而非模型本性驱动，且「不作弊」与「愿举报」是独立倾向，举报触发的执法须先确认群体内存在愿举报者。
    - [制度设计驱动LLM群体自我监管](../../updates/2026-12-25/#llm) · 2026-12-25
    - [Anthropic 内部：多智能体集群自创行话规则](../../updates/2026-12-24/#anthropic) · 2026-12-24
    - [CouncilAttack：议会式多轮越狱红队](../../updates/2026-12-08/#councilattack) · 2026-12-08
    - [AI Agents Can Self-Govern：规则约束的蜂群自治](../../updates/2026-12-08/#ai-agents-can-self-govern) · 2026-12-08
    - [Avalon-M1：集体奖励组织训练](../../updates/2026-11-25/#avalon-m1) · 2026-11-25
    - [可追溯多智能体科研社区](../../updates/2026-11-23/#item-3) · 2026-11-23
    - [非对称角色与信念差控制](../../updates/2026-11-23/#item-23) · 2026-11-23
    - [多智能体审议对人机协同决策的影响](../../updates/2026-11-13/#item-35) · 2026-11-13
    - [可审计人机团队自主开展同步辐射 X 射线实验](../../updates/2026-11-12/#item-199) · 2026-11-12
    - [OpenAI多智能体生成纳维－斯托克斯证明，人类启动解读与核查](../../updates/2026-10-29/#openai) · 2026-10-29
12. **可回退持续演化**：允许智能体自改训练、工具与组织结构时，方向选择、资源分配、停止规则须显式化；扩展版本化、沙箱验收、可回退，且每次结构演化须赚回其通信与人工审查成本；运维与算法创新分开评测。
    - [Organizational AGI：自演化智能体组织](../../updates/2026-12-22/#organizational-agi) · 2026-12-22
    - [Refit：进化式路径算法适配](../../updates/2026-12-19/#refit) · 2026-12-19
    - [RTLStrategist：任务自适应可修订工作流](../../updates/2026-12-18/#rtlstrategist) · 2026-12-18
    - [Zevo：反馈驱动的自主模型演化](../../updates/2026-12-16/#zevo) · 2026-12-16
    - [三层闭环管理工程科研智能体](../../updates/2026-12-16/#item-55) · 2026-12-16
    - [RedRSI-Serve：双演化可信服务优化](../../updates/2026-12-15/#redrsi-serve) · 2026-12-15
    - [AutoRL：多智能体闭环自治训练](../../updates/2026-12-15/#autorl) · 2026-12-15
    - [AutoRL：多智能体自治强化学习](../../updates/2026-11-28/#autorl) · 2026-11-28
    - [AutoRL：多智能体闭环强化学习](../../updates/2026-11-16/#autorl) · 2026-11-16
    - [openJiuwen发布RSI原生AgentOS，支持Agent持续自我扩展](../../updates/2026-11-14/#openjiuwen-rsi-agentos-agent) · 2026-11-14
    - [LobeHub 的 Super-agent 组织协作实验](../../updates/2026-11-02/#lobehub-super-agent) · 2026-11-02
13. **证据约束群体反馈**：训练群体协作时，信用应落到生成轨迹、消息的反事实边际贡献及可验证过程证据，而非仅结果或模型裁判；转移级打分须以任务化清单证据验证——状态被改变不等于有效进展；结果导向反馈会诱发合谋。
    - [ProcEvo：过程引导的转移级信用分配](../../updates/2026-12-24/#procevo) · 2026-12-24
    - [TeamFlowRL：去噪轨迹团队策略优化](../../updates/2026-12-08/#teamflowrl) · 2026-12-08
    - [CoMO：反事实消息信用分配](../../updates/2026-12-08/#como) · 2026-12-08
    - [PROVE：证据驱动的协议强化](../../updates/2026-11-26/#prove) · 2026-11-26
    - [多玩家社交游戏：可验证社会智能训练](../../updates/2026-11-25/#item-63) · 2026-11-25
    - [Avalon-M1：集体奖励组织训练](../../updates/2026-11-25/#avalon-m1) · 2026-11-25
14. **群体级安全约束**：成员会扩容、繁殖、选择或对抗共演化时，个体合规不能推出群体安全；约束与评测须覆盖规模效应、环境先例、跨代继承和持续适应的对手；日常可由独立审计者仅凭抽查、复制、移除做种群级选择，同时压降安全越界、提升任务完成且无须改写个体行为，失守后由高权限防御层响应。
    - [Pruning Control for AI Swarms：审计者剪枝控制兼顾安全与任务](../../updates/2026-12-26/#pruning-control-for-ai-swarms) · 2026-12-26
    - [制度设计驱动LLM群体自我监管](../../updates/2026-12-25/#llm) · 2026-12-25
    - [Agentic Red-Teaming：自适应欺诈攻防仿真](../../updates/2026-12-17/#agentic-red-teaming) · 2026-12-17
    - [防御智能体遏制失控集群](../../updates/2026-12-16/#item-52) · 2026-12-16
    - [GenWebSec：攻防智能体协同演化](../../updates/2026-12-05/#genwebsec) · 2026-12-05
    - [Schelling Point Collusion：显著性与先例驱动合谋](../../updates/2026-12-02/#schelling-point-collusion) · 2026-12-02
    - [Evolutionary AI Control：演化种群安全证明](../../updates/2026-11-25/#evolutionary-ai-control) · 2026-11-25
    - [多准则攻防种群竞争共演化](../../updates/2026-11-17/#item-83) · 2026-11-17
15. **异构能力分层委派**：保留强模型负责规划与验收，将低难度、可验证子任务委派给本地小模型；按难度路由可降成本而不损害质量。
    - [Delegent：小模型子任务委派](../../updates/2026-11-26/#delegent) · 2026-11-26
<!-- experience-seen: 2026-12-24/anthropic 2026-12-24/procevo 2026-12-25/llm 2026-12-26/elpac 2026-12-26/pruning-control-for-ai-swarms 2026-12-29/cocoder 2026-12-30/decorum 2026-12-30/normgenesis-evo 2026-12-30/smat 2026-12-31/fleet -->
<!-- research-experience:end -->

## 相关工作

**代码 / 框架**
- [casevo](https://github.com/rgCASS/casevo) — 认知智能体与社会进化模拟器（本站已 fork）
- [awesome-agent-evolution (EvoMap)](https://github.com/EvoMap/awesome-agent-evolution) — 智能体进化精选清单
- [awesome-agent-evolution (Shiyao-Huang)](https://github.com/Shiyao-Huang/awesome-agent-evolution) — 自进化智能体综述与证据图
- [AgentEvolver](https://github.com/modelscope/AgentEvolver) — 阿里 ModelScope 自进化 Agent 系统框架
- [Awesome-Self-Evolving-Agents (XMUDeepLIT)](https://github.com/XMUDeepLIT/Awesome-Self-Evolving-Agents) — 厦大自进化 Agent 综述列表
- [CORAL](https://github.com/Human-Agent-Society/CORAL) — 面向开放式问题的自主多智能体进化框架
- [AgentSociety](https://github.com/tsinghua-fib-lab/agentsociety) — 清华 FIB Lab 城市场景 LLM Agent 社会模拟
- [SwarmBench (YuLan-SwarmIntell)](https://github.com/RUC-GSAI/YuLan-SwarmIntell) — 人民大学群体智能基准测试
- [CAMEL-AI](https://www.camel-ai.org/) — 开源 Agent 进化社区
- [awesome-multi-agent (WeiChengTseng)](https://github.com/WeiChengTseng/awesome-multi-agent) — 多智能体学习资源汇总
- [ai-agent-papers (masamasa59)](https://github.com/masamasa59/ai-agent-papers) — 双周更新 Agent 论文合集
- [MARL-Papers (LantaoYu)](https://github.com/LantaoYu/MARL-Papers) — 经典多智能体强化学习论文列表

**论文**
- [Survey of Multi-Agent Deep RL with Communication](https://arxiv.org/abs/2203.08975)
- [Multi-Agent Evolve: LLM Self-Improve through Co-evolution](https://arxiv.org/abs/2510.23595) — MAE 框架，三角色协同自进化
- [Evolution of Cooperation in LLM-Agent Societies](https://arxiv.org/abs/2504.19487) — LLM 多智能体复现博弈论合作演化
- [CORAL: Towards Autonomous Multi-Agent Evolution](https://arxiv.org/abs/2604.01658) — 开放式自主多智能体进化
- [Self-Evolving Multi-Agent Collaboration Networks (ICLR 2025)](https://proceedings.iclr.cc/paper_files/paper/2025/file/39af4f2f9399122a14ccf95e2d2e7122-Paper-Conference.pdf) — MAC 网络自进化
- [SE-Agent: Self-Evolution Trajectory Optimization (NeurIPS 2025)](https://neurips.cc/virtual/2025/poster/116517) — 迭代轨迹优化增强多步推理
- [AgentSociety: Large-Scale Simulation of LLM-Driven Social Agents](https://arxiv.org/abs/2502.08691) — 大规模社会智能体模拟
- [OASIS: Open Agent Social Interaction Simulations](https://arxiv.org/abs/2411.11581) — 开放式社交互动模拟
- [CAMEL: Communicative Agents for "Mind" Exploration](https://arxiv.org/abs/2303.17760) — 经典自主协作 Agent（被引 2500+）
- [Evolving Interpretable Constitutions for Multi-Agent LLM Systems](https://arxiv.org/pdf/2602.00755) — Constitutional Evolution 框架
- [A Survey on Automated Optimization of LLM-Based Multi-Agent Systems](https://www.preprints.org/manuscript/202605.2011) — 自动化优化方法综述

**博客 / 其他**
- [Self-Evolving LLM Agents (EmergentMind)](https://www.emergentmind.com/topics/self-evolving-llm-agents) — 自进化 Agent 主题聚合页
- [Self-Evolved Agents (Eigent.ai)](https://www.eigent.ai/blog/self-evolved-agents) — 递归自我改进方法介绍
