+++
title = 'NewAgent'
proposer = '杜晋华'
since = '2026-11-30'
date = 2026-11-30T00:00:00+08:00
draft = false
toc = true
+++

# NewAgent

> 研究方向：**新 Agent 产品**——跟踪面向终端用户的 Agent 产品（桌面 / 办公 Agent、常驻个人 Agent、超级应用内嵌 Agent）的形态演进、厂商赛马与商业化，关注"哪种 Agent 产品形态正在胜出、为什么胜出"，而非单个模型或单项 Agent 技术。

## 研究范畴

NewAgent（new agent product watch）是本站的横向跟踪方向，与 [NewModel]({{< relref "/research/NewModel" >}}) 跟踪模型本身的变化、[NewApply]({{< relref "/research/NewApply" >}}) 跟踪一般性的能力落地与开发框架不同，本方向只聚焦以 Agent 为核心形态的终端产品；与 [AgentEvolve]({{< relref "/research/AgentEvolve" >}})、[AutonomousAgentEvolve]({{< relref "/research/AutonomousAgentEvolve" >}}) 关心 Agent 如何自我进化相比，本方向关心 Agent 作为产品如何被用户接受、如何在市场与组织内部演化。本方向涵盖：从编程 Agent 外溢到非技术用户的办公工作台（Claude Code → Cowork、CodeBuddy → WorkBuddy）；以 OpenClaw 为代表的常驻电脑、远程操控的个人 Agent 及其厂商衍生品（"龙虾"生态）；超级应用内嵌 Agent（微信小微等）与设备管家型 Agent；企业版 Agent 的协作空间、权限与办公套件整合；以及厂商内部的产品赛马、组织调整与"免费 + 订阅 + 按量增购"的商业模式。社区关注的核心问题包括：Agent 产品的护城河来自模型、Harness 还是分发入口；Token 消耗、日活与收入等指标能否真实反映价值；高权限 Agent 的安全与授权边界；以及推理成本如何通过大小模型分工支撑免费获客。

## 研究挑战

- 指标口径：日活、月活、Token 消耗与年化收入口径各异，厂商披露常为自选口径，跨产品比较需回到财报与第三方数据核对。
- 价值归因：同一模型在不同 Agent 产品中体验差异巨大，胜出原因究竟是模型、Harness、预装 Skill 还是分发入口，难以拆分。
- 推理成本：长程任务与多轮工具调用让单用户成本远高于 ChatBot，免费试用与付费转化之间的成本结构决定产品能否持续。
- 安全与授权：可操作电脑、读取群聊与文件的 Agent 天然拥有高权限，企业场景需要统一的账号、权限与审计体系。
- 产品形态未定型：网页工作台、桌面客户端、IM 内嵌、设备管家等形态并行，赛马结果随组织与资源倾斜快速变化，单次结论时效短。

## 自研项目

- [LLM-DailyDigest](https://github.com/dujh22/LLM-DailyDigest) — 本站日报系统，持续采集 Agent 产品动态并按本研究方向聚合条目。
- [EvolveLLM](https://github.com/dujh22/EvolveLLM) — 博士课题《Toward True ASI》承载仓库，Agent 产品的真实使用形态为其自进化研究提供落地参照。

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
1. **办公生态闭环**：办公 Agent 规模化应优先嵌入既有办公生态、接入企业权限体系并降低操作门槛；这比单纯提升模型能力更易形成持续使用。
   - [豆包工作：企业AI同事规模化落地](../../updates/2026-12-17/#item-16) · 2026-12-17
   - [Minis：零代码企业数字同事](../../updates/2026-12-11/#minis) · 2026-12-11
   - [豆包工作AI同事：组织身份式团队协作](../../updates/2026-12-05/#item-20) · 2026-12-05
   - [WorkBuddy：办公智能体赛马胜出](../../updates/2026-11-30/#workbuddy) · 2026-11-30
2. **独立终端闭环**：可穿戴个人 Agent 要成为独立终端，应打通持续联网、身份验证与交易权限；仅把对话界面缩小到挂件难以替代手机。
   - [Muse Charm：独立联网的可穿戴智能体](../../updates/2026-12-02/#muse-charm) · 2026-12-02
3. **前后台任务解耦**：长任务 Agent 应拆分实时交互与后台常驻执行，保持任务状态并支持异步分工；按风险与沟通时机选择自主行动、汇报或交还控制权。
   - [ALICE：投机发声式全双工伴侣](../../updates/2026-12-19/#alice) · 2026-12-19
   - [Claude Code /ship：七日PR闭环跟进](../../updates/2026-12-17/#claude-code-ship-pr) · 2026-12-17
   - [Gemini桌面版：后台计算机使用](../../updates/2026-12-16/#gemini) · 2026-12-16
   - [GPT-6.3 Astra：持久自主执行](../../updates/2026-12-13/#gpt-6-3-astra) · 2026-12-13
   - [Codex 持久模式：无间断长程执行](../../updates/2026-12-12/#codex) · 2026-12-12
   - [Claude Duet：全天候主动办公](../../updates/2026-12-12/#claude-duet) · 2026-12-12
   - [Claude Duet：云端常驻办公智能体](../../updates/2026-12-11/#claude-duet) · 2026-12-11
   - [DeepSeek Super-agent：工单驱动持续跟进](../../updates/2026-12-08/#deepseek-super-agent) · 2026-12-08
   - [Gemini Tasks：免费后台任务智能体](../../updates/2026-12-05/#gemini-tasks) · 2026-12-05
   - [Sage-Interaction：异步前后台任务委派](../../updates/2026-12-03/#sage-interaction) · 2026-12-03
   - [QBot：云端常驻多智能体协作](../../updates/2026-12-03/#qbot) · 2026-12-03
4. **个人执行闭环**：个人 Agent 代办任务时，应整合跨终端连续性、长期记忆、服务连接与可监控执行环境，并采用可撤销的最小权限和可验证履约；仅靠对话难以稳定交付。
   - [ChatGPT Dot：苹果生态常驻执行](../../updates/2026-12-19/#chatgpt-dot) · 2026-12-19
   - [Gemini Agent：跨应用自主执行](../../updates/2026-12-16/#gemini-agent) · 2026-12-16
   - [Gemini Agent：连续对话跨应用执行](../../updates/2026-12-15/#gemini-agent) · 2026-12-15
   - [Personal Agent：权限与安全拖慢商业化](../../updates/2026-12-05/#personal-agent) · 2026-12-05
   - [Dots：万款插件与虚拟执行](../../updates/2026-12-03/#dots) · 2026-12-03
5. **企业责任闭环**：企业 Agent 应转向结果可验证的岗位级任务，并嵌入既有工作流与 IT 预算。会话状态、执行沙箱和治理层宜留在组织控制域，仅外包模型推理。
   - [Claude Managed Agents：自托管会话与沙箱](../../updates/2026-12-19/#claude-managed-agents) · 2026-12-19
   - [豆包工作：企业AI同事规模化落地](../../updates/2026-12-17/#item-16) · 2026-12-17
   - [Claude Code /ship：七日PR闭环跟进](../../updates/2026-12-17/#claude-code-ship-pr) · 2026-12-17
   - [TRAE Agent Team：职能智能体协作](../../updates/2026-12-15/#trae-agent-team) · 2026-12-15
   - [Minis：零代码企业数字同事](../../updates/2026-12-11/#minis) · 2026-12-11
   - [Gemini agent for business：企业多模型通用智能体](../../updates/2026-12-10/#gemini-agent-for-business) · 2026-12-10
   - [Make No Mistakes：自主公司实战验证](../../updates/2026-12-09/#make-no-mistakes) · 2026-12-09
   - [字节大数据智能体：契约引导的验证执行](../../updates/2026-12-09/#item-63) · 2026-12-09
   - [Cognition：企业级编程智能体扩张](../../updates/2026-12-05/#cognition) · 2026-12-05
6. **长期动态评测**：常驻个人 Agent 不应只测记忆与单次成功率；应在事件驱动的跨月动态环境中检验行动时机、时间成本与权限守规。
   - [PSIVal：长期生活智能体评测](../../updates/2026-12-12/#psival) · 2026-12-12
7. **多智能体协作编排**：职能 Agent 组队后，瓶颈会转向上下文交接、角色制衡与人类注意力；长程任务下组队权与共享上下文宜下放给成员平权自组织，单一编排者承载不了组织复杂度。
   - [SMAT：全员平权的自组织团队](../../updates/2026-12-22/#smat) · 2026-12-22
   - [TRAE Agent Team：职能智能体协作](../../updates/2026-12-15/#trae-agent-team) · 2026-12-15
8. **桌面连续共视**：桌面 Agent 应以连续感知—行动流替代离散截图式操作，保留低延迟介入和接管；提速后可靠性与运行时安全仍是主要约束，快慢双速（难步才显式思考）可兼得速度与准确。
   - [SkyCUA：快慢双速计算机操作智能体](../../updates/2027-01-01/#skycua) · 2027-01-01
   - [Skydive：实时视频流电脑操作](../../updates/2026-12-16/#skydive) · 2026-12-16
   - [Skydive：连续流式电脑操作](../../updates/2026-12-15/#skydive) · 2026-12-15
9. **统一入口调度**：面向用户应统一聊天与工作入口，由系统按任务复杂度自动分配推理强度和工具；避免要求用户预先选择工作模式。
   - [ChatGPT：统一对话自适应推理](../../updates/2026-12-15/#chatgpt) · 2026-12-15
10. **可审计意图原型**：主动 Agent 判断何时介入时，可用可命名、可分解的稀疏意图原型压缩活动历史；具体协助内容仍需实例记忆补足。
    - [SIMPL：稀疏意图原型干预](../../updates/2026-12-16/#simpl) · 2026-12-16
11. **自进化垂直壁垒**：垂直智能体构筑领域深度，与其一次性注入数据，不如用可验证的自进化机制（如 RSI 迭代扩展知识图谱）持续构建；同一基座从第 16 升至第 1，壁垒在机制而非模型。
    - [Halo：RSI驱动的生命科研智能体](../../updates/2026-12-31/#halo-rsi) · 2026-12-31
12. **纯GUI完备通道**：桌面 Agent 仅凭纯 GUI（截图+键鼠）即可覆盖一切人类可用软件，不必依赖逐应用特权集成；配可校验任务与轮级信用分配训练，紧凑模型可比肩十倍大的开源模型。
    - [Youtu-VL-GUI：纯 GUI 操作的紧凑计算机智能体](../../updates/2027-01-01/#youtu-vl-gui-gui) · 2027-01-01
<!-- experience-seen: 2026-12-31/halo-rsi 2027-01-01/skycua 2027-01-01/youtu-vl-gui-gui -->
<!-- research-experience:end -->

## 相关工作

**代码 / 产品**
- [OpenClaw](https://github.com/openclaw/openclaw) — 常驻电脑、远程控制、自主调用工具的开源个人 Agent，衍生出 WorkBuddy、QClaw、AutoClaw、ArkClaw 等大量厂商"龙虾"产品
- [Claude Code](https://github.com/anthropics/claude-code) — 终端编程 Agent，其 Agent 能力后被搬进面向非程序员的桌面工作台 Claude Cowork
- [Codex](https://github.com/openai/codex) — OpenAI 的编程 Agent，与 Claude Code 同为原生 Harness 路线的代表

**报道 / 案例**
- [腾讯AI赛马：WorkBuddy已立](https://mp.weixin.qq.com/s/2buQEA7vxSr2Zn1DD5bRoQ) — 量子位：WorkBuddy 沿用 CodeBuddy 的 Agent 底座与 SDK，1 月内部版本、3 月 9 日公测，八个多月做到日活破 1000 万、日耗超 100 万亿 Token，最近 7 天毛收入年化超 5 亿美元（腾讯会议的两倍以上），三季度收入为二季度 5 倍以上；同期内部赛马中 QClaw（7 月月活 225.9 万 vs WorkBuddy 658.2 万）被并入并宣布停运，Marvis 转型"AI 管家"；企业版落地 50 多个行业，接通企业微信并以 Buddy One 统一腾讯文档、会议、网盘与 ima 的 Agent 底座；Hy4 负责复杂长任务、Hy4 flash 低成本承接高频任务并支撑免费获客；腾讯 AI 入口形成 WorkBuddy（办公）、元宝（助手与搜索）、小微（微信内 Agent，灰度日活 3000 万）三足鼎立
- [腾讯 2026 年第三季度业绩公告](https://www.hkexnews.hk/listedco/listconews/sehk/2026/1118/2026111800449_c.pdf) — 上文数据的一手来源：腾讯云服务收入同比增速由 21% 提至 35%，WorkBuddy 与 MaaS、GPU 租赁共同驱动；剔除新 AI 产品后同口径经营利润同比增长 8%
- [WorkBuddy 接入企业微信，打通企业办公全流程](../../updates/2026-10-22/#workbuddy) — 本站日报条目：企微侧边栏与通讯录接入，在权限控制下读取会话与文件、操作日程会议邮件，结果回流审批流与 CRM
