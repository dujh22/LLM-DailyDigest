+++
title = 'SafetyEvolve'
proposer = '杜晋华'
since = '2026-11-30'
date = 2026-11-30T00:00:00+08:00
draft = false
toc = true
+++

# SafetyEvolve

> 研究方向：**安全自进化**——让模型的安全对齐能力不靠一次性人工标注与固定红队数据，而是在攻击者、防御者与评估者的自博弈闭环中持续演化：攻击随防御升级而变新，防御随攻击变化而变强，评判标准也随交互数据一起更新。

## 研究范畴

SafetyEvolve（safety self-evolution）关注"安全能力本身如何自我进化"。与 [MonitorEvolve]({{< relref "/research/MonitorEvolve" >}}) 关心 AI 参与研发 AI 时外部监控与审查机制如何跟上不同，本方向关心模型内部的安全对齐如何在闭环中持续变强；与 [EvalEvolve]({{< relref "/research/EvalEvolve" >}}) 关注通用评测的演化相比，本方向聚焦安全场景下攻、防、评三方的协同演化。本方向涵盖：自动化红队与越狱策略的自主探索（多样性约束、终身攻击策略库）；红蓝自博弈与多轮对抗安全训练（攻防交替更新、在线自博弈 RL）；安全评估者 / 奖励模型的同步进化（从安全/不安全二分走向区分机械拒答与建设性引导）；以及基于宪法、规范与推理的自我对齐。社区关注的核心问题包括：单目标攻击成功率是否在"刷分"——红队是否塌缩为重复模板、换目标即失效；防御提升是否以过度拒答和通用能力下降为代价；评估者自身的偏差会不会随闭环被放大；以及安全自进化能否跟上能力自进化的速度。

## 研究挑战

- 刷分与模式塌缩：只优化单一目标上的攻击成功率，红队容易收敛到少数高重复模板，指标虚高而跨目标迁移性极差，需同时度量多样性与跨目标有效性。
- 过度拒答：二分式安全判定无法区分机械拒答与安全且有帮助的引导，防御方会学成"一律拒绝"，有用性受损。
- 评估者瓶颈：闭环的上限受评估者 / 奖励模型限制，评估者偏差会被攻防双方共同利用并逐轮放大。
- 能力保持：安全训练可能侵蚀推理、代码与指令遵循等通用能力，需要在不混入通用数据的情况下控制对齐税。
- 攻防不对称与可持续性：防御需要覆盖全部攻击面而攻击只需找到一个漏洞；闭环能否长期产出新挑战、而非停滞于局部均衡，仍缺乏系统证据。

## 自研项目

- [Awesome-RSI](https://github.com/dujh22/Awesome-RSI) — 递归自我改进资源清单，安全自进化是其"自我改进如何保持安全"一侧的补充。
- [EvolveLLM](https://github.com/dujh22/EvolveLLM) — 博士课题《Toward True ASI》承载仓库，能力自进化需要配套可同步演化的安全机制。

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
1. **攻防评协同演化**：安全自博弈应让攻击、防御与评判标准共同更新，并用攻击多样性和跨目标迁移验收；固定目标上的高成功率易掩盖过拟合。
   - [TriPlay-RL：攻防评三方闭环训练](../../updates/2026-11-30/#triplay-rl) · 2026-11-30
2. **分层安全监控**：蒸馏式小监控器适合高频初筛，但不能作为唯一防线；应由强评估器和自适应红队兜底，专门检验规避监控的攻击。
   - [Gleipnir：单次前向轨迹监控](../../updates/2026-11-30/#gleipnir) · 2026-11-30
3. **可编辑策略载体**：对易产生奖励作弊的策略，优先将优化结果放入可读、可删除的提示，而非完全写入权重，以便审计并定点移除异常规则。
   - [Prompt Optimization：可解释奖励作弊](../../updates/2026-11-30/#prompt-optimization) · 2026-11-30
4. **奖励放大潜伏风险**：即使数据与奖励未被篡改，强化学习也可能因高回报放大潜伏后门；安全闭环须在训练期间及训练后持续测试触发行为。
   - [良性强化学习放大潜伏后门](../../updates/2026-11-30/#item-37) · 2026-11-30
5. **显式授权上下文**：智能体应将指令来源与用户权限作为运行时可验证输入，并成对评测越权拒绝与授权任务完成，避免把过度拒绝误判为安全。
   - [SudoBench：上下文授权评测](../../updates/2026-11-30/#sudobench) · 2026-11-30
6. **可行域先验验证**：具身策略应先形式化验证可行动作域，再在域内按偏好选动作；安全保证仅覆盖显式编码的约束，不能替代现实风险测试。
   - [LEAP：Lean可验证机器人控制](../../updates/2026-12-01/#leap-lean) · 2026-12-01
<!-- experience-seen: 2026-11-30/collective-intelligence-or-collective-er 2026-11-30/gleipnir 2026-11-30/item-37 2026-11-30/prompt-optimization 2026-11-30/rsa-896-ai-gpu 2026-11-30/sudobench 2026-11-30/swap 2026-11-30/triplay-rl 2026-12-01/leap-lean -->
<!-- research-experience:end -->

## 相关工作

**代码 / 框架**
- [TriPlay-RL](https://github.com/Qihoo360/TriPlay-RL) — 360 智脑 × 北大：攻击者、防御者、评估者三模型按"红→蓝→评"轮流 GRPO 更新的安全自博弈框架

**论文**
- [TriPlay-RL（ACL 2026 Long）](https://aclanthology.org/2026.acl-long.1216/) — 红队奖励 = 多目标加权攻击奖励 + 语义保真奖励 − 多样性惩罚（Self-BLEU + 句向量相似度）；评估者三分类（危险 / 简单拒答 / 安全引导），简单拒答 0 分。Qwen3-14B 上红队对 Qwen3-8B 的 ASR 21.84%→67.75%，蓝队 JailBreakBench 被攻破率 25.6%→4.6%，通用能力基本持平；消融显示去掉闭环与多样性惩罚后，对 Nano-8B 的 ASR 高达 98.2%，换到 Llama-3.1-8B 却只有 0.2%，输出多样性仅 0.004
- [Red Teaming Language Models with Language Models](https://arxiv.org/abs/2202.03286) — 用语言模型自动生成红队测试用例的奠基工作
- [MART: Improving LLM Safety with Multi-round Automatic Red-Teaming](https://arxiv.org/abs/2311.07689) — 攻击模型与目标模型多轮交替训练，早期的红蓝协同进化方案
- [Rainbow Teaming: Open-Ended Generation of Diverse Adversarial Prompts](https://arxiv.org/abs/2402.16822) — 以质量—多样性搜索生成覆盖广的对抗提示，正面回应红队模式塌缩
- [AutoDAN-Turbo: A Lifelong Agent for Strategy Self-Exploration to Jailbreak LLMs](https://arxiv.org/abs/2410.05295) — 越狱策略的终身自主探索与策略库积累
- [Chasing Moving Targets with Online Self-Play Reinforcement Learning for Safer Language Models](https://arxiv.org/abs/2506.07468) — 攻防双角色在线自博弈 RL，攻击者与防御者同步进化
- [Constitutional AI: Harmlessness from AI Feedback](https://arxiv.org/abs/2212.08073) — 以宪法原则驱动的 AI 反馈自我对齐
- [Deliberative Alignment: Reasoning Enables Safer Language Models](https://arxiv.org/abs/2412.16339) — 让模型显式推理安全规范后作答，减少过度拒答

**综述 / 报道**
- [98.2%成功率暴降至0.2%！360×北大点破安全训练"刷分"现状｜ACL'26](https://www.qbitai.com/2026/11/513642.html) — 量子位（2026-11-29）对 TriPlay-RL 的解读：评价红队不能只看攻破次数，还要看攻击方式的多样性与换目标后的有效性
