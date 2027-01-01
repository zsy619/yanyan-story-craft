# 按写作阶段的最小上下文路由表（yanyan-story-craft）

机器可读版本：`references/stage-context-map.json`。用 `python3 scripts/compile_context.py --all` 查看每阶段加载字符数与相对全量的压缩比。

| 阶段 | 做什么 | 加载 |
|---|---|---|
| ideation | 形态判定、开工确认、选题 | SKILL.md 何时用/开工确认/默认配置、topic-research、idea-generation、盐言母题法则 |
| outline_ir | 大纲、人物、悬念、写 Story IR | outline-design、character-design、suspense-design、story-ir-spec、选题与卡点清单 |
| draft_beat | 按小节写正文 | chapter-writing、workflows/short-story |
| lint_repair | 连续性、文笔修订、独立审稿 | continuity-check、literary-editing、quality-review 严重程度、quality-gates、deai-checkup-and-voice、拒稿自检 |
| platform_compile | 单源生成盐言任务单 / 跨平台重构 | single-source-multi-platform、cross-platform-to-yanyan-rebuild、35%–42% 卡点计算 |
| export | 交付与投稿前检查 | submission-preparation、后台实操避坑 |

原则：每个阶段只读该阶段需要的文件或小节；不删任何既有文件，功能不变。路由表只决定「先读什么」，用户明确要求时仍可加载其他参考。

## 质量清单的加载阶段（2.9.0）

- `references/yanyan-vs-fanqie-quality-checklist.md` 只在 lint_repair（跑门禁、定点返工）和 platform_compile（平台适配）两个阶段加载；其他阶段不加载，避免膨胀上下文。
- Layer C 质量诊断全部是 warn，只提示风险，不是拒稿判定。

## 12 月复盘教训的加载阶段（2.9.1）

- `references/december-2026-review-lessons.md` 只在 lint_repair 和 platform_compile 两个阶段加载。

## oh-story 盐言方法补充的加载阶段（2.10.0）

- `references/oh-story-craft-supplement.md` 在 draft_beat（按小节写正文）和 lint_repair（修订与审稿）两个阶段加载。
