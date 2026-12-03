# agents/ 角色卡索引

13 张角色卡（E00–E12）取自分享页的「1 个总编 + 12 个专家」设计，改造为本技能内的**角色卡**：同一执行者按阶段戴不同的帽子，或拆成独立 bot，由使用者决定。本技能**不要求**创建多个 bot，分享页的「第一周创建 12 个专家 Bot」不作为必需项。

| 编号 | 角色卡 | 阶段 | 模块 | 关卡 |
|---|---|---|---|---|
| E00 | [chief-editor.md](chief-editor.md) 首席总编 | 全程 | — | 守 G1–G6 |
| E01 | [market-researcher.md](market-researcher.md) 市场研究 | 1 | [topic-research](../modules/topic-research.md) | G1 输入 |
| E02 | [style-analyst.md](style-analyst.md) 盐言风格研究 | 1 | [topic-research](../modules/topic-research.md) | G1 输入 |
| E03 | [story-analyst.md](story-analyst.md) 作品拆解 | 1 | [story-analysis](../modules/story-analysis.md) | G1 输入 |
| E04 | [idea-planner.md](idea-planner.md) 创意选题 | 1 | [idea-generation](../modules/idea-generation.md) | G1 |
| E05 | [story-architect.md](story-architect.md) 故事架构 | 2 | [outline-design](../modules/outline-design.md) | G2 |
| E06 | [character-designer.md](character-designer.md) 人物塑造 | 2 | [character-design](../modules/character-design.md) | G2 |
| E07 | [plot-designer.md](plot-designer.md) 情节设计 | 2 | [outline-design](../modules/outline-design.md) | G2 |
| E08 | [mystery-expert.md](mystery-expert.md) 悬疑推理（仅悬疑） | 2、4 | [suspense-design](../modules/suspense-design.md) | G2、G5 |
| E09 | [novelist.md](novelist.md) 正文作家 | 3 | [chapter-writing](../modules/chapter-writing.md) | G3、G4 |
| E10 | [literary-editor.md](literary-editor.md) 文学润色 | 3、4 | [literary-editing](../modules/literary-editing.md) | G4、G5 |
| E11 | [continuity-editor.md](continuity-editor.md) 连贯性审查 | 3、4 | [continuity-check](../modules/continuity-check.md) | G4、G5 |
| E12 | [quality-reviewer.md](quality-reviewer.md) 质量评审 | 3、4 | [quality-review](../modules/quality-review.md) | G3、G5、G6 |

另有独立的**原创性与版权风险检查**流程：[modules/originality-check.md](../modules/originality-check.md)，由 E12 发起、人工完成，不等同于文字相似度检查。

## 每张角色卡的统一结构
职责 · 必读输入 · 必须输出（结构化模板）· 禁止事项 · 交接对象 · 运行方式。每个专家都必须输出结构化结果，不能只给一段泛泛的建议。

## 协作链
总编接收需求 → E01/E02/E03 研究 → E04 选题 → E05/E06/E07（悬疑加 E08）设计 → E09 试写与正文 → E11 连贯性 → E10 编辑 → E12 独立评审 → 总编决定通过、返修或重新策划。

## 独立性规则
- E12 与写稿者必须分开会话或分开 bot；写稿的人不给自己打分。
- 悬疑专家只在悬疑类题材启用。
- 未采用：分享页的实施计划（四周搭建、创建 12 个专家 Bot）；见 [references/share-link-notes.md](../references/share-link-notes.md)。
