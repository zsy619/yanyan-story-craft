# yanyan-story-craft · 盐言小说全流程技能（v2.6.0）

面向盐言故事（知乎盐选）的小说创作技能：从接单判形态、市场与风格研究、选题、大纲与分节表、小节正文，到连贯性检查、去 AI 腔、独立质量审查、交付包与投稿前闸门、拒稿复盘与重投。整套是**一个技能**：根目录只有一个 `SKILL.md`（总路由），其余都是它链接的普通 Markdown 与脚本。

## 它不是什么
- 不是「输入提示词、生成小说」的一次性生成器：按阶段走，有关卡，有创作记忆，创作与审稿分离。
- 不保证过稿或签约；不编造热度、完读率、稿费或未公开阅读量（查不到就写「未找到」）。公开榜单只记页面实际展示的排名或指标，口径见 [cross-platform-hot-motifs](references/cross-platform-hot-motifs.md)。
- 不替你发布、申请签约、重投：这些动作必须你亲口授权；遇到实名、付款、扫码、验证码就停手。
- 盐言没有官方成文的叙事风格规范，风格建议一律标来源级别，只当「倾向」。

## 目录结构
```
yanyan-story-craft/
├── SKILL.md                  总路由：默认配置、阶段地图、关卡、命令表、铁律、文件索引
├── README.md                 本文件
├── CHANGELOG.md              版本记录与 1.x → 2.0.0 迁移表
├── agents/                   13 张角色卡 E00–E12（总编 + 12 专家，含独立审稿）
├── modules/                  12 个模块：研究、拆解、选题、大纲、人物、正文、悬疑、连贯性、润色、质量审查、投稿准备、原创性检查
├── templates/                项目、创意、人物、大纲、分节表、小节、审稿报告、修订计划、交付清单、授权记录、拒稿复盘 + continuity/ 连续性表
├── workflows/                full-creation · short-story · long-story · revision
├── knowledge/                K01–K10 知识库设计（K01、K09、K10 有种子内容）
├── references/               platform-rules · evidence-boundary · review-checklist · quality-gates · project-layout · share-link-notes · cross-platform-hot-motifs
└── scripts/
    ├── yanyan_lint.py            稿件体检：小节字数、对话占比、标题序号字样、碎句比
    ├── yanyan_init.py            生成新项目目录（不覆盖已有文件）
    └── yanyan_check_project.py   项目体检：缺失文件、空连续性表、小节标题序号字样
```

## 安装
1. 把整个 `yanyan-story-craft/` 文件夹放进你的 Agent 技能目录（保持文件夹名与 SKILL.md 里的 `name` 一致）。
2. 保证根目录有 `SKILL.md`；`agents/`、`modules/` 等子目录不含 SKILL.md，它们靠根 SKILL.md 的链接被读取。
3. 脚本只需要 Python 3 标准库，无需安装依赖。
4. 可选：把 `knowledge/` 的结构同步到你自己的 Obsidian 或其他 Markdown 知识库；路径由你设定，本技能不写死。

## 快速开始（以一部现实悬疑短篇为例，内容均为示意）
**你**：帮我写一部现实悬疑题材的盐言短篇，主题是家庭秘密和人性选择。

1. **/init**（阶段 0）：总编判形态为短篇，运行
   `python3 scripts/yanyan_init.py ~/novels/my-story 作品名 short --mystery`
   得到项目目录（`project.md`、`concept.md`、`continuity/` 等）。总编用 7 项格式回报：阶段、任务、执行专家、已完成、待解决、下一步、是否需要你确认。
2. **/research → /ideas**（阶段 1）：研究只用可核实来源并标级别；给 3–5 个候选与打分、简介草案。**等你确认选题**（G1）。
3. **/outline /characters /suspense**（阶段 2）：人物、情感曲线、反转表（每个反转有前置线索）、分节表、线索表、逻辑风险清单。**等你确认大纲**（G2）。
4. **/sample**（阶段 3a）：写开篇小节作语感样章，记录语感参数，由独立审稿读样章。**等你确认语感**（G3）。
5. **/write /continuity**（阶段 3b）：逐小节写，填「本节创作记录」，更新五类连续性表，出连贯性问题单（G4）。小节标题不带序号字样，文件名可以带。
6. **/review /revise**（阶段 4）：`python3 scripts/yanyan_lint.py my-story/manuscript` 体检 → 22 条清单 → 去 AI 腔 → 另开会话做独立质量审查（十维评分、P0–P3、PASS/CONDITIONAL/REJECT）→ 最小必要修订 → 复审（G5、G6）。**等你确认完稿**。
7. **/export**（阶段 5）：一致性核对、交付包 8 项、人工原创性与版权风险检查。需要投稿、申签或重投时，我会先发「作品、动作、字数与小节数、已知风险」给你，**等你亲口回复「同意…」**才动平台。
8. 随时可用 `python3 scripts/yanyan_check_project.py my-story` 看缺什么。

## 常用入口
| 你想做 | 读哪里 |
|---|---|
| 完整写一部 | [workflows/full-creation.md](workflows/full-creation.md) |
| 写长篇连载（申签门槛、单元闭环、记忆管理） | [workflows/long-story.md](workflows/long-story.md) |
| 审稿、改稿、被拒后重投 | [workflows/revision.md](workflows/revision.md)、[modules/quality-review.md](modules/quality-review.md) |
| 查平台规则与证据级别 | [references/platform-rules.md](references/platform-rules.md)、[references/evidence-boundary.md](references/evidence-boundary.md) |
| 对照跨平台热门母题做盐言选题与卡点 | [references/cross-platform-hot-motifs.md](references/cross-platform-hot-motifs.md) |
| 全部命令与角色 | [SKILL.md](SKILL.md)、[agents/README.md](agents/README.md) |

## 约定
- 盐选称「小节」；小节 2000–8000 字（官方手册口径，投稿前以最新手册为准并记核对日期）。外部「知乎短篇」3k–15k 字数带与官方篇幅档冲突，不采用，只认 [platform-rules](references/platform-rules.md)。
- 审稿评分（百分制、十维权重）是本技能内部约定，用于同一审稿者的版本对比；审查结论先看 P0/P1，不以分数线为准。
- 通用技能库里不放任何具体作品名、作品号、账号或私人路径。

2027-01-01 升级至 2.10.0：据 oh-story 萃取，新增 [references/oh-story-craft-supplement.md](references/oh-story-craft-supplement.md)（导语续接、卡点前留底牌、重头戏四拍、结尾收法、审稿补三问等）；详见 [CHANGELOG.md](CHANGELOG.md)。
