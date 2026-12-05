# 项目目录与记忆模板（Novel-Project）

来源：分享页「单部小说的记忆结构」，已按盐选术语改造：**小节**文件名可带顺序号，**小节标题不得带序号字样**；版本放 `versions/`。目录由 [scripts/yanyan_init.py](../scripts/yanyan_init.py) 一键生成，用 [scripts/yanyan_check_project.py](../scripts/yanyan_check_project.py) 体检。**只在使用者项目里建，不写进技能库。**

```
<项目根>/
├── project.md                 项目基本信息：形态、字数目标、题材、拒稿史、授权范围、确认点
├── concept.md                 核心创意：选题卡、候选卡、简介草案、研究摘要
├── positioning.md             题材与读者定位
├── style-parameters.md        语感参数（样章后记录）
├── authorization-log.md       授权记录（只记用户亲口授权）
├── golden-lines.md            金句清单
├── postmortem.md              拒稿复盘
│
├── characters/
│   ├── protagonist.md  antagonist.md  supporting-characters.md
├── world/
│   └── setting.md             （时间线与规则表在 continuity/）
├── outline/
│   ├── synopsis.md  full-outline.md
│   ├── section-plan.md        分节表（每行一个小节）
│   └── unit-plan.md           单元表（中篇、长篇）
│
├── manuscript/                每小节一个文件；文件名可带顺序号，标题行不带序号字样
│   ├── section-001-<简短标题>.md
│   └── …
│
├── continuity/
│   ├── story-bible.md         已确认的设定、人物、规则（已确认即不擅改）
│   ├── character-state.md     人物状态表
│   ├── event-timeline.md      事件时间线
│   ├── foreshadowing.md       伏笔登记表
│   ├── information-ledger.md  信息知情表
│   ├── world-rules.md         世界规则表
│   ├── clue-ledger.md         线索表（仅悬疑）
│   └── scene-type-ledger.md   场面类型账（防程序性重复，本技能新增）
│
├── review/
│   ├── section-reviews/       小节审查
│   ├── style-checklist.md     22 条风格对照 + 拒稿自检
│   ├── review-report-*.md     独立审稿报告（每次一份，随被审版本）
│   └── revision-plan.md       修订计划与修改前后对比
│
├── versions/                  v1/ v2/ final/，每次修订另存，不覆盖
└── delivery/
    ├── delivery-checklist.md  交付包清单与一致性核对
    └── originality-check.md   原创性与版权风险检查（人工）
```

## 五类连续性记忆（逐类必建，长篇尤其）
1. 人物状态表 `continuity/character-state.md`
2. 事件时间线 `continuity/event-timeline.md`
3. 伏笔登记表 `continuity/foreshadowing.md`
4. 信息知情表 `continuity/information-ledger.md`（例：悬疑里，凶手不能知道尚未被发现的证据，主角不能提前使用尚未获得的信息）
5. 世界规则表 `continuity/world-rules.md`

## 小节文件与「本节创作记录」
格式见 [templates/section-template.md](../templates/section-template.md)。创作记录放在小节文件末尾的标记区，**不进入投稿正文**：体检脚本会自动忽略，导出时删除。

## 写作前读档
项目信息、核心创意、故事圣经、人物档案、事件时间线、分节表、伏笔登记表、语感参数、上一小节正文与摘要。缺关键资料，不擅改已确认设定。
中断后续写时，读档须另写清三项（可放在交接说明里，不进投稿正文）：断在哪一节；未还的债（窗口内到期的伏笔）；已作废的计划（无则写无）。缺一项先补读档，再写下一节。跨节时间与在场人物记在事件时间线，知情范围记在信息知情表；不另建转场账。

## 与知识库 K01–K10 的关系
单部作品的事实基准在本目录；跨作品的长期资产在 [knowledge/](../knowledge/README.md)：
- K09 审稿标准 → [modules/quality-review.md](../modules/quality-review.md)、[review-checklist.md](review-checklist.md)、[quality-gates.md](quality-gates.md)
- K10 经验复盘 → [knowledge/K10-lessons/lessons.md](../knowledge/K10-lessons/lessons.md) 与项目内 `postmortem.md`
- K01 盐言风格 → [evidence-boundary.md](evidence-boundary.md)、[knowledge/K01-yanyan-style/](../knowledge/K01-yanyan-style/README.md)
- K05–K08 人物、世界、情节、项目 → 本目录的 `characters/`、`world/`、`continuity/` 经提炼后写回
- K02 案例、K03 方法、K04 创意：使用者自建；案例拆解不得保存他人正文
- 不采用 Obsidian 作为必需项；使用者愿意时可同步，路径由使用者设定
