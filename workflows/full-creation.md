# 工作流：完整创作（阶段 0–5）

适用：从零开始写一部盐言小说（短篇、中篇、长篇连载均可）；形态差异见 [short-story](short-story.md)、[long-story](long-story.md)；只核对已有稿件或被拒后复盘见 [revision](revision.md)。

阶段与分享页 8 阶段的对应：01 市场研究、02 选题策划 → 阶段 1；03 故事架构 → 阶段 2；04 试写验证、05 正文创作 → 阶段 3；06 专业审查、07 多轮修订 → 阶段 4；08 投稿准备 → 阶段 5。

| 阶段 | 角色（帽子） | 模块 | 产出 | 用户确认点 | 关卡 |
|---|---|---|---|---|---|
| 0 接单与形态 | E00 | — | `project.md` | 形态与授权范围 | — |
| 1 选题 | E01、E02、E03、E04 | [topic-research](../modules/topic-research.md)、[story-analysis](../modules/story-analysis.md)、[idea-generation](../modules/idea-generation.md) | `concept.md`、`positioning.md` | 选题 | G1 |
| 2 大纲 | E05、E06、E07（悬疑加 E08） | [outline-design](../modules/outline-design.md)、[character-design](../modules/character-design.md)、[suspense-design](../modules/suspense-design.md) | `characters/`、`outline/`、`continuity/` 初始化 | 大纲 | G2 |
| 3 制作 | E09、E10、E11、E12 | [chapter-writing](../modules/chapter-writing.md)、[continuity-check](../modules/continuity-check.md)、[literary-editing](../modules/literary-editing.md) | `manuscript/`、连续性记忆、`golden-lines.md` | 样章语感 | G3、G4 |
| 4 核对与修订 | E10、E11、E12（悬疑加 E08） | [quality-review](../modules/quality-review.md)、[literary-editing](../modules/literary-editing.md) | `review/`、`versions/` | 完稿 | G5、G6 |
| 5 交付与投稿前闸门 | E00、E12 | [submission-preparation](../modules/submission-preparation.md)、[originality-check](../modules/originality-check.md) | `delivery/`、`authorization-log.md` | 投稿授权 | — |

关卡标准、不通过处理：[references/quality-gates.md](../references/quality-gates.md)。确认前一律标「草案」。每次回报用总编的 7 项格式（[chief-editor](../agents/chief-editor.md)）。

---
## 阶段 0：接单与形态判定
**入口**：用户提出写 / 改盐言小说，或交来一份稿子。先用 `scripts/yanyan_init.py` 建项目目录（`/init`）。
1. 问清（缺什么问什么，一次问完）：新写还是改稿；想投的形态；已有字数；是否已被拒过及拒稿原文。
2. 判形态，规则见 [platform-rules](../references/platform-rules.md)：
   - 短篇：一次读完，一个核心事件，一个情绪闭环。
   - 中篇：须完稿，且字数超过平台手册的中篇下限（以最新手册为准）。
   - 长篇连载：可未完结申签（手册写字数须满一定下限），完结另有字数下限；小节 2000–8000 字。
3. 题材粗筛：对照官方强势领域（言情、婚姻、校园、亲情、家庭、现实社会、脑洞、职场）；不在列表的（如男频体育、纯升级流）要提前告知风险，由用户决定。
4. 分工检查：纯文学短篇 → 转 short-story-craft；别的平台长篇 → 转 long-story-craft；要平台爆款套路的短平快稿 → 转 story-short-write（见 [SKILL.md](../SKILL.md) 兄弟技能）。

**产出**：`project.md`（形态、目标字数、小节数估算、题材、已有材料、拒稿史、授权范围）。
**出口**：形态已定；字数与小节规则已核对到最新手册（记下核对日期）；题材风险已告知用户。过不了：回去问用户，不猜。

## 阶段 1：选题
研究（可选，只用可核实来源）→ 候选 3–5 个 → 打分 → 简介与书名草案。细则见 [idea-generation](../modules/idea-generation.md)。
**G1**：选定一个；钩子一句话能说清；情绪内核唯一；主消费点只有一条，篇幅匹配写明依据（阶段性变化够不够，形态字数按 platform-rules）；题材在强势领域内，或用户明知风险仍要；没有任何编造的数字。**用户确认选题。**

## 阶段 2：大纲
人物 → 情感线 → 反转 → 单元闭环 → 结局 → 分节表。细则见 [outline-design](../modules/outline-design.md)。同时初始化 `continuity/`（故事圣经、伏笔登记）。可先对大纲做独立审查（[quality-review](../modules/quality-review.md)）。
**G2**：逐条打勾标准见 outline-design。**用户确认大纲**（长篇建议大纲先给用户或编辑看；盐言编辑在大纲阶段会跟进，来源为媒体转述）。

## 阶段 3：制作（正文）
- **3a 样章（G3）**：写 1 个小节（长篇可到前 3 小节）→ 记录语感参数 → E12 独立审样章 → 用户确认语感。
- **3b 逐小节（G4）**：读档 → 写 → 填本节创作记录 → 更新五类连续性记忆 → E11 问题单 → 每单元跑 lint → 存版本。中断后续写时，读档须写清断在哪一节、未还的债、已作废的计划（无则写无）。每小节过 G4。
细则见 [chapter-writing](../modules/chapter-writing.md)。

## 阶段 4：核对与修订
**入口**：正文（或已有稿件）整体可读。已有稿件可直接从这里进。
1. 机器体检：`python3 scripts/yanyan_lint.py <稿件文件或 manuscript 目录>`，得到小节字数、对话占比、标题序号字样、碎句比。提示只是线索，附进审稿报告，不代替通读。碰巧相同的命中标「假阳性」，不记 AI 腔；脚本未跑通写「未跑通」，不得写成通过，也不得单凭扫描授权改写。去 AI 腔按架构 → 推进 → 字句，只为好读。
2. 22 条风格对照清单（[review-checklist](../references/review-checklist.md)；填写用 [style-checklist-template](../templates/style-checklist-template.md)）：逐条填「盐言侧倾向 → 稿件现状（小节、引文、统计）→ 判定 → 改法」。清单是风格证据，不是独立结论。
3. 拒稿原因自检（同一模板内）。
4. 小节标题序号字样扫描：平台会拦下含数字 / 序号字样的标题（例如「五零一」「第二回」）；含阿拉伯数字、中文数字串、「第X章/节/回」都改。可用 `scripts/yanyan_check_project.py`。
5. 连贯性全稿检查（[continuity-check](../modules/continuity-check.md)）。
6. 去 AI 腔（[literary-editing](../modules/literary-editing.md)）。
7. 字数与小节长度核对：总字数、每节字数、小节数，和平台后台显示对得上。
8. 读前 1.5 万字模拟编辑：只读开头约一万五千字，问「想不想继续读」，写三句话理由。
9. **独立质量审查**（另开一轮，E12）：[quality-review](../modules/quality-review.md)。

**修订循环**：见 [literary-editing](../modules/literary-editing.md) 与 [revision](revision.md)。
**G5**：22 条里没有「不符合」未处理（改，或写明保留理由并由用户认可）；标题扫描零命中；字数与小节数一致；前 1.5 万字模拟为「想读」；独立审稿无 P0。
**G6**：独立审稿 PASS，P0/P1 清零。结论由严重度规则判定，不以综合评分或任何分数线为准。
没过：CONDITIONAL 则修订后复审；REJECT 退回阶段 2；其余回阶段 3 改，改完重跑本阶段。**用户确认完稿。**

## 阶段 5：交付与投稿前闸门
**入口**：已过 G5、G6。按 [submission-preparation](../modules/submission-preparation.md) 做：一致性核对 → 交付包 8 项 → 原创性与版权风险检查（人工）→ 投稿前核对平台当前要求 → **授权闸门**（作品名、动作、字数、小节数、已知风险发给用户，等亲口授权）。
平台操作遇到实名、付款、扫码、验证码：停，回报。
**出口**：一致性核对全绿；授权已记录；没有未处理的实名、付款提示。
