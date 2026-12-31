+++
title = 'EvolveLRM'
proposer = '杜晋华'
since = '2026-01-09'
date = 2026-08-07T00:00:00+08:00
draft = false
toc = true
+++

# EvolveLRM

> 研究方向：**大推理模型（LRM）的自我进化**——通过 RL / 自我博弈等让推理模型持续提升。

## 研究范畴

大推理模型（Large Reasoning Model, LRM）的自我进化，聚焦于通过强化学习 / 自我博弈 / 过程奖励 / 树搜索等范式，让"System 2"式长链推理模型在推理质量上持续提升。本方向涵盖：RL 后训练、自我博弈、过程 / 结果奖励、搜索增强训练、长思维链与推理时计算。社区关注的核心问题包括：RL 训练带来的能力提升能否泛化到分布外任务、奖励稀疏 / 奖励作弊与"伪推理"如何识别与缓解、探索—利用的平衡与思维链忠实度（faithfulness），以及训练效率与推理时算力的权衡。

## 研究挑战

- 训练稳定性、奖励设计与奖励黑客。
- 高昂的算力与数据成本。
- 评测上限（benchmark saturation）与防污染。
- 推理安全（越狱、长链中的错误累积）。

## 自研项目

- [EvolveLRM](https://github.com/dujh22/EvolveLRM) — 面向逻辑推理的自我进化闭环框架，自动跑通"评测 → 数据选择 → 训练 → 再评测"；含 Evaluator / DataMaker / Trainer 三模块与 Planner / Adapter / Logger，支持 SFT 与 RL（PPO/GRPO/LoRA）及底层训练框架热插拔。

## 自研洞察

<!-- human-only:start 自研洞察｜仅限人类手动编辑：AI 与自动化流程不得修改，确需修改必须先询问人类并获得同意 -->

*（待人工补充）*

<!-- human-only:end 自研洞察 -->

## 自研经验

<!-- human-only:start 自研经验｜仅限人类手动编辑：AI 与自动化流程不得修改，确需修改必须先询问人类并获得同意 -->

1. 直接基于 Pi 或者 Claude 或者 OpenAI 的 Agent SDK 封装，甚至把一个已经跑的还不错的 Agent 拷贝下来去魔改，都不是困难的事情。
2. 在Qwen3系列的四个参数规模（1.7B、4B、8B、14B），泛化并非SFT目标的固定属性，而是优化充分度、数据质量与结构、以及基模型能力共同作用的产物。
3. 记忆是用 Markdown 存的；检索用的是 SQLite；结构通过 AX Tree 暴露出来；你可以读、可以改、可以迁移；LangGraph将状态建模为流经图节点的类型字典，用reducer合并更新。

<!-- human-only:end 自研经验 -->

## 研究经验

<!-- research-experience:start｜随日报整备自动更新：每条经验是面向整个研究社区的洞察或方法论，后附支撑它的具体工作。可人工修订，下次自动更新会在此基础上增量合并 -->
1. **稀疏奖励先破零**：困难题若正确行为未跨过可观测阈值，RLVR便无有效信号；先确认策略类可承载目标计算，再从失败轨迹重构局部目标或用相容轨迹制造成功事件并逐步撤除辅助；稀疏终局奖励亦可整体换成自身采样轨迹的逐词自监督（在策略自蒸馏已成社区主线信号源）。
   - [RLVR高引Top10：在策略自蒸馏成新主线](../../updates/2026-12-31/#rlvr-top10) · 2026-12-31
   - [FORGE：失败轨迹引导式推理探索](../../updates/2026-12-18/#forge) · 2026-12-18
   - [MO3：奖励触发式专家监督](../../updates/2026-12-15/#mo3) · 2026-12-15
   - [APEX：离策略引导与在策略探索平衡](../../updates/2026-12-15/#apex) · 2026-12-15
   - [TRACE：上下文自引导轨迹塑形](../../updates/2026-12-11/#trace) · 2026-12-11
   - [PAC后训练理论：刻画可学性边界](../../updates/2026-12-03/#pac) · 2026-12-03
   - [DART：不确定性引导轨迹改写](../../updates/2026-11-26/#dart) · 2026-11-26
   - [成功组数预测强化学习起飞](../../updates/2026-11-20/#item-44) · 2026-11-20
   - [ASH：激活引导消除提示错配](../../updates/2026-11-19/#ash) · 2026-11-19
   - [STONE：踏脚石式无标签自蒸馏](../../updates/2026-11-17/#stone) · 2026-11-17
   - [RuACT：将失活评分准则转化为自适应批评者与教师](../../updates/2026-11-12/#ruact) · 2026-11-12
   - [实时捕获并纠正 LLM 推理错误](../../updates/2026-11-12/#llm-2) · 2026-11-12
   - [AutoScaffold：AI 自动生成自适应训练脚手架](../../updates/2026-11-12/#autoscaffold-ai) · 2026-11-12
   - [RLVR 困难提示的零到一跃迁诊断与引导](../../updates/2026-11-06/#rlvr-3) · 2026-11-06
   - [PIVOT：基于在线教师纠正的渐进式干预](../../updates/2026-10-30/#pivot) · 2026-10-30
   - [H²R：基于分层提示奖励的数学推理强化学习](../../updates/2026-10-30/#h-r) · 2026-10-30
   - [PICO：全失败采样下的策略兼容联合解码](../../updates/2026-10-29/#pico) · 2026-10-29
   - [Guided-RLVR：以引导式探索提升可验证奖励强化学习](../../updates/2026-10-29/#guided-rlvr) · 2026-10-29
2. **约束异常熵漂移**：RLVR或师生KL蒸馏只追pass@1都会过锐化压低覆盖，收益偏聚简单题、代价在难题覆盖，也会因异常熵增长崩溃；控熵须分账状态内更新与访问变化；软KL正则可被假多样性满足，防坍缩须锚定参考分布稀有模式，或按奖励水平对基策略做信息投影、取最保守解。
   - [在策略蒸馏：泛化界与Pass@k权衡](../../updates/2026-12-26/#pass-k) · 2026-12-26
   - [βBPO：信息投影保持解法多样性](../../updates/2026-12-24/#bpo) · 2026-12-24
   - [GroupOT：锚定人类参考的奖励重分配](../../updates/2026-12-22/#groupot) · 2026-12-22
   - [Sumeru-4B：熵保留式多教师蒸馏](../../updates/2026-12-16/#sumeru-4b) · 2026-12-16
   - [PROF-GRPO：过程一致性过滤诊断](../../updates/2026-12-16/#prof-grpo) · 2026-12-16
   - [Entropy Ledger：状态内与选择熵分账](../../updates/2026-12-15/#entropy-ledger) · 2026-12-15
   - [RLVR：熵梯度控制稳定训练](../../updates/2026-12-01/#rlvr) · 2026-12-01
   - [Beyond Sharpening：适当评分策略优化](../../updates/2026-12-01/#beyond-sharpening) · 2026-12-01
   - [THRIFTY：预算约束推理数据合成](../../updates/2026-11-24/#thrifty) · 2026-11-24
   - [ROAM-GRPO：离模策略挖掘](../../updates/2026-11-20/#roam-grpo) · 2026-11-20
   - [有效熵对齐 LLM 探索，破解多样性幻觉](../../updates/2026-11-13/#llm) · 2026-11-13
   - [RCEA：RLVR 中的奖励条件熵分配诊断](../../updates/2026-11-12/#rcea-rlvr) · 2026-11-12
   - [后训练策略优化理论：覆盖坍缩与参考策略重置](../../updates/2026-11-12/#item-64) · 2026-11-12
   - [KAPPO：控制 LLM 后训练中的策略锐化](../../updates/2026-11-06/#kappo-llm) · 2026-11-06
   - [奖励预算缓解 LLM 推理强化学习的过早收敛](../../updates/2026-11-05/#llm-4) · 2026-11-05
   - [RLVR 无免费午餐：pass@1 提升必付出 pass@k 代价](../../updates/2026-10-30/#rlvr-pass-1-pass-k) · 2026-10-30
   - [PSN-RLVR：参数空间噪声恢复强化学习模型探索能力](../../updates/2026-10-30/#psn-rlvr) · 2026-10-30
3. **能力难度分离调度**：混合训练应按目标任务联合调度领域、轨迹长度、原子技能、协调质量与成功率，预算投向可学边界；技能价值以同题同策配对对照估定，撤除自成课程；小模型配比可先规模外推。
   - [R²Orch：技能撤除驱动的递归自我对弈](../../updates/2026-12-23/#r-orch) · 2026-12-23
   - [SkipBand：跳过最难题的数据选择](../../updates/2026-12-19/#skipband) · 2026-12-19
   - [SAFER：饱和感知监督分配](../../updates/2026-12-19/#safer) · 2026-12-19
   - [Matched-Outcome Paradox：奖励跃迁刻画信用分配](../../updates/2026-12-18/#matched-outcome-paradox) · 2026-12-18
   - [EvoReasoner：隐状态几何专家级联](../../updates/2026-12-17/#evoreasoner) · 2026-12-17
   - [Sumeru-4B：熵保留式多教师蒸馏](../../updates/2026-12-16/#sumeru-4b) · 2026-12-16
   - [Post-Training Arithmetic：状态依赖式更新迁移](../../updates/2026-12-16/#post-training-arithmetic) · 2026-12-16
   - [ReaDMi：任务感知推理数据配比](../../updates/2026-12-10/#readmi) · 2026-12-10
   - [CARAT：对比感知逐词元分配](../../updates/2026-12-09/#carat) · 2026-12-09
   - [AlgeScope：协调质量决定RL潜力](../../updates/2026-12-08/#algescope-rl) · 2026-12-08
   - [TSC：汤普森采样课程](../../updates/2026-12-02/#tsc) · 2026-12-02
   - [BRIAR：分岔引导的信念平滑](../../updates/2026-11-26/#briar) · 2026-11-26
   - [THRIFTY：预算约束推理数据合成](../../updates/2026-11-24/#thrifty) · 2026-11-24
   - [基础能力状态如何预测强化学习后训练效果](../../updates/2026-11-12/#item-140) · 2026-11-12
   - [GRPO 中稠密奖励值得其 Token 成本吗？](../../updates/2026-11-12/#grpo-token) · 2026-11-12
   - [ICRPM以前瞻风险预测优化Rollout任务采样](../../updates/2026-11-08/#icrpm-rollout) · 2026-11-08
   - [RLVR 训练中的首因偏差](../../updates/2026-11-06/#rlvr) · 2026-11-06
   - [ReSI-Math：探索可恢复能力边界以高效提升数学推理](../../updates/2026-11-06/#resi-math) · 2026-11-06
   - [FADE：面向在线 RLVR 的能力—难度分解调度](../../updates/2026-11-06/#fade-rlvr) · 2026-11-06
   - [A-RSI：零数据多模态递归自我改进的自适应任务刷新](../../updates/2026-10-31/#a-rsi) · 2026-10-31
4. **多信号优化先校准**：多任务或多验证器信号不应未经校准硬压成单分数，固定权重标量排序诱发次目标捷径；保留帕累托不可比关系，按主目标约束分层排序或互补误差校准，弱信号仅作平局裁决。
   - [Confucius4-T3PO：帕累托策略优化同声翻译](../../updates/2026-12-25/#confucius4-t3po) · 2026-12-25
   - [PRM互补性：学习式分步融合](../../updates/2026-12-15/#prm) · 2026-12-15
   - [FT-GRPO：平局奖励注意力探针](../../updates/2026-12-08/#ft-grpo) · 2026-12-08
   - [PMOPD：子空间保护式多教师蒸馏](../../updates/2026-11-25/#pmopd) · 2026-11-25
   - [Structure Over Scale：结构化适配防秩坍缩](../../updates/2026-11-23/#structure-over-scale) · 2026-11-23
   - [RLCDR：校准式决策奖励](../../updates/2026-11-20/#rlcdr) · 2026-11-20
   - [POLPO：多验证器帕累托策略优化](../../updates/2026-11-17/#polpo) · 2026-11-17
   - [TACE：多模态 RLVR 的分布式奖励校准与预算中性信用分配](../../updates/2026-10-30/#tace-rlvr) · 2026-10-30
   - [跨任务耦合驱动无监督 RLVR 策略坍缩](../../updates/2026-10-29/#rlvr) · 2026-10-29
5. **验证奖励防投机**：验证器质量取决于缺口方向、暴露度与行为约束而非用例数；须交叉评分并以早期更新、独立执行校准增益。作弊监测须用行为特定准则而非通用异常评判，语义性顺从作弊是盲区。
   - [过程级评分规则奖励：抑制回复膨胀](../../updates/2026-12-29/#item-32) · 2026-12-29
   - [RL 后训练综述：从 RLHF 到 Kimi K3 的演进](../../updates/2026-12-28/#rl-rlhf-kimi-k3) · 2026-12-28
   - [行为特定准则监测奖励作弊](../../updates/2026-12-22/#item-75) · 2026-12-22
   - [约束计数：多样验证器提升RLVR](../../updates/2026-12-19/#rlvr) · 2026-12-19
   - [梯度几何预测RLVR奖励作弊](../../updates/2026-12-17/#rlvr) · 2026-12-17
   - [GRPO：高效奖励操纵攻击](../../updates/2026-12-15/#grpo) · 2026-12-15
   - [AWE：验证器真值差距预警](../../updates/2026-12-15/#awe) · 2026-12-15
   - [早期更新预测奖励黑客](../../updates/2026-12-08/#item-73) · 2026-12-08
   - [按词元能力增益优化](../../updates/2026-12-08/#item-165) · 2026-12-08
   - [Cross-Scorer：交叉评分审计训练增益](../../updates/2026-12-01/#cross-scorer) · 2026-12-01
   - [Prompt Optimization：可解释奖励作弊](../../updates/2026-11-30/#prompt-optimization) · 2026-11-30
   - [暴露度预判奖励作弊](../../updates/2026-11-25/#item-123) · 2026-11-25
   - [RLCDR：校准式决策奖励](../../updates/2026-11-20/#rlcdr) · 2026-11-20
   - [盲点迁移：评判偏见类别泛化](../../updates/2026-11-20/#item-65) · 2026-11-20
   - [Optimistic Verifiers：精确过程预言机审计](../../updates/2026-11-18/#optimistic-verifiers) · 2026-11-18
   - [诚实是一场竞赛：可验证奖励强化学习何时诱导模型虚张声势](../../updates/2026-11-14/#item-44) · 2026-11-14
   - [跨提示共享如何抑制或放大奖励作弊](../../updates/2026-11-12/#item-92) · 2026-11-12
   - [基于监控器的强化学习奖励作弊干预设计](../../updates/2026-11-12/#item-177) · 2026-11-12
   - [RcRL：利用生成—验证鸿沟改进开放域强化学习](../../updates/2026-11-05/#rcrl) · 2026-11-05
   - [FORK：精确率目标缓解评分标准强化学习中的奖励投机](../../updates/2026-10-29/#fork) · 2026-10-29
6. **正确不等于忠实**：结果正确、可读CoT或自报诚实都不等于内部忠实；RL后须用反事实依赖、内部激活及逐轮证据—动作—状态一致性审计，防止判断标准被改写。
   - [WISE-GRPO：弱模型证据可恢复奖励](../../updates/2026-12-13/#wise-grpo) · 2026-12-13
   - [Tandem Training：弱伙伴协同训练](../../updates/2026-12-08/#tandem-training) · 2026-12-08
   - [RLVR：胜率提升不等于可靠推理](../../updates/2026-12-05/#rlvr) · 2026-12-05
   - [Olmo 3：强化学习认知选择机制](../../updates/2026-12-03/#olmo-3) · 2026-12-03
   - [τ-OPSD：行为特质特权蒸馏](../../updates/2026-12-01/#opsd-2) · 2026-12-01
   - [内化古德哈特定律：强化学习改写判断标准](../../updates/2026-12-01/#item-123) · 2026-12-01
   - [DAPO-V：可验证风险约束强化学习](../../updates/2026-11-28/#dapo-v) · 2026-11-28
   - [CLR：无痕隐藏目标推理](../../updates/2026-11-25/#clr) · 2026-11-25
   - [任务方向引导式隐状态旋转](../../updates/2026-11-20/#item-80) · 2026-11-20
   - [OpenAI：模型生命周期因素如何影响 CoT 可监控性](../../updates/2026-11-12/#openai-cot) · 2026-11-12
   - [后训练如何影响语言模型的显式算法推理](../../updates/2026-11-12/#item-80) · 2026-11-12
   - [Chain of Faith：策略内部奖励增强推理依赖](../../updates/2026-11-06/#chain-of-faith) · 2026-11-06
   - [视频 RLVR 中的捷径放大与感知不确定性坍缩](../../updates/2026-10-29/#rlvr-2) · 2026-10-29
7. **泛化须测策略与溯源**：后训练改进须先确认基线确有目标失效模式；再跨提示、新题、结构与预算评测，并对语料、错误位置和长度等干扰条件匹配，用盲猜基线、随机奖励对照、配对检验和多评判器区分搜索收益、忠实度与能力扩展——随机奖励下仍涨分说明增益只是裁剪偏置放大预训练先验；超参与检查点应在留出集上选、报告最终检查点，防测试集选点掩盖训练后期退化。
   - [RLVR高引Top10：在策略自蒸馏成新主线](../../updates/2026-12-31/#rlvr-top10) · 2026-12-31
   - [在策略自蒸馏：KL逐点裁剪与训练后期漂移](../../updates/2026-12-30/#item-63) · 2026-12-30
   - [Curse of Corpus：条件匹配首错评测](../../updates/2026-12-19/#curse-of-corpus) · 2026-12-19
   - [VideoGym：七级视频推理泛化评测](../../updates/2026-12-16/#videogym) · 2026-12-16
   - [PROF-GRPO：过程一致性过滤诊断](../../updates/2026-12-16/#prof-grpo) · 2026-12-16
   - [精确运气基线判别能力扩展](../../updates/2026-12-15/#item-128) · 2026-12-15
   - [FantasticML：专家验证科研评测](../../updates/2026-12-15/#fantasticml) · 2026-12-15
   - [FM-Pochi-32B：全流程开放数学推理](../../updates/2026-12-12/#fm-pochi-32b) · 2026-12-12
   - [Explain First, Abstain Less：解释前置绕过拒答](../../updates/2026-12-12/#explain-first-abstain-less) · 2026-12-12
   - [Blind RL：无视觉训练检验视觉接地](../../updates/2026-12-08/#blind-rl) · 2026-12-08
   - [小模型RLVR：多维评测揭示隐性失效](../../updates/2026-12-05/#rlvr-2) · 2026-12-05
   - [偏好信号消融：欠优化掩盖推理迁移](../../updates/2026-12-05/#item-125) · 2026-12-05
   - [MATH-Perturb：RLVR放大旧答案偏置](../../updates/2026-12-04/#math-perturb-rlvr) · 2026-12-04
   - [解耦基座与强化学习贡献](../../updates/2026-12-03/#item-81) · 2026-12-03
   - [Steepest Paths First：Fisher几何解耦推理强化](../../updates/2026-12-02/#steepest-paths-first-fisher) · 2026-12-02
   - [不可约监督驱动组合泛化](../../updates/2026-12-01/#item-136) · 2026-12-01
   - [强化学习解耦推理形式与功能](../../updates/2026-11-23/#item-53) · 2026-11-23
   - [科学论证迁移：显式脚手架训练](../../updates/2026-11-23/#item-25) · 2026-11-23
   - [RSI Arena：人类反馈校准递归改进](../../updates/2026-11-16/#rsi-arena) · 2026-11-16
   - [验证器强化学习相对 SFT 的边际价值评估](../../updates/2026-11-08/#sft) · 2026-11-08
   - [RLVR只优化解题路径选择，未提升内在推理能力](../../updates/2026-11-06/#rlvr-4) · 2026-11-06
   - [RLVR 推理策略并非都能泛化：可控方程求解案例](../../updates/2026-11-06/#rlvr-2) · 2026-11-06
8. **后训练防漂移放大**：RL、递归蒸馏或轨迹复用会遗忘、固错、失稳或过度自动化思考；序贯遗忘源于跨任务熵梯度对齐，熵正交投影可阻断；自蒸馏崩塌可源于师生模式语义鸿沟或逐点KL裁剪反转训练信号等实现细节，前者按学生模式选忠实轨迹、对齐后SFT足矣，后者调小学习率止损；其余漂移须任务感知自回放。
   - [在策略自蒸馏：KL逐点裁剪与训练后期漂移](../../updates/2026-12-30/#item-63) · 2026-12-30
   - [Jupiter：思维模式评审式自蒸馏](../../updates/2026-12-26/#jupiter) · 2026-12-26
   - [L-IPG：熵正交投影防跨任务坍缩](../../updates/2026-12-22/#l-ipg) · 2026-12-22
   - [TASR：任务感知自回放](../../updates/2026-12-15/#tasr) · 2026-12-15
   - [OPSD：自动化诱发思维坍缩](../../updates/2026-12-12/#opsd) · 2026-12-12
   - [Recentering：推理时激活再中心化](../../updates/2026-12-09/#recentering) · 2026-12-09
   - [MinRSI：极简递归自我改进](../../updates/2026-12-08/#minrsi) · 2026-12-08
   - [Parity Replay：奇偶条件式无偏重放](../../updates/2026-12-03/#parity-replay) · 2026-12-03
   - [APT：冻结骨干的架构后训练](../../updates/2026-12-03/#apt) · 2026-12-03
   - [RFPO：无比率稳健策略优化](../../updates/2026-12-01/#rfpo) · 2026-12-01
   - [CFA：无内容锚点抗遗忘](../../updates/2026-12-01/#cfa) · 2026-12-01
   - [良性强化学习放大潜伏后门](../../updates/2026-11-30/#item-37) · 2026-11-30
   - [Endogenous Forgetting：成功轨迹回放抑制遗忘](../../updates/2026-11-30/#endogenous-forgetting) · 2026-11-30
   - [ARS-VLM：视觉对齐增强随机搜索](../../updates/2026-11-28/#ars-vlm) · 2026-11-28
   - [自幻觉记忆：后训练固化错误事实](../../updates/2026-11-23/#item-49) · 2026-11-23
   - [B-OPSD：自生成简报蒸馏](../../updates/2026-11-17/#b-opsd) · 2026-11-17
   - [RL训练：大模型能力漂移](../../updates/2026-11-15/#item-1) · 2026-11-15
   - [奖励范围之外：多语言后训练中的能力漂移](../../updates/2026-11-14/#item-46) · 2026-11-14
   - [强化学习后印度语言任务的增益与退化](../../updates/2026-11-14/#item-35) · 2026-11-14
   - [TOPSD：从可教前缀进行多语言推理蒸馏](../../updates/2026-11-08/#topsd) · 2026-11-08
   - [Shuffled OPSD：语义一致性何时损害在策略自蒸馏](../../updates/2026-11-06/#shuffled-opsd) · 2026-11-06
   - [在策略蒸馏用于强化学习后能力巩固的泛化局限](../../updates/2026-11-06/#item-14) · 2026-11-06
   - [RISE：交错 RLVR 与在策略蒸馏实现递归自我改进](../../updates/2026-10-31/#rise-rlvr) · 2026-10-31
9. **自生成任务要可验**：自生成任务须以可执行规则、闭式规律或正逆闭环保证可验并动态对齐能力边界；模型共识放大共同错误，不可作真值锚；验证器反事实变异定位盲区；复验进步、迁移与词元增益。
   - [ACE：以代码执行锚定自进化](../../updates/2026-12-25/#ace) · 2026-12-25
   - [WitnessPlay：验证器反事实变异自博弈](../../updates/2026-12-22/#witnessplay) · 2026-12-22
   - [VisualReasoningGym：自适应可验证题目生成](../../updates/2026-12-17/#visualreasoninggym) · 2026-12-17
   - [RuleZero：规则优先视觉自博弈](../../updates/2026-12-17/#rulezero) · 2026-12-17
   - [PhysAgentGym：物理定律自动验真](../../updates/2026-12-17/#physagentgym) · 2026-12-17
   - [PixelProof：正逆一致视觉题合成](../../updates/2026-12-09/#pixelproof) · 2026-12-09
   - [按词元能力增益优化](../../updates/2026-12-08/#item-165) · 2026-12-08
   - [GRSP：跨任务泛化奖励自博弈](../../updates/2026-12-08/#grsp) · 2026-12-08
   - [OPSD：错误轨迹也能自蒸馏](../../updates/2026-12-01/#opsd) · 2026-12-01
   - [STONE：踏脚石式无标签自蒸馏](../../updates/2026-11-17/#stone) · 2026-11-17
   - [SpeCal：隐藏态谱双层校准](../../updates/2026-11-17/#specal) · 2026-11-17
   - [A-RSI：零数据多模态递归自我改进的自适应任务刷新](../../updates/2026-10-31/#a-rsi) · 2026-10-31
   - [LongZero：零外部数据增强长上下文推理](../../updates/2026-10-30/#longzero) · 2026-10-30
10. **测试时扩展保多样**：训练采样预算分布会塑造单次准确率与多次覆盖率的权衡；目标变化须联合保留概率与条件梯度判断。搜索按反事实答案影响分配算力，并保留探索分工与回溯候选。
    - [Inference Scaling：多样本反馈式推理搜索](../../updates/2026-12-19/#inference-scaling) · 2026-12-19
    - [Circuit：反事实影响路由推理](../../updates/2026-12-16/#circuit) · 2026-12-16
    - [BDRL：按采样预算分布优化](../../updates/2026-12-16/#bdrl) · 2026-12-16
    - [FLEx：失败差分式对比解码](../../updates/2026-12-15/#flex) · 2026-12-15
    - [Stopped-Sum：自适应采样目标控制](../../updates/2026-12-10/#stopped-sum) · 2026-12-10
    - [ValueBranch：反事实价值引导分支搜索](../../updates/2026-12-09/#valuebranch) · 2026-12-09
    - [LOrE：多智能体探索编排](../../updates/2026-12-09/#lore) · 2026-12-09
    - [Twin：耦合反事实分支探测](../../updates/2026-12-08/#twin) · 2026-12-08
    - [SeqSC：序列级分数中心化](../../updates/2026-12-05/#seqsc) · 2026-12-05
    - [WLTS：限宽可回溯树搜索](../../updates/2026-12-03/#wlts) · 2026-12-03
    - [GRACE：泄漏分解式刷新重加权](../../updates/2026-12-03/#grace) · 2026-12-03
    - [一步记忆：提升自博弈容错](../../updates/2026-12-02/#item-64) · 2026-12-02
    - [Sampler Replay：采样器状态重放](../../updates/2026-12-01/#sampler-replay) · 2026-12-01
    - [H-Search：状态化搜索与决策训练](../../updates/2026-12-01/#h-search) · 2026-12-01
    - [TT-RSI：递归蒸馏测试时改进](../../updates/2026-11-30/#tt-rsi) · 2026-11-30
    - [TT-RSI：测试时递归自我改进](../../updates/2026-11-25/#tt-rsi) · 2026-11-25
    - [LPC-MCTS：表征共享式探索计数](../../updates/2026-11-18/#lpc-mcts) · 2026-11-18
    - [AGPV：智能体引导过程验证](../../updates/2026-11-17/#agpv) · 2026-11-17
    - [PreG：短前缀置信度引导的并行测试时采样](../../updates/2026-11-13/#preg) · 2026-11-13
    - [深度候选源：循环测试时扩展的组合分配](../../updates/2026-11-12/#item-222) · 2026-11-12
    - [多数投票伪标签在测试时强化学习中的可靠性](../../updates/2026-11-12/#item-176) · 2026-11-12
    - [BiVerify：双向验证闭环驱动数学自我纠错](../../updates/2026-11-12/#biverify) · 2026-11-12
    - [TTT-Consolidate：以测试时训练整合多智能体推理](../../updates/2026-11-06/#ttt-consolidate) · 2026-11-06
    - [Test-Time Self-Play：无需验证器的测试时扩展](../../updates/2026-11-06/#test-time-self-play) · 2026-11-06
    - [验证器引导的自一致性：不完美生成器与验证器下的测试时推理](../../updates/2026-11-06/#item-32) · 2026-11-06
11. **推理预算动态停止**：固定长度删失会把成本约束内化为能力边界；应按净纠错价值或答案分布稳定性动态停止，长度成本只施于成功轨迹，失败侧改用只出不进的单向概率投影削冗长且不奖弃答。
    - [CAPS：失败概率只出不进的长度塑形](../../updates/2026-12-30/#caps) · 2026-12-30
    - [SkipStop：无验证器自蒸馏早停](../../updates/2026-12-17/#skipstop) · 2026-12-17
    - [仅惩罚正确答案的长度塑形](../../updates/2026-12-17/#item-95) · 2026-12-17
    - [MAD：验证感知的选择性辩论](../../updates/2026-12-16/#mad) · 2026-12-16
    - [Beyond Loop Escape：循环视野截断编辑](../../updates/2026-12-15/#beyond-loop-escape) · 2026-12-15
    - [OPSD：自动化诱发思维坍缩](../../updates/2026-12-12/#opsd) · 2026-12-12
    - [Commit Then Explore：推理早承诺晚探索](../../updates/2026-12-08/#commit-then-explore) · 2026-12-08
    - [SeDER：自教学推理重定向与早停](../../updates/2026-12-03/#seder) · 2026-12-03
    - [Budget Forcing：强制续想收益审计](../../updates/2026-12-03/#budget-forcing) · 2026-12-03
    - [推理强度训练：密集目标分离强度层级](../../updates/2026-11-25/#item-56) · 2026-11-25
    - [Budget Internalization：固定预算内化约束](../../updates/2026-11-20/#budget-internalization) · 2026-11-20
    - [Conserved Verdicts：承诺-裁决差识别过度思考](../../updates/2026-11-18/#conserved-verdicts) · 2026-11-18
    - [思考的价值：混合决策模型学习何时推理](../../updates/2026-11-14/#item-22) · 2026-11-14
    - [bf16 循环状态舍入导致混合推理模型过度思考](../../updates/2026-11-12/#bf16) · 2026-11-12
    - [代码生成中的推理轨迹溢出：显式推理模型实证研究](../../updates/2026-11-08/#item-48) · 2026-11-08
    - [Concise-9B：去除推理轨迹中的冗余思考](../../updates/2026-11-06/#concise-9b) · 2026-11-06
    - [LoCo：基于本地偏好学习的推理压缩](../../updates/2026-11-05/#loco) · 2026-11-05
12. **潜在推理留控制口**：连续潜变量可承载推理，但深度扩展须校正隐藏状态更新；训练可遮蔽部分显式步骤促成内部计算，工具调用与过程控制仍应保留Token或锚点接口。
    - [RTI：残差式不确定性注入](../../updates/2026-12-12/#rti) · 2026-12-12
    - [LoopBit：低比特循环精炼](../../updates/2026-12-12/#loopbit) · 2026-12-12
    - [Push：记忆驱动循环纠错](../../updates/2026-12-09/#push) · 2026-12-09
    - [Latent Depth Recursion：递归感知后训练](../../updates/2026-12-08/#latent-depth-recursion) · 2026-12-08
    - [SeDo：步骤丢弃增强隐式推理](../../updates/2026-12-03/#sedo) · 2026-12-03
    - [RLD：潜动态校正式循环推理](../../updates/2026-12-03/#rld) · 2026-12-03
    - [任务方向引导式隐状态旋转](../../updates/2026-11-20/#item-80) · 2026-11-20
    - [RELOAD：通过层循环扩展类型化决策模型推理](../../updates/2026-11-08/#reload) · 2026-11-08
    - [TAC-CoT：交错显式 Token 增强工具化隐式思维链](../../updates/2026-11-06/#tac-cot-token) · 2026-11-06
    - [LARC：统一多模态模型的连续空间潜在推理](../../updates/2026-11-03/#larc) · 2026-11-03
    - [LatentWeave：面向多模态推理的测试时潜变量优化](../../updates/2026-10-30/#latentweave) · 2026-10-30
13. **信用分配分层细化**：长链信用粒度不得超过估值器在同分辨率下的保真度；应按依赖结构和风险位置对齐可验证中间状态。自生或内部几何信号须以独立优势估计和错误检测校验。
    - [VDRA：价值分散引导的推演分配](../../updates/2026-12-18/#vdra) · 2026-12-18
    - [Fidelity-Resolution Principle：信用粒度匹配估值保真度](../../updates/2026-12-17/#fidelity-resolution-principle) · 2026-12-17
    - [CA-VAL：自生信用信号评测](../../updates/2026-12-17/#ca-val) · 2026-12-17
    - [MinCPSD：最小对比式在策略自蒸馏](../../updates/2026-12-16/#mincpsd) · 2026-12-16
    - [推理修正时机三因素分解](../../updates/2026-12-15/#item-81) · 2026-12-15
    - [ProcessLID：内在维度逐步奖励](../../updates/2026-12-12/#processlid) · 2026-12-12
    - [VISOR：分段强化与自反思蒸馏](../../updates/2026-12-09/#visor) · 2026-12-09
    - [ReLPO：共享势能信用分配](../../updates/2026-12-09/#relpo) · 2026-12-09
    - [VERST：可验证结构过程监督](../../updates/2026-12-08/#verst) · 2026-12-08
    - [Splice：依赖保持式推理修复](../../updates/2026-12-08/#splice) · 2026-12-08
    - [OPHD：离策略回溯蒸馏](../../updates/2026-12-08/#ophd) · 2026-12-08
    - [ARG：结果门控重读信用分配](../../updates/2026-12-08/#arg) · 2026-12-08
    - [4B Lean Prover：等预算比较EI与GRPO](../../updates/2026-12-08/#4b-lean-prover-ei-grpo) · 2026-12-08
    - [不完美过程奖励：有限预算反馈反转](../../updates/2026-12-03/#item-107) · 2026-12-03
    - [Duet-PRM：规划与步骤奖励解耦](../../updates/2026-12-03/#duet-prm) · 2026-12-03
    - [SPRM：合作博弈式过程奖励归因](../../updates/2026-12-01/#sprm) · 2026-12-01
    - [Intern-Med：医学推理逐步信用分配](../../updates/2026-12-01/#intern-med) · 2026-12-01
    - [上下文价值学习：词元级信用分配](../../updates/2026-11-30/#item-31) · 2026-11-30
    - [VeriLogic：可验证逻辑轨迹强化学习](../../updates/2026-11-28/#verilogic) · 2026-11-28
    - [SAEPO：稀疏自编码器引导信用分配](../../updates/2026-11-28/#saepo) · 2026-11-28
    - [BRIAR：分岔引导的信念平滑](../../updates/2026-11-26/#briar) · 2026-11-26
    - [VOPD：验证器引导的稠密蒸馏](../../updates/2026-11-25/#vopd) · 2026-11-25
    - [MSPO：模块特定信用分配](../../updates/2026-11-25/#mspo) · 2026-11-25
    - [ELGO：循环外推自教师强化学习](../../updates/2026-11-25/#elgo) · 2026-11-25
    - [APRM：内部注意力过程奖励](../../updates/2026-11-25/#aprm) · 2026-11-25
    - [AnchorCredit：输出锚定式信用分配](../../updates/2026-11-25/#anchorcredit) · 2026-11-25
    - [SH-PRM：语义分段短程监督](../../updates/2026-11-23/#sh-prm) · 2026-11-23
    - [DM-PRM：决策模型零样本过程奖励](../../updates/2026-11-23/#dm-prm) · 2026-11-23
    - [CreditFilter：熵秩校准的词元信用分配](../../updates/2026-11-23/#creditfilter) · 2026-11-23
    - [PAIR-MED：策略奖励交替优化](../../updates/2026-11-21/#pair-med) · 2026-11-21
    - [ECA：证据增益式信用分配](../../updates/2026-11-19/#eca) · 2026-11-19
    - [AGPV：智能体引导过程验证](../../updates/2026-11-17/#agpv) · 2026-11-17
    - [MCPO：基于边际犹豫度的 Token 信用分配](../../updates/2026-11-12/#mcpo-token) · 2026-11-12
    - [实时捕获并纠正 LLM 推理错误](../../updates/2026-11-12/#llm-2) · 2026-11-12
    - [即插即用验证器解耦过程奖励，稳定长程智能体推理](../../updates/2026-11-12/#item-167) · 2026-11-12
    - [GRPO 中稠密奖励值得其 Token 成本吗？](../../updates/2026-11-12/#grpo-token) · 2026-11-12
    - [TACE：多模态 RLVR 的分布式奖励校准与预算中性信用分配](../../updates/2026-10-30/#tace-rlvr) · 2026-10-30
    - [SCARL：序列置信度对齐强化学习](../../updates/2026-10-30/#scarl) · 2026-10-30
    - [H²R：基于分层提示奖励的数学推理强化学习](../../updates/2026-10-30/#h-r) · 2026-10-30
14. **探索收益摊销复用**：昂贵探索的收益须摊销为可泛化、可复用资产：检索或实验设计奖励信息增益而非只奖最终答案；自我改进把成功经验抽象为可复用技能并与策略协同演化，免经验一次性消耗。
    - [Skill-π：技能-策略协同演化](../../updates/2026-12-22/#skill) · 2026-12-22
    - [ECA：证据增益式信用分配](../../updates/2026-11-19/#eca) · 2026-11-19
    - [推理 LLM 中序贯实验设计的摊销学习](../../updates/2026-10-30/#llm) · 2026-10-30
    - [强化学习激励大语言模型自主学习长篇教材](../../updates/2026-10-30/#item-61) · 2026-10-30
15. **群体估计控偏稳方差**：奖励依赖同组答案时，GRPO基线会扭曲协作目标；应采用无偏组目标，并按悲观方差估计自适应调整组规模。
    - [AGN：自适应组数抑制遗忘](../../updates/2026-12-08/#agn) · 2026-12-08
    - [U-Statistics-Powered LLM Reasoning：悲观估计自适应组规模](../../updates/2026-11-26/#u-statistics-powered-llm-reasoning) · 2026-11-26
    - [群体依赖奖励下，GRPO会演变为零和锦标赛](../../updates/2026-11-06/#grpo) · 2026-11-06
<!-- experience-seen: 2026-12-24/bpo 2026-12-25/ace 2026-12-25/confucius4-t3po 2026-12-26/jupiter 2026-12-26/pass-k 2026-12-27/anthropic-model-8-14-rsi 2026-12-28/rl-rlhf-kimi-k3 2026-12-29/item-32 2026-12-30/caps 2026-12-30/flint 2026-12-30/item-63 2026-12-31/forgetrain-ai 2026-12-31/rlvr-top10 -->
<!-- research-experience:end -->

## 相关工作

**代码 / 框架**

- [R-Zero](https://github.com/Chengsong-Huang/R-Zero) — 从零数据自进化的推理 LLM（ICLR 2026）
- [SE-Agent](https://github.com/JARVIS-Xs/SE-Agent) — 智能体自进化框架
- [DeepScaleR](https://github.com/agentica-project/deepscaler) — 小模型大推理 RL 训练框架，1.5B 模型在 AIME 超越 o1
- [Reasoning-Self-Evolution-Survey](https://github.com/cs-holder/Reasoning-Self-Evolution-Survey) — 配套复杂推理自进化综述的资源仓库
- [Awesome-Agentic-Reasoning](https://github.com/weitianxin/Awesome-Agentic-Reasoning) — Agent 推理论文分类整理（含自我进化专题）
- [self-improvement-llm](https://github.com/Zesearch/self-improvement-llm) — 系统级自我改进语言模型技术整理

**论文**

- [LLM Reasoning Abilities Under Non-Ideal Conditions After RL-Fine-Tuning](https://arxiv.org/abs/2508.04848)
- [The Impact of Quantization on Large Reasoning Model RL](https://arxiv.org/abs/2511.15694)
- [A Survey on Self-Evolution of Large Language Models](https://arxiv.org/abs/2404.14387) — LLM 自我进化方法综述
- [Self-Rewarding Language Models](https://arxiv.org/abs/2401.10020) — LLM 作为自身裁判生成偏好数据自我改进（被引 996+）
- [STaR: Bootstrapping Reasoning With Self-Taught Reasoning](https://arxiv.org/abs/2203.14465) — 经典自我推理引导方法（被引 1959+）
- [R-Zero: Self-Evolving Reasoning LLM from Zero Data](https://arxiv.org/abs/2508.05004) — 零数据自进化推理（被引 157）
- [Debate, Train, Evolve (DTE)](https://arxiv.org/abs/2505.15734) — 多 Agent 辩论轨迹训练实现推理自进化（EMNLP 2025）
- [ALIVE: Awakening LLM Reasoning via Adversarial Self-Evolution](https://arxiv.org/abs/2602.05472) — 对抗性自我进化激活推理能力
- [A Survey of Reasoning Large Language Models](https://arxiv.org/abs/2502.17419) — System 1 到 System 2 视角的推理 LLM 综述（被引 415）
- [Towards Large Reasoning Models: A Survey of Reinforced Self-Training](https://arxiv.org/abs/2501.09686) — 强化自我训练方法综述
- [On the Limits of Self-Improving in Large Language Models](https://arxiv.org/abs/2601.05280) — 自我改进理论极限分析
