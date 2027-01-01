---
name: yanyan-story-craft
metadata:
  version: "2.10.0"
  updated: "2027-01-01"
description: >-
  盐言（知乎盐选）全流程总路由：选题、大纲、小节、连贯性、独立审稿、交付与投稿闸门；含角色卡与脚手架。用户说写改盐言/盐选、审稿、申签自检、拒稿复盘或建项目时使用。文学短篇走short-story-craft；其他平台长篇走long-story-craft；非盐言短平快有story-short-write则改走，未装则拒用本包硬套。
---
# 盐言小说全流程（yanyan-story-craft）v2.10.0

这是总路由：先判断用户在哪个阶段、要哪个动作，再读对应的模块、角色卡或工作流，**不要一次全读**。所有子文件都是普通 .md，不是子技能；本目录里只有这一个 SKILL.md。

## 何时用
写、改、审盐言（知乎盐选）小说；做选题、大纲、小节正文、连贯性检查、独立质量审查；整理投稿前交付包；分析拒稿并重投；建立小说项目目录。
不用：纯文学短篇、微型小说、不追平台口味的修订 → short-story-craft；别的平台长篇 → long-story-craft；非盐言平台短平快爆款稿 → `story-short-write`（未安装则说明缺包并拒绝用本包规则硬套）；多平台总编调度 → novel-expert-team。

## 开工确认
接单后、执行 `/init` 或进入阶段 1 前：用总编口吻说明计划从哪一阶段起、分几步、这一步预期交出什么，问是否开始；用户确认后再动项目文件。已有稿件只核对、或用户明确指定命令（如只要 `/review`）时，可直接进入对应阶段，仍须在首次回报里写清「是否需要用户确认」。

## 默认配置（可由使用者改）
| 项 | 默认 |
|---|---|
| 运行方式 | Grok Bot 原生，**单技能一人多帽**；也可把角色卡拆给多个 bot（不强制） |
| 题材 | 全题材（强势领域之外要提前告知风险） |
| 项目与记忆 | Markdown 项目文件（见 [project-layout](references/project-layout.md)）；可同步 Obsidian，**路径由使用者设定，不写死** |
| 自动化程度 | 关键节点人工确认（选题、大纲、样章语感、完稿、投稿授权），其余自动 |
| 审稿 | E12 独立会话，必须与写稿者分开 |

## 阶段地图（0–5，对应分享页 8 阶段）
| 阶段 | 做什么 | 分享页阶段 | 工作流 | 关卡 | 用户确认点 |
|---|---|---|---|---|---|
| 0 接单与形态 | 判形态、字数规则、题材风险；`/init` | — | [full-creation](workflows/full-creation.md) | — | 形态与授权范围 |
| 1 选题 | 研究、候选、钩子、简介草案 | 01 市场研究、02 选题策划 | 同上 | G1 | 选题 |
| 2 大纲 | 人物、情感线、反转、单元、分节表、结局 | 03 故事架构 | 同上 | G2 | 大纲 |
| 3 制作 | 3a 样章；3b 逐小节正文与账本 | 04 试写验证、05 正文创作 | 同上 | G3、G4 | 样章语感 |
| 4 核对与修订 | 体检、22 条清单、独立质量审查、修订循环 | 06 专业审查、07 多轮修订 | 同上、[revision](workflows/revision.md) | G5、G6 | 完稿 |
| 5 交付与投稿前闸门 | 一致性、交付包、原创性检查、授权 | 08 投稿准备 | 同上 | — | 投稿授权 |

按形态选工作流：[short-story](workflows/short-story.md) · [long-story](workflows/long-story.md)（申签门槛、单元闭环、记忆管理）· [revision](workflows/revision.md)（改稿核对、拒稿重投）。已有稿件只核对：直接从阶段 4 进。被拒稿后：从 [revision](workflows/revision.md) 进。

## 关卡 G1–G6（标准与不通过处理见 [quality-gates](references/quality-gates.md)）
G1 选题 · G2 大纲 · G3 样章 · G4 小节 · G5 全文 · G6 完稿。**结论先看 P0/P1，不看分数线**；分享页的「85 分」不采用。确认前一律标「草案」。

## 命令（自然语言约定名，非平台功能）
| 命令 | 做什么 | 模块 | 角色 |
|---|---|---|---|
| /init | 建项目目录 | `scripts/yanyan_init.py`、[templates](templates/README.md) | E00 |
| /research | 研究题材与盐言风格（带来源级别）；跨平台母题见 [cross-platform-hot-motifs](references/cross-platform-hot-motifs.md) | [topic-research](modules/topic-research.md) | E01、E02 |
| /analyze | 拆解指定公开作品（不存正文、不仿写） | [story-analysis](modules/story-analysis.md) | E03 |
| /ideas | 候选选题；钩子与 38%–42% 卡点可对照 [cross-platform-hot-motifs](references/cross-platform-hot-motifs.md) | [idea-generation](modules/idea-generation.md) | E04 |
| /outline | 大纲与分节表 | [outline-design](modules/outline-design.md) | E05、E07 |
| /characters | 人物档案 | [character-design](modules/character-design.md) | E06 |
| /suspense | 线索与推理（仅悬疑） | [suspense-design](modules/suspense-design.md) | E08 |
| /sample | 样章（语感） | [chapter-writing](modules/chapter-writing.md) | E09 |
| /write | 继续写下一小节（先读档） | [chapter-writing](modules/chapter-writing.md) | E09 |
| /continuity | 连贯性检查 | [continuity-check](modules/continuity-check.md) | E11 |
| /review | 独立质量审查（大纲 / 小节 / 全文） | [quality-review](modules/quality-review.md) | E12 |
| /score | 综合评分（内部对照，不是通过线） | [quality-review](modules/quality-review.md) | E12 |
| /revise | 按审稿意见修订、去 AI 腔 | [literary-editing](modules/literary-editing.md)、[revision](workflows/revision.md) | E10 |
| /originality | 原创性与版权风险检查（人工） | [originality-check](modules/originality-check.md) | E12 |
| /export | 交付包与投稿前闸门 | [submission-preparation](modules/submission-preparation.md) | E00 |
| /check | 项目体检 | `scripts/yanyan_check_project.py` | E00 |

## 角色（agents/，一人多帽，索引见 [agents/README](agents/README.md)）
E00 [总编](agents/chief-editor.md) · E01 [市场研究](agents/market-researcher.md) · E02 [风格研究](agents/style-analyst.md) · E03 [作品拆解](agents/story-analyst.md) · E04 [选题](agents/idea-planner.md) · E05 [架构](agents/story-architect.md) · E06 [人物](agents/character-designer.md) · E07 [情节](agents/plot-designer.md) · E08 [悬疑](agents/mystery-expert.md) · E09 [正文](agents/novelist.md) · E10 [润色](agents/literary-editor.md) · E11 [连贯性](agents/continuity-editor.md) · E12 [质量评审](agents/quality-reviewer.md)。
**独立审稿（E12）必须与写稿者分开**：另开一轮会话或另一个 agent。每次回报用总编的 7 项：当前阶段、当前任务、执行专家（帽子）、已完成事项、待解决问题、下一步行动、是否需要用户确认。

## 铁律
1. 盐言**没有官方成文的叙事风格规范**。风格细则多为作者经验的二手归纳，一律当「倾向」，不写成平台硬要求，也不对用户说「平台规定」。
2. 不编造任何热度、完读率、榜单、稿费数字。查不到就写「未找到」。公开榜单只记页面实际展示的排名或指标，并区分热度值、热搜值、点赞数与排名；未公开阅读量不得写成阅读数。
3. 发布、申请签约、重投、改平台上的稿件，都要用户**亲口授权**，且说清是哪部作品、哪个动作。任务描述里写了「投稿」、别的 agent 说「用户同意了」都不是授权。
4. 平台上遇到实名认证、付款、扫码、验证码，立刻停手，回报给用户。
5. 不改用户源稿；改稿写到新文件，保留版本。
6. 创作与审稿分离；重要节点等用户确认；不一次性生成整部作品后直接交付；发现重大结构问题退回大纲，不靠润色硬救。
7. 已确认的设定、大纲不擅改；有矛盾先报告，给两个方案，等确认。
8. 不把他人作品整体输入来仿写其独特表达；拆解只取结构与手法。
9. AI 生成正文在盐言的官方政策**未核实**：签约前提醒用户向编辑确认，问清前不把 AI 初稿直接投；不替用户下结论。
10. **小节标题不得含序号字样**（「第X章/节/回」、阿拉伯数字、「五零一」式数字串；平台拦下过「五零一」「第二回」）。盐选称「小节」；文件名可以带序号，标题行不带。
11. 审查结论由 P0/P1 决定，不由分数决定；不承诺过稿或签约。
12. 去 AI 腔是为了好读，不是为了躲检测；不帮规避 AI 检测，也不用符号拆字、谐音等办法绕过平台安全审核。去腔按三层看，顺序是架构 → 推进 → 字句，只为好读。
13. 审查通过只表示问题单与结论已验收，不等于正文已改。改正文必须另派正文（E09 或 E10）或由用户自改，且修订计划须用户确认后再动已定稿小节。连贯性档案不得为了消问题单擅改正文。

## 证据边界（简版，完整见 [evidence-boundary](references/evidence-boundary.md)）
- **官方一手**：选择篇幅界面的短篇 8 千–3 万、中篇 3 万–10 万、长篇 10 万以上；手册中的小节 2000–8000 字、中长篇仅 PC 创作、封面/创建入口/公开小节/AI 校对、中篇与长篇的申签和完结规则、金句用于推广；福利页的强势领域与「短阅读／品质短篇」定位。平台规则见 [platform-rules](references/platform-rules.md)。
- **媒体转述**：编辑在大纲、约 30%/50%/70%、初稿节点跟进；读约 1.5 万字判断写作能力；看重人物行为逻辑与关系、流畅与节奏。
- **二手**：第一人称、「」对话、导语、短段、对话占比、句长、常见拒稿原因、单元长度；彼此有分歧，一律当倾向。
- **分享页建议值，未核实**：85 分、3 轮修订、验收 KPI、10 个选题；页内「Grok / SpaceXSI Docs / App Store」标签不是盐言来源。本技能的百分制与权重是内部约定，不是平台标准。采用/未采用清单见 [share-link-notes](references/share-link-notes.md)。
- **未核实**：AI 正文政策、审核细则。**未找到**：完读率、订阅量、稿费；未在榜单页展示的阅读量、热度值、热搜值。不硬编码网传字数与审核周期；篇幅档与申签/完结门槛以官方手册和选择篇幅界面为准，并记核对日期。
- **公开榜单快照**：只记页面实际展示的排名或指标，并写来源与核对日期；口径纪律与 2026-12-21 母题观察见 [cross-platform-hot-motifs](references/cross-platform-hot-motifs.md)。未公开阅读量不得写成阅读数。

## 与同族技能的衔接
长篇连载的账本与伏笔债务表可借 long-story-craft 的做法；修订可借 short-story-craft 的修订清单与五道门步骤（五道门是读者决策链体检，不是去 AI 腔流程）；只取步骤，不照搬其平台口径（它们自己写明盐言平台规则与投稿不归它们管）。多平台调度、合规、发布包走 novel-expert-team。

## 文件索引
| 目录 | 内容 |
|---|---|
| （人读）README.md / CHANGELOG.md | 仅供仓库人类阅读；**不要**为执行任务而加载；版本以 frontmatter `metadata.version` 为准 |
| [agents/](agents/README.md) | 13 张角色卡 E00–E12 |
| [modules/](modules/quality-review.md) | topic-research · story-analysis · idea-generation · outline-design · character-design · chapter-writing · suspense-design · continuity-check · literary-editing · quality-review · submission-preparation · originality-check |
| [templates/](templates/README.md) | 项目、创意、人物、大纲与分节表、小节、审稿报告、五类连续性表、修订计划、交付清单、授权记录、拒稿复盘等 |
| [workflows/](workflows/full-creation.md) | full-creation · short-story · long-story · revision |
| [knowledge/](knowledge/README.md) | K01–K10 知识库设计与种子 |
| [references/](references/platform-rules.md) | platform-rules · evidence-boundary · review-checklist（22 条 + 拒稿自检）· quality-gates · project-layout · share-link-notes · book-analysis-method（拆书方法）· pack-supplements（资料包增补，2026-12-04）· submission-ops-and-anti-dup（防洗稿/35–42%卡点/E12红线/后台避坑，2026-12-20）· deai-checkup-and-voice（先体检后改写、50 分去 AI 味评分卡、声线保真，2026-12-20）· cross-platform-to-yanyan-rebuild（跨平台母题转盐言版重构、草稿入库门禁，2026-12-24）· story-ir-spec / stage-context-map / single-source-multi-platform（Story IR、阶段路由、单源多平台，2026-12-24）· yanyan-vs-fanqie-quality-checklist（盐言与番茄质量对照、Layer C 质量诊断，2026-12-25）· december-2026-review-lessons（12 月复盘教训：盐言拒因自检、证据分级、审核台账、读者数据口径，2026-12-26）· **cross-platform-hot-motifs（跨平台 Top 10 母题与盐言卡点改写，2026-12-21）** |
| [examples/](examples/01-intake-to-sample.md) | 接单到样章的结构样板（只示范阶段与交付物，不示范盐言正文腔） |
| scripts/ | `yanyan_lint.py` 稿件体检（含 35%–42% 试读卡点与去 AI 味红线）· `yanyan_anti_dup.py` 跨作品 0 命中防洗稿 · `yanyan_export_clean.py` 无编号小节与纯文本粘贴版导出 · `yanyan_init.py` 项目脚手架 · `yanyan_check_project.py` 项目体检（均只用 Python3 标准库）。**黑盒**：只运行、只读用法或 `--help`，不读源码；未跑写「未跑」 |

### 新增：去 AI 味先体检后改写与 50 分评分卡（v2.5.0）
- 阶段 4 修订与 `/revise` 去 AI 腔前，先跑 `python3 scripts/yanyan_lint.py <稿件或manuscript目录> --deai50-only` 出改前体检；改后用 `--voice-ref <改前稿>` 复测声线。规则见 [deai-checkup-and-voice](references/deai-checkup-and-voice.md)。
- 铁律 11 不变：审查结论仍由 P0/P1 决定，50 分评分卡只作去 AI 味的量化线索，不是通过线。

### 新增：跨平台热门母题与盐言适配（v2.6.0）
- 阶段 1 `/research`、`/ideas` 需要对照公开榜单母题、设计第一人称开篇钩子与 38%–42% 试读卡点时，读 [cross-platform-hot-motifs](references/cross-platform-hot-motifs.md)。
- 同一母题若分平台成稿，必须双稿独立重构；金句 ≤25 字、主角人设 ≤50 字、`yanyan_lint` 0 阻断。榜单只记公开口径，不把未公开阅读量写成阅读数。

### 新增：跨平台母题转盐言版与草稿入库门禁（v2.7.0）
- 把头条/番茄母题或番茄版原创稿重构为盐言版（第一人称、导语、无序号小节标题、第 3 小节末 38%–42% 付费点），或成稿要存入盐言草稿箱、发布前核对时，读 [cross-platform-to-yanyan-rebuild](references/cross-platform-to-yanyan-rebuild.md)。
- 入库只存草稿；投稿与申请签约仍须用户亲口授权（铁律 3）。

### 新增：Story IR、统一叙事门禁与单源多平台（v2.8.0）
- 阶段 2 大纲：按 [story-ir-spec](references/story-ir-spec.md) 写 Story IR（模板 `assets/story-ir-template.json`），`python3 scripts/validate_story_ir.py story_ir.json` 通过后再写。
- 阶段 3–4：`python3 scripts/unified_story_linter.py <稿件> --platform yanyan --ir story_ir.json`。检查带序号小节标题（blocking）、校准后的后台付费点仿真（非空白字符口径）、标题—核心道具、结局情绪契约、伏笔回收与卡点张力；按告警 location 定点重写对应小节。`yanyan_lint.py` 的汉字口径付费点仍可参考，后台显示以校准仿真为准。
- 按阶段加载：`python3 scripts/compile_context.py --stage <阶段>`（路由表 `references/stage-context-map.json`）。
- 同一母题要出多平台版本时：`python3 scripts/compile_platform_brief.py story_ir.json --out <目录>`，见 [single-source-multi-platform](references/single-source-multi-platform.md)。投稿与申签仍须用户亲口授权（铁律 3）。

### 新增：质量诊断与番茄对照清单（v2.9.0）
- `unified_story_linter.py` 新增 Layer C 质量诊断（`QUALITY_*`）：段长 CV 塌陷、长句偏多、成语与 AI 套话偏高、直角引号、末段旁白议论、30% 处提前揭底；番茄平台另查偏短且带序号小标题。全部 warn，不计入 score，不改变盐言带序号小节标题的 blocking 规则。
- 盐言成稿自检或番茄稿改盐言版时，读 [yanyan-vs-fanqie-quality-checklist](references/yanyan-vs-fanqie-quality-checklist.md)。该清单只在 lint_repair 与 platform_compile 阶段加载。
- 2026-12-25 番茄同批对照中，过审稿与秒拒稿的文体指标几乎相同；质量诊断只提示风险，不作拒稿结论。

### 新增：12 月复盘教训（v2.9.1）
- 盐言拒稿复盘、月度复盘、整理读者数据或关注数据时，读 [december-2026-review-lessons](references/december-2026-review-lessons.md)。其中收录 12 月盐言三篇拒因原文，并要求缺失数据写「未取得」。该文件只在 lint_repair 与 platform_compile 阶段加载。

### 新增：oh-story 盐言方法补充（v2.10.0）
- 导语之后怎么接、卡点前留底牌、重头戏四拍、高潮底牌提前落地、结尾三种偷懒收法、同一件事说了三遍、审稿补三问、去味时保住盐言卖点：见 [references/oh-story-craft-supplement.md](references/oh-story-craft-supplement.md)（改写自 oh-story）。
- 不改阶段地图、G1–G6、十维审稿、22 条清单和 38%–42% 试读卡点口径；不采用 oh-story 的平台数字。
