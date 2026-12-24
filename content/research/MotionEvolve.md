+++
title = 'MotionEvolve'
proposer = '杜晋华'
since = '2026-12-24'
date = 2026-12-24T00:00:00+08:00
draft = false
toc = true
+++

# MotionEvolve

> 研究方向：**动作质量评估的自进化**——让单目视频健身 / 康复教练通过真实回流标注，持续修订测量规则、个体阈值与拒判策略，并在后续独立视频上验证更新效果。

## 研究范畴

MotionEvolve（原 CVTransformer）研究的是**视频中的动作质量如何被可靠评估并持续改进**，而非生成训练计划。系统从单目视频提取关键点，经动作有效区间过滤（CVPrefilter）、重复计数（RepCount）与规则量化，给出带测量值、规则版本和证据帧的反馈；当视频不足以支持判断或没有适用规则时，分别返回 `not_observable` 或 `not_calibrated`。

本项目以 **MCR（Measure、Calibrate、Refuse）** 为评估骨架：测量回答“动作被量化成了什么”，校准回答“阈值属于谁、能否迁移”，拒判回答“系统是否在不可信输入上保留输出”。自进化闭环则把真实使用中的回流标注接入个人 config 与通用规则：先用通用规则跑评测，再拟合用户补丁，经过留出、前瞻和并入通用的守门后才允许更新。其证据契约要求：系统每增加一个自适应或人工辅助自由度，评估中就要有对应的独立性来源。

## 研究挑战

- **测量误差与阈值误差难分离**：关键点、机位、分段和特征定义出错时，继续拟合个人阈值可能只会掩盖问题；厘米级测量一致性不能由相关系数替代。
- **个性化增益容易被高估**：在同一批数据上拟合再评分会得到样本内 oracle 上界；真正需要检验的是同一用户后续重复、留一视频、留一用户以及新用户前瞻表现。
- **聚合口径改变结论**：按 repetition、视频还是用户等权，会让高录制量用户主导指标；预测不变，仅重新加权就可能显著改变报告的可靠度。
- **人工评审可能锚定模型**：评审者看到预测、测量值和证据帧后，确认式标注会系统性抬高一致率；盲法、独立标注和仲裁需要作为单独证据来源。
- **拒判不等于过滤错误**：拒绝坏视角与识别可信视角中的错误判定是两种能力，必须同时报告覆盖率与接受集合风险，避免靠极少输出换取低错误率。
- **数据与部署边界**：线上回流和爬取视频涉及隐私、版权与选择偏差；回顾性审计不能替代新用户、新机位和跨会话的前瞻验证。

## 自研项目

- [MotionEvolve / CVTransformer](https://github.com/dujh22/MotionEvolve) — 面向健身 / 康复动作质量评估的单目视频管线，包含 CVPrefilter、RepCount、规则量化、逐用户 config、回流标注、评测中台与 MCR 审计。
- [逐用户规则 config 闭环](https://github.com/dujh22/MotionEvolve/tree/main/public/code/deployment/cloud/user_config) — 打通“回流 → 标注 → 通用 / 用户评测 → 调优 → 守门 → 前瞻验证 → 并入通用”的工程链路；首轮 45 个完成标注视频、481 个 rep×维度上，通用与用户 LOVO 准确率均为 0.813，尚未证明个性化增益。
- [ICLR 2027 投稿工作区：Auditing Video-Based Exercise Feedback: Measure, Calibrate, and Refuse](https://github.com/dujh22/MotionEvolve/tree/main/private/paper/ICLR2027) — 将测量、校准和拒判拆成可独立审计的主张，并给出用户级聚合、嵌套自适应、盲法标注、Bland–Altman 一致性与覆盖率–风险分析的评估协议。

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
*（暂无，随日报自动积累）*
<!-- research-experience:end -->

## 相关工作

**基准 / 评测**

- [MoveBench 横评 29 款大模型：AI 教练最难的一关是个性化编课](https://mp.weixin.qq.com/s/o_twzMvTW98vP-W5_FpzSA) — 机器之心对 Keep 与首都体育学院联合推出的运动健康大模型评测基准的报道。首期完整横评覆盖 29 款模型、809 题（其中 499 道开放题）和 14,471 份答卷，从运动专业知识问答、运动数据解读、个性化训练方案生成三项任务，按体验（Experience）、安全（Safety）、专业（Professionalism）评分。个性化方案生成平均 81.6 分，低于专业知识问答的 91.7 分，且 29 款模型均在该任务得分最低；典型失败包括给膝伤用户安排开合跳、误读累计爬升、5 分钟课程塞入过多动作，以及把单课完成率误当全天训练量。这为“个性化编课难”提供了跨模型证据。
  - [论文：MoveBench](https://arxiv.org/abs/2610.26185) — 论文口径为 15 个 LLM、809 题与 5,012 条 rubric；与报道中的 29 款模型不是同一统计集合。
  - [官方仓库](https://github.com/Keep-Tech/MoveBench) · [榜单](https://mb.keepace.ai/leaderboard/issue-01/) · [数据集](https://huggingface.co/datasets/KeepaceAI/MoveBench) — 官方公开 Release 1 为 80 题、10 款模型，引用时需与文章完整横评、论文实验分别注明版本。

MoveBench 与 MotionEvolve 互补而非直接可比：前者评 LLM 是否真正理解用户约束并生成安全、专业、可执行的个性化训练方案；后者评系统能否从真实视频中测准动作、校准个体阈值，并在证据不足时拒判。二者共同指出，AI 教练的瓶颈不只是模型规模，而是把用户状态、测量证据与决策规则对齐。

**动作质量评估 / 反馈方法**

- [FineDiving: A Fine-Grained Dataset for Procedure-Aware Action Quality Assessment](https://openaccess.thecvf.com/content/CVPR2022/html/Xu_FineDiving_A_Fine-Grained_Dataset_for_Procedure-Aware_Action_Quality_Assessment_CVPR_2022_paper.html) — CVPR 2022 的细粒度动作质量评估数据集，强调过程感知与可解释评分；MotionEvolve 借鉴其“输出分数 / 判定之外，还要追查测量与决策依据”的问题意识。
- [AIFit: Automatic 3D Human-Interpretable Feedback Models for Fitness Training](https://openaccess.thecvf.com/content/CVPR2021/html/Fieraru_AIFit_Automatic_3D_Human-Interpretable_Feedback_Models_for_Fitness_Training_CVPR_2021_paper.html) — CVPR 2021 的健身训练自动反馈工作，以 3D 人体动作生成可解释反馈；MotionEvolve 将相关思想落到单目手机视频，并进一步拆分测量、阈值与拒判。
- [RICA²: Rubric-Informed, Calibrated Assessment of Actions](https://doi.org/10.1007/978-3-031-73036-8_9) — ECCV 2024 用评分 rubric 表示动作评估并估计预测不确定性，代表“规则 / 量规 + 校准”的动作评估路线。
