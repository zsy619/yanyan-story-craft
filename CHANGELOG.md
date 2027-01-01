# CHANGELOG

## 2.10.0 · 2027-01-01
- 萃取 oh-story（https://github.com/zenstory-ai/oh-story，commit `8db1929088b7aa46714470a4cf460ae01bd433c4`，MIT 许可证），新增 `references/oh-story-craft-supplement.md`：导语之后怎么接（不复述、不倒带重演）、卡点前留底牌、重头戏四拍、高潮底牌提前落地、结尾三种偷懒收法、同一件事说了三遍、审稿补三问、去味时保住盐言卖点。全部改写，不照抄原文，不收录题材包案例片段。
- `SKILL.md` 标题版本号与文末「新增」小节同步，版本升至 2.10.0。`README.md` 加一行说明。
- `references/stage-context-map.json` / `.md`：新文件挂到 draft_beat 与 lint_repair。
- 未改脚本；不改 38%–42% 试读卡点、十维权重与 P0–P3；未采用 oh-story 的盐言字数与付费比例数字。

## 2.9.1 · 2026-12-26
- 据 2026-12 月小说复盘，新增 `references/december-2026-review-lessons.md`：12 月盐言三篇拒因原文与对应自检方向、证据分级、审核结果台账、读者数据与关注口径、结论写法。
- `references/stage-context-map.json` / `.md`：新文件挂到 lint_repair 与 platform_compile。`SKILL.md` 文件索引与新增小节加入口，版本升至 2.9.1。
- 复盘笔记全文存入 `knowledge/K10-lessons/december_2026_novel_retrospective.md`。
- 未改脚本；Layer C 质量诊断保持 warn-only。

## 2.9.0 · 2026-12-25
- 新增 `references/yanyan-vs-fanqie-quality-checklist.md`：盐言与番茄的实测形态对照、平台差异、盐言写前/写中/审稿清单。
- `scripts/unified_story_linter.py` 与 short-story-craft 同步新增 Layer C 质量诊断（全部 warn，不计入 score）；JSON 新增 `details.quality` 与 `quality_warn_count`。
- `references/stage-context-map.json` / `.md`：新清单只在 lint_repair 与 platform_compile 阶段加载。
- `SKILL.md` 升至 2.9.0，文末新增说明。铁律、投稿授权闸门与既有脚本不变。

## 2.8.0 · 2026-12-24
- 新增 Story IR：`scripts/story_ir_schema.json`、`scripts/validate_story_ir.py`、`references/story-ir-spec.md`、`assets/story-ir-template.json`（与 short-story-craft 同一套引擎，本包内自带，不依赖外部路径）。
- 新增 `scripts/unified_story_linter.py`：盐言带序号小节标题 blocking；校准后的后台付费点仿真（非空白字符口径，A 组 5 篇仿真显示值与后台 5/5 一致）；标题—核心道具、结局情绪契约、伏笔回收、卡点张力叙事门禁；定点返工定位。既有 `yanyan_lint.py` 未改。
- 新增 `scripts/compile_context.py` 与 `references/stage-context-map.json` / `.md`：六阶段最小上下文路由。
- 新增 `scripts/compile_platform_brief.py` 与 `references/single-source-multi-platform.md`：同一份 IR 生成番茄、盐言、文学短篇任务单。
- `SKILL.md` 升至 2.8.0，文末新增接入小节。铁律、投稿授权闸门与既有脚本不变。

## 2.7.0 · 2026-12-24
- 据 2026-12-24 头条/番茄 A 组 5 篇盐言版重构与草稿箱入库实操，新增 `references/cross-platform-to-yanyan-rebuild.md`：跨平台母题转盐言版的视角、导语、无序号小节标题与第 3 小节末 38%–42% 付费点；草稿入库与发布前门禁（月度额度前置核查与只存草稿闸门、字数三口径、粘贴版去首行重复标题、平台付费点显示偏低 1–2%、题材标签上限 2 个、封面 600×800 3:4 无文字与横竖双预览）。
- `SKILL.md` 文件索引补本次新增文件；`references/submission-ops-and-anti-dup.md` 草稿箱流程补入口。版本升至 2.7.0，`updated` 改为 2026-12-24，其余 frontmatter 键保留。未改脚本。

## 2.6.0 · 2026-12-21
- 新增 `references/cross-platform-hot-motifs.md`：沉淀 2026-12-21 北京时间公开榜单上的跨平台短篇生态对比、Top 10 母题的盐言第一人称钩子与 38%–42% 卡点法则、双稿独立重构与防撞名铁律，以及热度值/热搜值/点赞数/排名的口径纪律。不收录上榜作品正文，不把未公开阅读量写成阅读数。
- 更新 `SKILL.md` 至 v2.6.0（标题、证据边界简版、文件索引、选题入口）；同步 `references/evidence-boundary.md`、`modules/topic-research.md`、`modules/idea-generation.md`、`agents/market-researcher.md`、`agents/idea-planner.md`、`agents/chief-editor.md`、`knowledge/K04-ideas/README.md`、`README.md`。
- 未改脚本。`yanyan_lint.py` 默认卡点窗口仍为 35%–42%；按本指南交稿时显式使用 `--paywall-min 38 --paywall-max 42`。

## 2.5.0 · 2026-12-20
- 升级 `scripts/yanyan_lint.py`：新增 50 分去 AI 味评分卡、声线锚点、`--voice-ref` 声线保真对比、中文 AI 套话/翻译腔与公文、互联网黑话明细（并入 `ai_redline`）、`--deai50-only`；`--json` 新增 `deai50` 字段；既有参数与表格输出保持兼容。
- 新增 `references/deai-checkup-and-voice.md`：先体检后改写、声线锚点锁定、50 分评分卡、定向重写闭环与盐言阶段 4 落地顺序。
- 更新 `SKILL.md` 至 v2.5.0（标题、文件索引、新增小节）；铁律 11「审查结论由 P0/P1 决定」不变。

## 2.4.0 · 2026-12-20
- 升级 `scripts/yanyan_lint.py`：新增累计字数占比与 **35%–42% 黄金试读付费卡点** 精确计算（`--paywall-min`/`--paywall-max`）、支持 `「」` 与 `“”` 双引号对话统计、新增去 AI 味量化红线（阻塞腔/建议滑词/破折号千字密度）及 `--json` 输出，完全兼容既有参数。
- 新增 `scripts/yanyan_anti_dup.py`：100% 原创重构防洗稿自动化避重工具，扫描既有作品库校验新人名、地名、职业、设定词与关键数字 0 命中。
- 新增 `scripts/yanyan_export_clean.py`：无编号小节标题校验与纯文本整篇粘贴版导出器，自动剥离 Markdown 与 `<!-- 本节创作记录 -->` 并做 0 残留终检。
- 新增 `references/submission-ops-and-anti-dup.md`：固化原创防洗稿清单、35%–42% 卡点校准、E12 审稿量化门禁，以及盐言真实后台路径 `creator-salt/home/management`、未签约每月 7 次投稿额度感知与云端草稿箱备稿流程。
- 更新 `SKILL.md` 至 v2.4.0。

## 2.3.4
- 开头出场人物（数字待定）；结局取向；AI 规则与矩阵对齐（问清前不直投）。T1 已按确认升硬闸：G4 标「隔离」后禁止开写下一节。

## 2.3.1 · 2026-12-05

补写 14 号提案第 3、第 8 条的盐言落点（LSC 与 YY 合写，2.3.0 漏写）。不改脚本，不写入拍板项。

- 第 3 条：`modules/outline-design.md` 分节表与大纲自检——「新信息或反转 / 末尾钩子」只写读者可见的压力或疑问；未到翻面的节，不把主反转真相写进该行。
- 第 8 条：`references/pack-supplements.md` 第 2 节——第一小节前部先落抓手，卖点在开篇钩子承诺内递进亮出，不把简介式设定墙顶在最前。

## 2.3.0 · 2026-12-05

据 2026-12-05 优化清单第一节写入盐言侧方法。拟写语句以提案笔记 11（YS5–YS7）、15（对白目的、转场怎么接、节末三避）、16（读档三项、转场锚点）、17（审校 E1–E8 与 YE1–YE3）为准。只学方法，不搬语料、提示词、模板或原文。去 AI 腔只为好读。12-04 资料包 B 组与本轮 4 项拍板未动。未改任何脚本。

- YS5：`platform-rules.md`、`topic-research.md` 写明外部「知乎短篇」3k–15k 字数带与官方篇幅档、小节 2000–8000 冲突，只认官方规则，不采用外部字数带。
- YS6：选题卡与 `positioning-template.md` 补主消费点（单线）和篇幅匹配。
- YS7：拒稿后先做规格复核（篇幅档、小节 2000–8000、标题无序号），与叙事侧对照并列，不另起流程，不承诺改完能过。
- 正文：`chapter-writing.md` 补对白先定要办成哪一件、场景怎么接、节末三避。
- 连贯：中断后续写，读档须写清断在哪、未还的债、已作废计划；转场锚点（时间、在场、知情）记入现有时间线与知情表，审校标缺锚。
- 审校：扫描命中不是劣稿证据，假阳性单标；去腔按功能和效果，三层写作「架构 → 推进 → 字句」；客观矛盾与口味分开；占镜、节末空转、转场缺锚只检查；拒稿后补叙事侧对照。
- 铁律第 13 条：审查通过不等于已改稿，改正文另派，且等修订计划经用户确认。

未写入：本轮 4 项拍板（14 第 9 条、T1、T4、T7 偏好卡部分）、YE4 的文学短篇边界句（目标是 short-story-craft）、12-04 B 组。未改脚本。未把外部字数带收成规则。去腔不为躲检测。

## 2.2.0 · 2026-12-04

据 2026-12-04 资料包第二轮挖掘后各专家的技能改动提案（11–18 号），落地不需老朱拍板的条目。只抽可复用的写法、清单和流程，用自己的话改写；不收录资料包原文；社区口径写「社区说法」，数字条目标「社区说法」或「未核实」；收益、全勤、签约数字一律不采用。去 AI 腔是为了好读，不是为了躲检测。需老朱定的提案、脚本改动本版均未写入。

- SKILL.md 铁律加第 12 条（去 AI 腔为好读、不规避检测与安全审核）；literary-editing.md 引言同句，修订前冷读，常见问题加「我不知道的是」越界、成页符号、定型套路腔。
- chapter-writing.md：创作要求加 6a 多折；第五节加借旁人立人、「我」不在场的戏、提示语和说话人、话里别直给；首小节写完再加问。character-design.md：对立面四句（陷害类只写加害、后果，不写手段；不写私刑）、第一人称配角、外貌一处；自检加底线、出场目的。outline-design.md：余波、反转位置与误导栏、人物表加反差与讨喜。
- 模板：character-template 加底线、遇事先做什么、反差、讨喜还是讨厌、对立面补充；world-setting 加超常规则代价、历史古风核对项；continuity/event-timeline 加叙述顺序与时间提示；foreshadowing 加真线索 / 误导线索；character-state 加首次出场与出场目的；outline-template 反转表加两栏；delivery-checklist 与 authorization-log 加内容红线自检与擦边自查。
- continuity-check.md 检查范围加时间提示、切换处、引用硬伤（重新编号为 1–13）；workflows/revision.md 修订循环第 1 条先对账（判断不了怎么办待老朱定）；idea-generation.md 加素材来源、金手指限制、书名简介；submission-preparation.md 加三处承诺一致、导语与简介分开、内容红线自检；originality-check.md 第 7 项扩写；review-checklist.md 第 7 行查法；pack-supplements.md 第 2 节加钩子形状、拦腰起笔、材料式、放慢与岔开。

## 2.1.1 · 2026-12-04

据 🔍 审校去腔对审校与去 AI 腔改动的逐条核对（0 条 P0/P1，4 条 P2，8 条 P3）修订。去 AI 腔是为了好读，不是为了躲检测。

- pack-supplements.md 「碎行」补判据；quality-review.md 改为「不替代十维评分与 P0–P3 严重度规则」，注水征象按已有 P2/P3 定义归级；literary-editing.md 对话改写加「不改出互讲已知信息的对白」约束。
- SKILL.md、literary-editing.md：五道门是读者决策链体检，不是去 AI 腔流程。

## 2.1.0 · 2026-12-04

据老朱提供的知乎小说素材包（2026-12-04 筛选）作方法增补。资料包几乎没有盐选官方材料，只补拆书方法、节奏与审查检查项；不改已核对的官方篇幅、申签和完结规则。

- 新增 `references/book-analysis-method.md`（拆书步骤：只要方法，不存拆文原文）、`references/pack-supplements.md`（开篇与小节节奏、审查加问、投稿门纪律）。
- 更新 SKILL.md（v2.1.0，文件索引）、`modules/story-analysis.md`、`outline-design.md`、`quality-review.md`、`submission-preparation.md` 的指针。
- 不采用：资料包投稿渠道与编辑联系方式、分成/全勤数字、注水教程、成书与拆文原文。官方规则仍以 platform-rules.md（2026-12-04）为准。
- 未改动：13 张角色卡分工、十维评分与 P0/P1 决定结论、关卡 G1–G6、K03 仍不预置内容。


## 2.0.1 · 2026-12-04
按《盐选作者平台升级使用手册》整页核对，并写入盐选作者平台「选择篇幅」界面的官方篇幅档。只更新平台规则与投稿流程，不改写作、审稿和风格部分。

### 变更
- `references/platform-rules.md`：核对日期改为 2026-12-04；补篇幅档（短篇 8 千–3 万、中篇 3 万–10 万、长篇 10 万以上）、中长篇仅 PC、封面规则、创建后「在线创作 / 知乎内容投稿」、AI 校对、公开小节、中篇申签（>3 万、须完稿、申签不必全部公开，升为官方一手）、签约进度与润稿再提交、完结规则（中篇自动完结；长篇审完整性、7 天后可再申请、申请不可撤回）。
- `references/evidence-boundary.md`、`SKILL.md` 证据边界简版：同步上述官方一手；「中篇字数上限」不再列为未核实。
- `workflows/long-story.md`、`workflows/short-story.md`、`modules/submission-preparation.md`、`modules/topic-research.md`、`references/share-link-notes.md`：与手册和选择篇幅界面对齐；强调完结申请不可撤回，以及创建后须确认顶栏作品名再进「在线创作」。

### 仍不采用 / 仍未核实
AI 生成正文的官方政策与是否须声明；审核细则逐条内容；分享页「85 分」通过线；硬编码网传字数和审核周期。

## 2.0.0 · 2026-12-03
全面重构，仍是单一技能（根目录唯一的 SKILL.md）；1.1.0 的全部实质内容保留，只换位置。1.1.0 快照备份在重构前保存。

### 新增
- `agents/`：13 张角色卡 E00–E12（职责、必读输入、必须输出的结构化模板、禁止事项、交接对象、对应关卡）。以分享页的 E00、E05、E11 提示词为底稿，保留总编 7 项回报格式；E12 必须与写稿者分开会话或分开 bot。
- `modules/`：12 个模块（topic-research、story-analysis、idea-generation、outline-design、character-design、chapter-writing、suspense-design、continuity-check、literary-editing、quality-review、submission-preparation、originality-check）。以普通 .md 存放，不建嵌套 SKILL.md。
- `templates/`：17 个模板 + `continuity/` 8 个文件（故事圣经与五类连续性表、线索表、场面类型账）。
- `workflows/`：full-creation、short-story、long-story（申签门槛、单元闭环、记忆管理）、revision（含拒稿重投：已拒作品编辑器锁定，须新建作品）。
- `knowledge/`：K01–K10 知识库设计；种子内容仅 K01（风格证据）、K09（审稿标准摘要）、K10（通用教训表）。
- `scripts/yanyan_init.py`（项目脚手架，拒绝覆盖已有文件）、`scripts/yanyan_check_project.py`（缺失文件、空连续性表、小节标题序号字样）。
- `README.md`（简体中文：简介、目录、安装、快速开始）。
- 命令表新增 /init、/suspense、/originality、/check。

### 变更
- 根 `SKILL.md` 改为精简路由（约 90 行正文）：默认配置、阶段地图（0–5 对应分享页 8 阶段）、关卡、命令、铁律、证据边界简版、兄弟技能、文件索引。阶段细节移到 `workflows/full-creation.md`。
- 小节正文输出格式去掉序号：小节标题不带序号字样（平台拦下过「五零一」「第二回」），「本节创作记录」放在文件末尾标记区，不进入投稿正文。
- 项目目录改用分享页的 Novel-Project 结构（英文目录名、`versions/`）。
- `scripts/yanyan_lint.py`：可直接读目录（如 `manuscript/`），并自动忽略「本节创作记录」区；原有检查项不变。
- `references/share-link-notes.md` 更新采用 / 未采用表；`quality-gates.md`、`review-checklist.md`、`evidence-boundary.md`、`platform-rules.md` 链接与术语更新。
- 质量审查规程（权重、P0–P3、结论规则、报告模板）原样迁入 `modules/quality-review.md`；术语统一为「小节」。

### 仍不采用
85 分通过线；验收 KPI 作为质量或平台事实（仅可作可选内部工程自检，见 share-link-notes）；四周落地计划与创建 12 个 bot 作为必需项；「Grok / SpaceXSI Docs / App Store」标签当盐言来源；硬编码网传字数和审核周期；第X章式序号标题。

### 迁移表（旧路径 → 新路径）
| 1.1.0 | 2.0.0 |
|---|---|
| `SKILL.md` 阶段 0–5 正文 | `SKILL.md`（路由）+ `workflows/full-creation.md` |
| `SKILL.md` 阶段 3b 硬规则 | `modules/chapter-writing.md` |
| `SKILL.md` 可选命令表 | `SKILL.md` 命令表（扩展） |
| `SKILL.md` 铁律 1–9 | `SKILL.md` 铁律 1–11（原 9 条保留，新增小节标题与结论规则两条） |
| `references/roles.md`：角色表 | `agents/README.md` + `agents/*.md` |
| `references/roles.md`：总编铁律 | `agents/chief-editor.md` |
| `references/roles.md`：独立审稿规则 | `agents/quality-reviewer.md`、`modules/quality-review.md` |
| `references/roles.md`：连贯性问题单格式 | `agents/continuity-editor.md`、`modules/continuity-check.md` |
| `references/roles.md`：未采用 | `agents/README.md`、`references/share-link-notes.md` |
| `references/drafting-guide.md` 一、二、四、五、六、七、八 | `modules/chapter-writing.md` |
| `references/drafting-guide.md` 三（语感统一）、九（去 AI 腔） | `modules/literary-editing.md`（语感统一在 chapter-writing 亦保留） |
| `references/topic-and-outline.md`：选题卡、题材风险、简介草案 | `modules/idea-generation.md`、`templates/concept-template.md` |
| `references/topic-and-outline.md`：大纲模板、自检、补充 | `modules/outline-design.md`、`templates/outline-template.md` |
| `references/topic-and-outline.md`：研究的纪律 | `modules/topic-research.md` |
| `references/submission-and-postmortem.md`：一致性清单、授权闸门、交付包、投稿前补充 | `modules/submission-preparation.md`、`templates/delivery-checklist-template.md`、`templates/authorization-log-template.md` |
| `references/submission-and-postmortem.md`：拒稿后的流程 | `workflows/revision.md`、`templates/postmortem-template.md` |
| `references/quality-review.md` | `modules/quality-review.md` |
| `references/review-checklist.md`：22 条与拒稿自检 | 保留于 `references/review-checklist.md`；填写模板 `templates/style-checklist-template.md` |
| `references/review-checklist.md`：教训表 | `knowledge/K10-lessons/lessons.md` |
| `references/evidence-boundary.md`（风格倾向部分） | 保留；另有种子 `knowledge/K01-yanyan-style/style-evidence.md` |
| `references/project-layout.md` | 保留并改写为 Novel-Project 目录；「本节记录」→ `templates/section-template.md` |
| `references/platform-rules.md`、`quality-gates.md`、`share-link-notes.md` | 保留（内容更新） |
| `scripts/yanyan_lint.py` | 保留（新增目录输入与创作记录区忽略） |
| 项目内 `00-接单卡.md` | `project.md` |
| 项目内 `01-选题卡.md` | `concept.md`（+ `positioning.md`） |
| 项目内 `02-大纲/` | `outline/`（synopsis、full-outline、section-plan、unit-plan） |
| 项目内 `03-正文/` | `manuscript/` |
| 项目内 `04-连续性/` | `continuity/` |
| 项目内 `05-审稿/` | `review/` |
| 项目内 `06-版本/` | `versions/` |
| 项目内 `07-交付包/` | `delivery/` |
| 项目内 `授权记录.md`、`金句清单.md`、`复盘.md` | `authorization-log.md`、`golden-lines.md`、`postmortem.md` |

## 1.1.0 · 2026-12-03
- 增补独立质量审查规程 `references/quality-review.md`：审查原则（独立审稿人、不迎合、不因篇幅加分）；大纲 / 章节 / 完整作品三种对象；十个维度映射到既有 22 条风格对照；统一权重合计 100（内部约定，不是平台标准）；P0–P3 定义与盐言侧例子；问题记录须含真实原文摘录；最小必要修订；结论 PASS / CONDITIONAL / REJECT 先看 P0/P1，不以分数线为准；固定报告模板；`yanyan_lint.py` 只作证据。
- 阶段 2/3a/4、`quality-gates.md`、`review-checklist.md`、`roles.md` 改为引用该规程；仍不采用分享页「85 分」通过线，也不承诺过稿或签约。
- 技能描述补充「质量审查」「独立审稿」「审稿评分」「大纲审稿」等触发语。版本号以本文件为准（SKILL.md 正文无单独 version 字段）。

## 1.0.0 · 2026-12-03
- 首版：阶段 0–5（接单判形态、选题、大纲、制作、核对、交付与投稿前闸门）；证据边界；22 条风格对照清单模板；拒稿自检与教训表；scripts/yanyan_lint.py（小节字数、对话占比、标题序号字样、碎句比）。
- 整合外部分享页（ChatGPT 分享页，用户经浏览器取回）：单一技能内并入「帽子」角色分工（references/roles.md）、G1–G6 质量关卡（references/quality-gates.md）、项目目录与五类连续性记忆（references/project-layout.md）、独立审稿规则与 P0–P3、交付包 8 项、可选命令表、8 阶段对照；采用/未采用清单与冲突表见 references/share-link-notes.md。分享页数字标准一律标「分享页建议值，未核实」，与官方冲突以官方为准。
- 取证：调研笔记与实战拒稿教训（已通用化，去书名与作品号）。
