+++
title = 'HumanEvolve'
proposer = '杜晋华'
since = '2026-10-18'
date = 2026-10-18T00:00:00+08:00
draft = false
toc = true
+++

# HumanEvolve

> 研究方向：**AI 辅助的人类进化**——AI 作为协作者、导师与认知放大器，如何改变人的学习、技能、判断与创造方式，以及去技能化与认知负债等反向效应。

## 研究范畴

AI 辅助的人类进化（AI-augmented human evolution）关注"人这一侧"如何因 AI 而改变：AI 承担检索、写作、编码与决策支持后，人类的时间分配、技能结构与认知习惯发生怎样的迁移；哪些设计让人变强（upskilling、认知参与度提升），哪些让人变弱（deskilling、认知债务、判断外包）。本方向涵盖：AI 辅助学习与教育、AI 协作对劳动生产率与技能结构的实证影响、人机联合决策的互补性与增益条件、认知负荷与批判性思维的长期变化、AI 辅助科研与知识工作、面向"增强人"的交互界面设计，以及职业通道与人才培养体系的结构性变化。与 [[PersonalEvolve]] 的分工：PersonalEvolve 研究"AI 自己怎么变强"，本方向研究"人借助 AI 怎么变强或变弱"。

## 研究挑战

- 长期效应难以度量：短期效率提升与长期能力退化往往方向相反。
- 增益条件不明：何种任务分工、解释方式与信任校准才能产生人机互补而非依赖。
- 认知负债与去技能化：隐性知识与练习机会被 AI 挤占后的补偿机制。
- 职业通道断裂：初级岗位减少对人才培养的影响需长期追踪。
- 公平与可及性：增强效应是否只惠及已具备较高能力的人群。

## 自研项目

- [AML-LLM](https://github.com/dujh22/AML-LLM) — 教材《Advanced Machine Learning: Large Language Models》配套仓库，本身即 AI 辅助知识传递的教学实践。
- [EvolveLLM](https://github.com/dujh22/EvolveLLM) — 博士课题《Toward True ASI》承载仓库，"模型自进化 → 人机共同进化"是其中的研究延伸。
- [LLM-DailyDigest](https://github.com/dujh22/LLM-DailyDigest) — 以 AI 过滤信息、由人反馈标注的日常科研信息流，是"AI 增强研究者认知带宽"的实践样本。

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
1. **建议暴露效应**：AI对判断的实际影响取决于建议效力、自然使用中的暴露机会与个体易感性；高风险协作应记录暴露，并用真实结果而非亲近感校准风险。
   - [情感丰富度与妄想信念形成](../../updates/2026-12-19/#item-86) · 2026-12-19
   - [Human Influence：五维评估AI影响力](../../updates/2026-12-08/#human-influence-ai) · 2026-12-08
   - [隐性AI劝服的八周实地实验](../../updates/2026-12-03/#item-95) · 2026-12-03
   - [Anthropic实验：AI建议显著影响专家决策与自我归因](../../updates/2026-10-29/#anthropic-ai) · 2026-10-29
2. **行动边界互补**：选择AI决策支持不能只看单体准确率或预测增益；应同时测人机证据相关性，以及人类信号能否跨越奖励诱导的最优行动边界。
   - [Agreement Trap：过度一致反损选拔](../../updates/2026-12-15/#agreement-trap) · 2026-12-15
   - [Boundary Regret：衡量人类决策增益](../../updates/2026-12-02/#boundary-regret) · 2026-12-02
   - [无真实标签条件下的人机互补性评估](../../updates/2026-11-12/#item-147) · 2026-11-12
   - [相关性忽视与信任下的 AI 辅助分类](../../updates/2026-11-06/#item-40) · 2026-11-06
3. **结果门控介入**：人类介入应优先分配给预期下游收益高、暴露判断边界的分歧样本，并按跨任务校准能力调整，不能用资历、活跃度或单次自信替代。
   - [EvalOpt：人类反馈驱动评估器演化](../../updates/2026-12-03/#evalopt) · 2026-12-03
   - [Knowing What You Know：结果门控的审查者校准](../../updates/2026-11-20/#knowing-what-you-know) · 2026-11-20
   - [CVD：面向 LLM 智能体的人类咨询价值学习](../../updates/2026-11-06/#cvd-llm) · 2026-11-06
4. **协作多维评估**：评估人机协作不能只看准确率、完成率或结果一致；应以相对人类的净增益为基线，区分个体能力与结构性互补，并测双向适应、心智模型一致、信任校准、安全边界和体验。
   - [Teaming Without Capitulation：心智模型分歧下的协适应](../../updates/2026-12-19/#teaming-without-capitulation) · 2026-12-19
   - [理解感与价值预测脱钩](../../updates/2026-12-19/#item-36) · 2026-12-19
   - [COOK-E：长程厨房人机协作评测](../../updates/2026-12-19/#cook-e) · 2026-12-19
   - [Additional Intelligence：人机增益可测标准](../../updates/2026-12-17/#additional-intelligence) · 2026-12-17
   - [Quantifying Human-AI Synergy：协作能力潜变量建模](../../updates/2026-12-01/#quantifying-human-ai-synergy) · 2026-12-01
   - [Beyond Automation：人机协同渗透测试](../../updates/2026-12-01/#beyond-automation) · 2026-12-01
   - [人机任务分配：绩效与体验协同权衡](../../updates/2026-11-25/#item-83) · 2026-11-25
   - [RealCLI：统一评估 CLI 智能体的人机协作](../../updates/2026-10-30/#realcli-cli) · 2026-10-30
5. **主动生成脚手架**：学习和初级工作中应先让人提出假设、草案与验收标准，再由AI补充；还需阶段奖励与协商权，并记录援助历史、以脱离AI后的重构、辨错和解释检验独立能力。
   - [FoodBody：个性化智能体辅助自我预测](../../updates/2026-12-19/#foodbody) · 2026-12-19
   - [TutorForge：援助历史驱动学习归因](../../updates/2026-12-17/#tutorforge) · 2026-12-17
   - [AI增强人类协作：AI辅助前瞻反思](../../updates/2026-12-15/#ai-ai) · 2026-12-15
   - [ResistanceFeedback：阻抗应对结构化督导](../../updates/2026-12-12/#resistancefeedback) · 2026-12-12
   - [先判断后建议不提升后续核验](../../updates/2026-12-09/#item-96) · 2026-12-09
   - [Vibe-Check：AI编程认知卸载量化](../../updates/2026-12-02/#vibe-check-ai) · 2026-12-02
   - [ChatWise：学习者能动性协商](../../updates/2026-11-25/#chatwise) · 2026-11-25
   - [结果重于学习？学生使用 AI 编程助手编写单元测试的证据](../../updates/2026-11-13/#item-40) · 2026-11-13
   - [AI 辅助工作中的技能学习激励与人力发展](../../updates/2026-11-05/#item-37) · 2026-11-05
   - [Addy Osmani：Agent 时代如何保持批判性思维](../../updates/2026-11-04/#addy-osmani-agent) · 2026-11-04
   - [生成悖论：以 Anti-Prompt 保留人类能力](../../updates/2026-10-30/#anti-prompt) · 2026-10-30
6. **主观轻松偏差**：不能以自报轻松推断认知增益；AI可能不改善理解成绩却增加客观负荷，评估须同时测绩效、过程与负荷。
   - [AI 辅助代码理解中的认知负荷：感觉更轻松，实际更费力](../../updates/2026-11-12/#item-113) · 2026-11-12
7. **教师侧设计权**：教学AI应把任务、反馈和使用边界的配置权交给一线教师；贴近班级情境的定制比中心化通用部署更稳。
   - [教师主导的课堂AI定制](../../updates/2026-11-17/#item-67) · 2026-11-17
8. **多轮审议核查**：事实核查场景可让多个智能体展示分歧并支持多轮追问；对抗角色和强制参与则需单独权衡准确率与体验。
   - [多智能体审议对人机协同决策的影响](../../updates/2026-11-13/#item-35) · 2026-11-13
9. **纵向目标对齐**：短期满意度、使用时长或偏好提升不代表能力、安全与长期福祉改善；持续协作系统应按使用意图分层，并追踪技能保持、依赖和安全。
   - [AI使用与人类幸福感：刻意使用关联幸福感](../../updates/2026-12-05/#item-22) · 2026-12-05
   - [Beyond the Implant：结构化辅导加速科研入门](../../updates/2026-12-05/#beyond-the-implant) · 2026-12-05
   - [生成式 AI 的对齐短视问题](../../updates/2026-11-06/#item-28) · 2026-11-06
   - [RSI Arena：基于人类反馈的递归自我改进实验](../../updates/2026-10-30/#rsi-arena) · 2026-10-30
10. **组织流程共演**：专业AI的工时节省不会自动兑现，遮蔽投入痕迹还会削弱同行反馈；应持续改造工具、审校流程、贡献信号与激励机制。
    - [Not Worth the Effort：生成式AI遮蔽努力信号](../../updates/2026-12-05/#not-worth-the-effort-ai) · 2026-12-05
    - [Anthropic企业调研：组织流程制约AI价值](../../updates/2026-11-26/#anthropic-ai) · 2026-11-26
    - [实践生长型 AI 工具：用户与软件协同演化范式](../../updates/2026-11-08/#item-47) · 2026-11-08
11. **间歇监督接口**：后台智能体应保存人类可读的任务状态，在注意窗口关闭前优先回应当前焦点，并在高影响选择点保留人类决定权；其余环节用独立验证与例外检查点介入。
    - [多轮交互即时焦点预测](../../updates/2026-12-18/#item-3) · 2026-12-18
    - [方法选择干预：缓解科研同质化](../../updates/2026-12-12/#item-88) · 2026-12-12
    - [Review by Exception：审查验证而非代码](../../updates/2026-12-03/#review-by-exception) · 2026-12-03
    - [AI 编程反思：人类可读的协作层](../../updates/2026-12-01/#item-4) · 2026-12-01
    - [Calm Agent：间歇注意式交互](../../updates/2026-11-25/#calm-agent) · 2026-11-25
12. **任务重组先于岗位冲击**：AI渗透由任务可软件化程度而非岗位边界驱动，近期先重组跨职能工作并压缩编码密集型初级通道；监测与培养应按任务拆分，转向设计、验证和整合。
    - [机器学习教育：从产出转向评判](../../updates/2026-12-19/#item-56) · 2026-12-19
    - [Undercurrents：跨职能编程渗透](../../updates/2026-12-16/#undercurrents) · 2026-12-16
    - [任务复杂性降低岗位替代意愿](../../updates/2026-11-26/#item-44) · 2026-11-26
    - [AI-Assisted Programming and Labor Demand：合同审查自然实验](../../updates/2026-11-26/#ai-assisted-programming-and-labor-demand) · 2026-11-26
    - [AI-Assisted Programming：编程助手重塑技术招聘](../../updates/2026-11-25/#ai-assisted-programming) · 2026-11-25
    - [模型一代：AI重塑大学秩序](../../updates/2026-11-20/#item-5) · 2026-11-20
13. **科研闭环瓶颈**：评估AI科研加速不能用平均成功率外推；稀缺真实反馈下可校准本地代理，但端到端收益仍受最弱环节、实验闭环与人类监督制约。
    - [Claude Code：随机试验评估科研提效](../../updates/2026-12-08/#claude-code) · 2026-12-08
    - [Praxist-RA：人类引导递归改进](../../updates/2026-12-01/#praxist-ra) · 2026-12-01
    - [研究加速报告：量化智能体研发效能](../../updates/2026-11-19/#item-15) · 2026-11-19
14. **机器证明分层验真**：长期机器证明应将陈述与证明按接口—实现解耦并版本化依赖；验真时先审计命题语义与关键证书，再用独立内核交叉复现。
    - [SEEK-MATH：版本化数学研究编排](../../updates/2026-12-12/#seek-math) · 2026-12-12
    - [Riemann Proof Atlas：分布式形式证明审计](../../updates/2026-12-08/#riemann-proof-atlas) · 2026-12-08
    - [黎曼猜想：形式化证明独立验证](../../updates/2026-11-29/#item-3) · 2026-11-29
    - [Navier–Stokes爆破证明：Claude协作与Lean核验](../../updates/2026-11-23/#navier-stokes-claude-lean) · 2026-11-23
    - [黎曼猜想形式化证明：多内核交叉验真](../../updates/2026-11-23/#item-7) · 2026-11-23
15. **双目标任务分配**：人机分工要同时优化绩效与体验；声明的任务偏好须相对强默认用行为校验，言行冲突时先澄清，再按风险与决策主体调权。
    - [偏好询问：声明偏好难预测实际评分](../../updates/2026-12-05/#item-100) · 2026-12-05
    - [人机任务分配：绩效与体验协同权衡](../../updates/2026-11-25/#item-83) · 2026-11-25
<!-- experience-seen: 2026-12-12/item-88 2026-12-12/resistancefeedback 2026-12-12/seek-math 2026-12-15/agreement-trap 2026-12-15/ai-ai 2026-12-15/item-113 2026-12-16/undercurrents 2026-12-17/additional-intelligence 2026-12-17/tutorforge 2026-12-18/item-3 2026-12-19/cook-e 2026-12-19/foodbody 2026-12-19/item-36 2026-12-19/item-56 2026-12-19/item-86 2026-12-19/teaming-without-capitulation -->
<!-- research-experience:end -->

## 相关工作

**代码 / 框架**
- [hh-rlhf](https://github.com/anthropics/hh-rlhf) — Anthropic 有益无害人类偏好数据集，人类判断作为训练信号的基准资源
- [weak-to-strong](https://github.com/openai/weak-to-strong) — 人类监督失效后如何继续引导强模型的实验代码

**论文**
- [Human-AI Coevolution](https://arxiv.org/abs/2306.13723) — 人机共演化作为独立研究领域
- [Position: Towards Bidirectional Human-AI Alignment](https://arxiv.org/abs/2406.09264) — "双向对齐"：AI 对齐人类价值，同时人类认知被 AI 塑造
- [Generative AI at Work](https://arxiv.org/abs/2304.11771) — 生成式 AI 对一线工作者生产率与技能的实证研究
- [Your Brain on ChatGPT: Accumulation of Cognitive Debt when Using an AI Assistant for Essay Writing Task](https://arxiv.org/abs/2506.08872) — AI 辅助写作对认知参与度与脑活动的影响
- [Experimental evidence on the productivity effects of generative artificial intelligence](https://arxiv.org/abs/2302.06590) — 客服场景的随机对照实验
- [Weak-to-Strong Generalization](https://arxiv.org/abs/2312.09390) — 人类能力上限之外的监督问题
