# 提交工具后端（本地）

交互式填写单条消息，追加到当日日报；支持 LLM 从原始文本自动抽取结构化字段。另含**批处理录入**、**当日推荐采集**、**主题/子主题归并**与**条目去重归并**四个辅助页面。

## 安装

```bash
cd backend
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
```

## 配置 API Key（必需，用于 LLM 抽取）

在**仓库根目录**（不是 backend/）创建 `api_key.txt`，填入 GLM/OpenAI 兼容 api_key：

```bash
cp ../api_key.txt.example ../api_key.txt
# 然后编辑 ../api_key.txt 写入你的 key
```

> `api_key.txt` 已被 `.gitignore` 忽略，**不会上传 git**。缺失时启动会提示，且 `/api/extract` 不可用（表单手动填写仍可用）。

LLM 默认走 `https://api-gateway.glm.ai/v1`、模型 `glm-5.3`；生产后端及脚本的统一配置位于 `backend/model.py`，可用环境变量覆盖：

```bash
export LLM_BASE_URL="https://api-gateway.glm.ai/v1"
export LLM_MODEL="glm-5.3"
```

## 运行

```bash
python app.py
# → http://localhost:5050
```

建议同时开 `hugo server --baseURL http://localhost:1313/ -D`；每次提交后刷新即可在日报页看到新条目。

## 工作流

1. （可选）粘原始信息 → 「🔗 解析链接」先看链接抓取状态，再「✨ LLM 抽取」自动填表
2. 核对字段，选好「主题」与「子主题」
3. 「➕ 提交」→ 追加一条 `[[items]]` 到 `content/updates/<当日>.md` 的 front matter

### 链接自动抓取

原始信息里若含 `github.com` / `arxiv.org` / `huggingface.co` / `mp.weixin.qq.com` 等链接，抽取时会**自动读取正文**供 LLM 使用：

- GitHub → API 取描述 + raw README；arXiv → 官方 API 取标题/作者/摘要；HuggingFace `/papers/<id>` → 复用 arXiv；微信公众号 → 取 `#js_content` 正文；新智元 ASI 爆点（aiera.com.cn `asi-item.html?id=<id>`）→ 从站内 `feed.json` 按 id 取全文；其他 → 通用网页正文抽取。
- 抓取失败的链接会展开「✍️ 补充内容」框，手动粘贴正文后重抽即可。
- **抓取内容与补充内容仅用于本次抽取，绝不写入 `notes` 原始笔记**（`notes` 只回填你粘贴的原文）。

### 批处理录入 `/batch/new`

一次录入多条：上传 txt 或粘贴多段（**空行分隔每条**，行首 `1.` / `-` 等列表标记自动去除）→ 生成批次 → 总览页逐条「打开处理」。

- 「▶ 自动处理全部」并发执行链接抓取 + LLM 抽取（默认 `BATCH_WORKERS=100`，可用环境变量覆盖）。
- 每条状态：`待处理` → `处理中` → **`待核对`**（抽取完成，人工核对提交）/ **`待介入`**（有链接抓不到或抽取失败，需补充）→ `已完成`。
- 有抓取失败链接的条目**不消耗 LLM**，直接进入「待介入」等用户补充。
- 「⚡ 一键自动处理并提交」：跳过人工核对——待处理条目先自动抽取，随后全部「待核对」条目直接按抽取结果提交（`notes` 逐字保留原文、候选新主题默认并入），适合信任抽取质量的整批快速录入。「待介入」条目不会被自动提交；自动提交失败的条目保持「待核对」并显示原因。

### 读后感 → 读者兴趣抽取数据集

批处理（或单条原始信息）每条末尾可追加 `——【读后感】读完后自己获得的关键信息`：

- 录入时以首个 `【读后感】` 标记为界拆开：正文进 `notes`，读后感进条目新字段 `reader_note`，日报页在「启示」下方以「读后感」展示；
- LLM 抽取**看不到**读后感（避免标签泄漏），因此每条日报条目天然是一个样本：`notes` = query，`reader_note` = ground truth，当时抽取写入的 `summary/content/purpose/insight` = 基线预测；
- 导出：`./venv/bin/python build_reader_dataset.py [--since 日期] [--format records|sft] [--fetch]` → `data/reader_dataset/reader_notes.<format>.jsonl`（派生产物，已 gitignore）。`--fetch` 会补抓链接正文，还原抽取时模型的完整输入。

### 阅读反馈 `/feedback`

看完日报后记录「新认识 / 不满意 / 建议」，默认针对今天之前最近一期日报，可关联到具体条目。数据存于仓库根 `data/feedback/feedback.json`（纳入 git，自动部署只提交 `content/`，不会自动推送）。

未处理的「不满意 / 建议」每 7 天提醒一次（`FEEDBACK_REMIND_DAYS` 可改）：

- 启动 `python app.py` 时终端打印待修清单；录入首页顶部显示横幅，在 `/feedback` 点「本周已查看」后 7 天内不再提醒；
- Claude Code 读/改 `backend/app.py` 时由 `.claude/hooks/feedback_reminder.py` 注入提醒，让 Claude 先询问是否修复这些反馈（每周最多一次）。

修完后在 `/feedback` 标记「已修复」并写明怎么修的；也可 `POST /api/feedback/<id>` `{"status": "fixed", "resolution": "…"}`。

### 当日推荐 `/recommend`

采集指定时间窗口内与你研究相关的内容，LLM 判定相关性后勾选导入批处理，形成「推荐 → 抽取 → 提交」的完整链路。页面打开时只读取状态，**不会自动采集**：确认时间窗口后点「采集」触发，避免自动采集与手动选窗口后二次启动重复。

**采集窗口接续上一次日报**：默认窗口 = `[上一次日报记录的采集截止时间, 当前时间]`，而不是固定的「最近 24h」，这样相邻两期日报的采集时段首尾相接、不漏不重（无记录时回退为最近 24h）。页面打开即把默认起止**预填**进两个时间框（起始随上一次日报变化、截止随状态刷新更新到当前），可直接改；没改过的框不回传、沿用服务端默认，「↺ 恢复默认窗口」可放弃手动改动。
「📦 导入所选到批次」时，本次采集窗口会写入**当日日报** front matter 的页面级字段（当日日报尚不存在时不凭空创建，改为该批次首条提交成功后跟随写入） `collect_since` / `collect_until`（ISO 时间，含时区），作为该期日报的**采集时段标识**（日报页头部显示「采集 MM-DD HH:MM ~ MM-DD HH:MM」）；同一日报多次导入取并集（起始取更早、截止取更晚）。下次采集的默认起始即取最新一份带 `collect_until` 的日报。窗口也随批次留档在会话 JSON 的 `window` 字段。历史日报可手工补这两个字段（只知道截止时间时，上一期的截止即本期的起始）。

**采集通道（公众号三级 + 聚合站点五源 + arXiv，按标题自动去重、高层级优先）：**

| 优先级 | 通道 | 覆盖 | 时效 | 前置条件 |
| --- | --- | --- | --- | --- |
| 1（可选） | 微信公众平台 appmsg 接口 | 量子位 / 机器之心 / 新智元 | 实时 | 手动维护 cookie+token，限流风险高 |
| 2 | 量子位官网 qbitai.com | 量子位 | 实时 | 无 |
| 3 | [Wechat-Scholar](https://github.com/osnsyc/Wechat-Scholar) 学术公众号 RSS | 三号全（可扩展） | ≤12h | 无 |
| — | 新智元 [ASI 爆点页](https://aiera.com.cn/asi-preview/asi-baodian.html)（aiera.com.cn） | 新智元自采 + X/外站信源速递（滚动约 3 天） | 实时 | 无 |
| — | [AIHOT 每日精选](https://aihot.virxact.com/) RSS | AI 行业动态聚合（~10 条/天，feed 保留约 5 天） | 实时 | 无 |
| — | [AIbase 快讯](https://www.aibase.com/zh/news) | AI 产品/行业快讯列表页直采 | 实时 | 无 |
| — | [AI工具集日报](https://ai-bot.cn/daily-ai-news/) | 每日 AI 快讯（条目链接直指原文，摘要带信源） | 实时（日粒度） | 无 |
| — | [智源社区热门论文](https://hub.baai.ac.cn/papers) | 当日热度榜 10 篇（榜单型，不按窗口过滤；arXiv 通道遇同名论文自动让位） | 每日 0 点更新 | 无 |
| — | arXiv Atom API（cs.CL/cs.AI/cs.LG） | 论文 | 实时 | 无 |

- **默认零配置可用**（官网 + RSS + arXiv）。appmsg 为可选实时增强：`/recommend` 页粘贴 mp.weixin.qq.com 的 Cookie + token（F12 找 appmsg 请求），保存时自动测试；微信限流（ret 200013，`freq control`）时自动静默回落到默认通道，只有某公众号所有通道都取不到时才报警。
- 相关性判定：解析 `content/research/*.md` 各项目的「研究方向 + 研究范畴」构建画像，候选（标题+摘要）分 chunk 并发送 LLM 打分（`FILTER_CHUNK=40`、`FILTER_WORKERS=8`），返回 **0~3 相关性分**（3 重点必读 / 2 相关 / 1 弱相关 / 0 不相关）+ 匹配的研究项目 + 一句理由；单 chunk 失败降级为「未判定」，不影响整批。
- **默认勾选规则 = 分数阈值 + 每日上限**（从源头控制日报篇幅）：只勾选分数 ≥ `RECOMMEND_IMPORT_SCORE_MIN`（默认 2）的候选，按「分数 → 有研究标签 → 精选信源优先于 arXiv → 发布时间」排序后截断到 `RECOMMEND_DAILY_CAP`（默认 40）条；页面可临时改阈值/上限后「按规则勾选」，列表头部会提示有多少达标条目因上限未勾选。两个默认值可用同名环境变量覆盖。
- arXiv 采集起点**不跟随推荐窗口**：论文提交后 1~2 天才公告入库，按「上次采集时间」卡 submittedDate 会永久漏掉「上次采集前提交、之后才公告」的论文。实际起点 = 往日推荐缓存中已采到的最新提交时间（水位线）回退 `ARXIV_OVERLAP_HOURS`（6h），最多回溯 `ARXIV_MAX_LOOKBACK_HOURS`（168h，单次上限 `ARXIV_MAX_TOTAL`=3500 篇）；往日缓存无 arXiv 记录时为推荐窗口起点前移 48h。结果按 key 剔除往日缓存中出现过的论文；某天 arXiv 请求失败（如 429）时该天不推进水位线，下次采集自动回补。API 每页 500 篇、读超时 90s（限流时 429 会被拖慢到 30s 以上才返回，过短的超时会误报成超时并立刻重试、延长封禁）；API 一篇都取不到时降级 `rss.arxiv.org` 取最近一个公告批次。「仅重采 arXiv」只追加缓存里没有的论文，原有条目与判定保留，失败时缓存不动。页面会注明实际起点与去重前后篇数。
- 结果按日缓存到 `.recommend_cache/recommend-<date>.json`（gitignored），同一天重开页面不重复采集；但若上次结果已导入日报（日报 `collect_until` 已推进到缓存截止之后），缓存视为过期、点「采集」会自动按新默认窗口重采，同一天可多次「采集 → 导入」，日报的 `collect_until` 随之推进到最新。「强制重新采集」忽略缓存。每次启动新采集时自动清理，只保留最近 8 天（含当天）的缓存文件（arXiv 水位线与去重依赖往日缓存）（`recommend.py` 的 `CACHE_KEEP_DAYS`）。
- 「📦 导入所选到批次」：勾选条目生成批处理会话（raw = 标题 + 链接 + 摘要，链接独立成行便于批处理阶段重新抓取），跳转批次总览页走既有流程；勾选状态存 localStorage，刷新不丢。判定结果（分数 / 匹配研究项目 / 理由）随条目带入批次 `meta`：提交时 `research` 取「抽取结果 ∪ 推荐判定」的并集，分数写入条目 `score` 字段（手动录入的条目没有该字段），供日报模板分层展示。
- 增删 RSS 公众号：改 `backend/recommend.py` 的 `WECHAT_SCHOLAR_FEEDS` 字典（feed 地址见 Wechat-Scholar 仓库 `channels.json`）。

### 主题 / 子主题归并 `/merge`

随着标签增长，近义/重复标签（如「推理评估 / 推理评测」）需要归并：

- 左侧三级树「主题 ▸ 子主题 ▸ 文章」，勾选若干主题或子主题，右侧填目标名 → **🔍 预览**（显示影响条目/文件数、待删/保留主题页）→ **✓ 执行**。
- **子主题按字符串全局归并**；空样板源主题页自动删除，有自定义内容的保留并提示。
- 「🤖 LLM 归并推荐」自动聚类近义标签，可单条「采纳」或勾选多条「⚡ 批量采纳并执行」。
- 改写采用**原位替换**，未变化的 item 逐字保留，diff 最小；全程可 `git checkout -- content/updates/` 回退。

### 条目去重归并 `/dedup`

条目可能当日内部重复，也可能与过去若干天跨文件重复（同一工作被多个来源/多天反复报道）。本页以 **URL 判重**做条目级归并：

- **判重规则**：`paper` / `code` / `dataset` / `link` 四个字段任一非空值**规范化后相同**即视为同一内容。规范化 = 小写域名、去默认端口与尾 `/`、剥 `utm_*` / `spm` / `ref` 等跟踪参数、丢 fragment、arXiv `abs`/`pdf`/`html` + 版本号统一为 `abs/<id>`（`https://arxiv.org/pdf/2401.12345v2` ≡ `http://arxiv.org/abs/2401.12345`）。无任何 URL 的条目永不参与判重。
- **归并语义（吸收合并）**：每组保留**最早出现**条目（最早文件日期，同文件则最早位置）并吸收后续重复条目的字段——标量字段（title/subtopic/source/四个 URL）空则补；`topics`/`research` 并集保序；summary/content/purpose/insight 取更完整一方；`notes` 原始笔记差异以 `[合并自 日期 id]` 标记追加、**永不丢弃**。其余重复条目删除。
- **两步操作**：填扫描窗口天数（默认 7，可 14/30…90）→ **🔍 扫描重复**预览分组（共享 URL、保留/删除条目、字段吸收 diff）→ 勾选若干组「⚡ 执行选中」或「✓ 全部执行」（也可单组执行）。执行后自动重扫刷新。
- **🤖 LLM 合并解析字段**（可选）：执行时勾选后，每组的 `summary`/`content`/`purpose`/`insight` 交由 LLM 以保留条目为基础整合为一份连贯内容（替代规则拼接，不带 `[合并自]` 标记）；`notes`/`title` 等仍走规则（原始笔记逐字保留）。单组 LLM 失败自动回退规则合并并计数提示；LLM 调用在锁外并发执行（8 并发），不阻塞提交。
- **提交时自动查重**：每次 `/api/submit`（含批处理一键提交）在写入前自动检查新条目与**目标日期向前 7 天至今天**窗口内已有条目是否同链接，命中则**硬阻断**并显示重复对象（日期/文件/id/标题/匹配链接）；确要保留可勾选「允许重复提交」或在报错上一键「仍要提交」放行。
- 改写同样为**原位替换**（变化块重写、删除块移除、未变化块逐字保留），可 `git checkout` 回退；执行时锁内重新扫描校验，预览后被并发修改的组自动跳过。
- **判重 key 扩展**：除四个 URL 字段外，`notes` 原始笔记中出现的 arXiv / GitHub 链接也提取为判重 key（信源常把论文链接留在正文而未填入 `paper` 字段），让「同一工作、不同信源」的条目共享硬证据。

### 当日整备（语义去重 + 每日摘要）`POST /api/finalize`

URL 判重只能覆盖共享链接的重复；同一工作被两个信源以不同表述收录（无共同链接）时，由**当日整备**兜底。整备做四件事（幂等，可重复执行，多次提交后结果收敛）：

1. **当日 URL 去重**：对目标日期做一次上述 URL 判重归并（含 notes 提取 key）；
2. **LLM 语义去重（自动应用）**：当天全部条目（id/标题/摘要/来源/链接）一次交给 LLM 找出「同一工作/事件」的分组，prompt 约束**宁可漏合、不可错合**，并有代码级护栏——组内条目 `paper` 指向不同 arXiv 论文时整组拒绝；分组后复用 `/dedup` 的吸收合并 + LLM 解析字段整合管线，锁内按 id 重新定位校验后写盘（`notes` 原始笔记逐字保留，错并可回溯恢复）；
3. **重生成日报头部摘要 + 挑选重点条目**：一次 LLM 调用生成两节 markdown——「今日概览」（按主线聚类 3~6 个要点，可含 `[标题](#条目id)` 锚点）与「对当前研究的启发」（只列当天确有启发的研究项目，每个一句话），写入日报正文 `<!-- daily-summary:start/end -->` 标记对之间，**整块替换**保证幂等；同一次调用还会从全部条目中挑出 `FEATURED_MIN`~`FEATURED_MAX`（默认 8~15）条「重点条目」，id 列表写入日报页面级 front matter `featured = [...]`（位于首个 `[[items]]` 之前）。

4. **增量更新研究经验**：按研究项目取当日带该研究标签、尚未判定过的条目，LLM 合并进对应研究页 `content/research/<研究>.md` 的「## 研究经验」栏目（每条经验 = 社区级洞察 / 方法论 + 支撑工作列表；只能修订、挂接、新增，不删除），无新条目的研究不调用 LLM。「自研洞察 / 自研经验」为人类专属栏目，写盘前后逐字比对，被改动则拒写。历史回填：`./venv/bin/python backfill_research_experience.py --days 30 [研究名...]`。格式约定见根目录 `README_新增研究.md`。

**日报页分层展示**（`layouts/updates/single.html` + `layouts/partials/daily/*`，对历史日报同样生效）：① **重点条目**（`featured` 列表，完整卡片）→ ② **相关条目**（有研究标签，按研究项目分组；默认只露标题 + 一句摘要，点开即完整内容；同一研究项目下同子主题 ≥3 条合并为「专题卡」，代表作 1~2 条展开、其余折叠）→ ③ **其他相关**（无研究标签，整组默认收起）。顶部导航条可一键全部展开/收起；概览里的 `#id` 锚点命中折叠条目时自动展开。无 `featured` 且 ≤30 条的小日报保持原平铺卡片。历史日报补生成 `featured`：`./venv/bin/python backfill_featured.py 2026-09-30 2026-10-01`（或 `--days 3`；默认不触发部署，预览后手动提交）。

**触发时机**（三种，均自动去重叠）：批处理「一键自动处理」全部提交完成后立即执行一次；单条提交后防抖执行（最后一次提交后静默 `FINALIZE_DEBOUNCE` 秒，默认 600）；手动 `curl -X POST http://localhost:5050/api/finalize -H 'Content-Type: application/json' -d '{"date": "2026-09-22"}'`（date 缺省为今天，同步执行需 1~2 分钟）。无 API Key 时仅做规则 URL 去重，跳过语义去重与摘要。

### 导出接口（供外部项目调用）`/api/export/*`

两个导出能力，三种调用方式（输入输出完全一致，均返回**导出文件的绝对路径**）：

1. **HTTP API**：先 `python app.py` 启动服务，POST 调用（跨语言通用）。
2. **命令行子进程（外部项目推荐）**：用本仓库自带的 venv python 执行 `export_cli.py`，环境与命名空间完全隔离，调用方**无需安装本仓库任何依赖**。
3. **Python 直接 import**：仅建议在本仓库内或共享同一 venv 的脚本中使用，见下文注意事项。

#### 1. 链接内容完整下载为 md —— `POST /api/export/link`

抓取一个链接的**完整内容**（不做 LLM 抽取、不截断正文）并保存为 markdown 文件。按链接类型自动选择抓取器：GitHub（API 描述 + 完整 README）/ arXiv（标题、作者、摘要）/ HuggingFace `/papers/<id>`（复用 arXiv）/ 微信公众号（正文）/ 其他（通用网页正文）。

**输入**（JSON body）：

| 字段 | 必填 | 说明 |
| --- | --- | --- |
| `url` | 是 | http(s) 链接 |
| `out_dir` | 是 | 导出目录；相对路径按仓库根解析，不存在自动创建 |

**输出**：

```json
{"ok": true, "file": "/abs/path/link-<标题slug>-<url哈希8位>.md",
 "kind": "github", "title": "...", "chars": 8794}
```

失败时 `{"ok": false, "errors": ["..."]}`（HTTP 400），常见原因：非 http(s) 链接、`out_dir` 为空、链接抓取失败（404/需登录/反爬等）。

**调用示例**：

```bash
curl -X POST http://localhost:5050/api/export/link \
  -H 'Content-Type: application/json' \
  -d '{"url": "https://arxiv.org/abs/2401.10020", "out_dir": "/tmp/exports"}'
```

```bash
# 外部项目推荐：子进程调用（stdout 输出一行 JSON）
<仓库>/backend/venv/bin/python <仓库>/backend/export_cli.py \
  link https://arxiv.org/abs/2401.10020 /tmp/exports
```

导出文件结构：标题 + 元信息（链接 / 类型 / 抓取时间）+ 分隔线 + 完整正文。同一 URL 重复导出会覆盖同名文件（文件名含 URL 哈希，不同 URL 不冲突）。

#### 2. 研究完整内容导出 —— `POST /api/export/research`

把某个研究（`content/research/<Name>.md`）的**介绍页正文 + 全部相关日报条目**集成为单个 markdown 文件，用户在一个文件里即可获得该研究的全部内容，无需逐条跳转链接。

**输入**（JSON body）：

| 字段 | 必填 | 说明 |
| --- | --- | --- |
| `name` | 是 | 研究名，**不区分大小写**（如 `dataevolve` 命中 `DataEvolve`） |
| `out_dir` | 是 | 导出目录；相对路径按仓库根解析，不存在自动创建 |

**输出**：

```json
{"ok": true, "file": "/abs/path/research-DataEvolve-2026-09-01.md",
 "research": ["DataEvolve"], "matched": true, "items": 28}
```

- `matched: true`：精确命中该研究，文件名 `research-<研究名>-<日期>.md`。
- **研究名不存在时不报错**：自动降级为把**全部研究统一集成**导出为一个文件（`research-all-<日期>.md`，`matched: false`，文件头注明未找到的名称）。
- `items` 为收录的日报条目总数。失败仅发生在 `out_dir` 非法或 `content/research/` 为空（HTTP 400）。

**调用示例**：

```bash
curl -X POST http://localhost:5050/api/export/research \
  -H 'Content-Type: application/json' \
  -d '{"name": "dataevolve", "out_dir": "/tmp/exports"}'
```

```bash
# 外部项目推荐：子进程调用
<仓库>/backend/venv/bin/python <仓库>/backend/export_cli.py \
  research dataevolve /tmp/exports
```

**导出文件内容**：研究介绍页正文（研究方向、范畴、挑战、自研项目、相关工作）→ `## 相关日报条目（N 条）` → 每条一个小节（按日期升序），含：标题、日期、条目 id、来源、主题/子主题、归属研究、论文/代码/数据集/原文链接、摘要、要点、用途与启示、原始笔记（引用块）。

#### 从外部项目调用的注意事项

**推荐：子进程调用 `export_cli.py`**（环境与命名空间完全隔离，调用方无需装本仓库依赖）：

```python
# 在任意外部项目中（任何 Python 环境均可）
import json, subprocess

BACKEND = "/path/to/LLM-DailyDigest/backend"

def digest_export(*args):  # ("link", url, out_dir) 或 ("research", name, out_dir)
    p = subprocess.run([f"{BACKEND}/venv/bin/python", f"{BACKEND}/export_cli.py", *args],
                       capture_output=True, text=True)
    return json.loads(p.stdout)

res = digest_export("research", "dataevolve", "/tmp/exports")
print(res["file"])
```

- stdout 输出一行 JSON（与 HTTP API 返回结构一致）；退出码：`0` 成功 / `1` 导出失败（JSON 含 `errors`）/ `2` 用法错误。
- 与调用方工作目录无关（内部路径均按本仓库位置解析），代理等环境变量随子进程继承。

**不推荐直接 `import`（仅限本仓库内脚本或共享同一 venv 时）**，跨项目 import 有两个坑：

1. **模块名冲突**：本模块名为 `app`（且内部会 import 同目录的 `deploy`、`recommend`），都是常见名字。`sys.path.insert(0, ".../backend")` 后会遮蔽调用方自己的同名模块（比如调用方也是 Flask 项目、有自己的 `app.py`），反之亦然。
2. **依赖环境**：调用方 Python 环境须已安装本仓库 `requirements.txt` 全部依赖（flask/requests/bs4/tomli/tomli_w 等）；本仓库依赖装在 `backend/venv` 中，外部环境通常没有。

若确要 import：`import app` 不会启动服务、不启动后台线程、导出函数不触发 git 提交，功能上是安全的；示例：

```python
import sys; sys.path.insert(0, "/path/to/LLM-DailyDigest/backend")
from app import export_link_to_md, export_research_to_md
res = export_research_to_md("dataevolve", "/tmp/exports")
```

> 抓取走本机网络环境；若直连不通（arXiv/GitHub 等），请先确保代理可用（如 `export https_proxy=http://127.0.0.1:7897`）再启动服务或执行脚本。

## 接口

| 方法 | 路径 | 说明 |
| --- | --- | --- |
| GET | `/` | 单条提交表单页 |
| GET | `/batch/new` `/recommend` `/merge` `/dedup` | 批处理录入 / 当日推荐 / 主题归并 / 条目去重 页面 |
| GET | `/api/topics` `/api/research` | 合法主题 / 研究列表 |
| POST | `/api/resolve_links` | `{raw}` → 解析并抓取其中的链接，返回状态 |
| POST | `/api/extract` | `{raw, extra?}` → 链接抓取 + LLM 抽取为结构化字段 JSON |
| POST | `/api/submit` | 提交 item，追加到当日（或指定日期）日报；写入前自动查重（近 7 天同链接硬阻断，`{allow_dup:1}` 放行） |
| POST | `/api/batch/create` | 上传 txt 或 `{text}` → 创建批次（空行分段） |
| GET | `/api/batch/<id>` | 批次状态（条目状态/进度） |
| POST | `/api/batch/<id>/process` | 后台并发处理所有待处理条目 |
| POST | `/api/batch/<id>/process_one` | `{idx}` 同步重跑单条（重新处理/链接修复后） |
| POST | `/api/batch/<id>/auto_submit` | 一键自动处理：抽取后跳过核对直接提交全部待核对条目 |
| POST | `/api/batch/mark` | 标记某条目已提交（单条页提交成功后回调） |
| GET | `/api/recommend/status` | 采集运行状态 + 当日缓存候选列表 |
| POST | `/api/recommend/collect` | `{force}` 启动一次采集（后台异步） |
| GET/POST | `/api/recommend/credentials` | appmsg 凭据状态 / 保存并测试（不回显 cookie） |
| POST | `/api/recommend/to_batch` | `{keys}` 把选中候选生成为批处理会话 |
| POST | `/api/merge/index` | 全部主题/子主题的三级树 + 频次 |
| POST | `/api/merge/preview` `/api/merge/preview_multi` | 单组 / 多组归并 dry-run |
| POST | `/api/merge/apply` `/api/merge/apply_multi` | 单组 / 多组归并执行 |
| POST | `/api/merge/suggest` | LLM 归并推荐 |
| POST | `/api/dedup/preview` | `{days}` → 扫描窗口内重复条目组（纯读：分组/保留者/吸收 diff） |
| POST | `/api/dedup/apply` | `{days, groups?: [{file,id}], llm?}` → 执行去重归并；`groups` 仅执行选中组，`llm` 用 LLM 合并解析字段 |
| POST | `/api/export/link` | `{url, out_dir}` → 抓取链接完整内容保存为 md，返回文件绝对路径 |
| POST | `/api/export/research` | `{name, out_dir}` → 研究介绍页 + 全部相关日报条目集成导出为单个 md（name 不区分大小写，不存在 → 全部研究统一集成） |
