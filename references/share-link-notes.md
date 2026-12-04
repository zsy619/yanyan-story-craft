# 外部分享页记录：取证、采用、未采用、冲突

分享页是一份 AI 对话生成的方案（标题「盐言小说 AI 创作系统：企业级落地方案」），无引用来源。2.0.0 起按使用者的明确要求「全面优化」整合；页内的数字门槛仍一律标「分享页建议值，未核实」。

## 取证状态
- 页面只有一轮助手回答，用户提问文本未显示；使用者通过浏览器取回全文，并在对话里完整贴出过一次。个别字符可能有差，引用具体字句前以使用者原页面为准。
- 页内「Grok / SpaceXSI Docs / App Store」是引用标签，**不是可核实的盐言来源**，不当出处。

## 采用（2.0.0 状态）
| 分享页内容 | 落点 | 说明 |
|---|---|---|
| E00–E12 专家体系（1 总编 + 12 专家 + 独立审稿） | [agents/](../agents/README.md) 13 张角色卡 | 同一会话的「帽子」或独立 bot 均可；**不强制创建多个 bot**；E12 必须与写稿者分开 |
| 额外的原创性与版权风险检查流程 | [modules/originality-check.md](../modules/originality-check.md) | 人工清单，不下法律结论 |
| `skills/` 下 11 个 Skill（topic-research … submission-preparation） | [modules/](../modules/)（12 个，含 originality-check） | 以普通 .md「模块」存放，**不建嵌套 SKILL.md**（子目录里的 SKILL.md 不会被自动发现） |
| chapter-writing、quality-review 两份完整 Skill 文本 | [modules/chapter-writing.md](../modules/chapter-writing.md)、[modules/quality-review.md](../modules/quality-review.md) | 章节输出格式按盐选规则改为「小节标题 + 本节创作记录」，不用序号标题 |
| E00、E05、E11 提示词 | [chief-editor](../agents/chief-editor.md)、[story-architect](../agents/story-architect.md)、[continuity-editor](../agents/continuity-editor.md) | 保留总编 7 项回报格式、E05 的 12 项与 A–G 输出、E11 的十项检查与问题单 |
| 8 阶段工作流 | 映射到阶段 0–5（见 [workflows/full-creation.md](../workflows/full-creation.md)） | 01–02→阶段 1；03→2；04–05→3；06–07→4；08→5 |
| G1–G6 关卡 | [quality-gates.md](quality-gates.md) | 每关换成可核对标准 |
| 4 个工作流文件（full-creation、short-story、long-story、revision） | [workflows/](../workflows/full-creation.md) | 增加了长篇申签门槛与拒稿重投 |
| 模板（project、character、outline、chapter、review） | [templates/](../templates/README.md) | 扩展为 17 个模板 + 8 个连续性文件 |
| 单部小说项目目录（Novel-Project）、五类连续性记忆 | [project-layout.md](project-layout.md)、[scripts/yanyan_init.py](../scripts/yanyan_init.py) | 小节不带序号标题；`versions/` 保留 |
| K01–K10 知识库 | [knowledge/](../knowledge/README.md) | 结构与写回规则；种子只放真实材料（K01、K09、K10） |
| 12 条命令（/research … /export） | [SKILL.md](../SKILL.md) 命令表 | 另加 /init、/suspense、/originality、/check；是约定名称，非平台功能 |
| 交付包 8 项 | [submission-preparation](../modules/submission-preparation.md) | |
| 投稿注意：不硬编码网传字数与审核周期；查当前 AI 标注、版权、合同；AI 生成不等于版权或签约资格；不输入他人作品仿写 | SKILL.md 铁律、[submission-preparation](../modules/submission-preparation.md) | |
| V1.0 默认配置（原生、全题材、Markdown / Obsidian、关键节点人工确认） | [SKILL.md](../SKILL.md) 默认配置 | Obsidian 为可选同步，路径由使用者设定 |
| 总编调度规则与「先把选题→大纲→试写→正文→独立审稿→修订做稳」 | 阶段顺序、E00 | |
| 修订优先级（先逻辑动机、再节奏情绪、最后润色；不靠加反转掩盖结构问题） | [literary-editing](../modules/literary-editing.md) | |
| quality-review 的维度、P0–P3、PASS/CONDITIONAL/REJECT、问题定位五要素 | [modules/quality-review.md](../modules/quality-review.md) | 使用者明确要求百分制与统一权重；权重是内部约定 |

## 仍未采用，及原因
| 内容 | 原因 |
|---|---|
| 「综合评分达到 85 分」作 G6 通过线 | 无来源；本技能虽有内部百分制，仍不以 85 或任何分数为通过线，结论先看 P0/P1 |
| 验收 KPI（任务完成率 ≥95%、一致性 ≥95%、各类覆盖率 100% 等）作为质量或平台事实 | 分享页建议值，未核实，无来源；是系统工程指标，不是写作质量标准，也不代表能达到平台签约标准。仅可作**可选的内部工程自检**（见下） |
| 四周落地计划（第一周建专家团队 … 第四周完整作品实测） | 搭建系统的项目计划，不是写作技能内容；不作为必需步骤 |
| 创建 12 个专家 Bot / Bot 群聊 / Routine 映射作为必需 | 运行环境配置，使用者自愿；角色卡可作帽子使用。分享页自己也提醒 Skill 文件不一定能直接导入 Bot |
| 「Grok / SpaceXSI Docs / App Store」标签当作盐言来源 | 无法核实 |
| 硬编码网传投稿字数与审核周期 | 分享页自己也反对；只用官方手册数字并记核对日期 |
| 章节标题格式「第X章 章节标题」式 | 与平台小节标题规则冲突，见冲突表；改为小节标题不带序号字样 |
| 「10 个原创选题」作为默认数量 | 建议值未核实；默认 3–5 个，用户要可加到 10 个 |
| 付费模型、外部 API、独立 Web 系统 | 分享页无此内容或属搭建选项；本技能不涉及 |
| Obsidian 作为必需项 | 只是推荐配置；使用者设定路径，可选同步 |
| 「市场研究」阶段的趋势报告内容 | 采用其结构，禁止编造热度数字；只能引用可核实来源 |
| 每个专家一个 SKILL.md、skills/ 下嵌套 SKILL.md | 要求单一技能；嵌套 SKILL.md 不会被自动发现；已改为 modules/ 普通 .md |

## 可选：内部工程自检（不是质量标准，不是平台标准）
分享页的 V1.0 验收目标可在使用者**自愿**搭建多 bot 流水线时，当作内部工程自检的参考：专家任务完成率 ≥95%、小节设定一致性 ≥95%、大纲关键节点覆盖率 100%、伏笔登记覆盖率 100%、重大逻辑问题 0 个未处理、小节审查覆盖率 100%、修改记录完整率 100%。这些数字是分享页建议值，未核实；达到它们**不代表**作品能达到平台签约标准，也不进入任何关卡。

## 冲突表（分享页 vs 调研/平台规则）
| 议题 | 分享页说法 | 调研或平台规则 | 采用哪边 | 原因 |
|---|---|---|---|---|
| 小节标题格式 | 「第X章 章节标题」式 | 平台手册/矩阵：小节标题不得含「第X章/节/回」等序号字样；实战里含数字串的标题（如「五零一」「第二回」）也被拦 | 平台规则 | 官方规则优先；文件名可用顺序号，标题行不带序号字样 |
| 通过分数线 | G6 综合评分达到 85 分 | 无官方评分表；调研未找到任何盐言评分标准 | 不采用 85 分或任何分数通过线；以独立审稿 PASS + P0/P1 清零 + 清单为准。百分制与权重是内部约定，只作版本对照 | 分享页数字无来源 |
| 投稿字数 | 不要硬编码网传投稿字数；各方向不适用同一字数模板 | 官方手册与选择篇幅界面：小节 2000–8000 字；短篇 8 千–3 万、中篇 3 万–10 万、长篇 10 万以上；中长篇申签与完结各有门槛 | 官方数字，并要求投稿前核对最新手册与选择篇幅界面、记日期 | 官方一手；与分享页「别硬编码网传数字」不矛盾 |
| 风格依据 | E02 盐言风格研究专家「拆解叙事结构、人物塑造、情绪曲线」，暗示风格有可拆的规律 | 调研：盐言没有官方成文的叙事风格规范，风格细则多为二手归纳且互相矛盾 | 调研 | 风格研究只能得到「倾向」，必须标来源级别 |
| 审核周期 | 提示别硬编码 | 调研也未找到官方审核周期 | 一致 | 本技能不写审核周期 |
| AI 标注与版权 | 投稿前查平台当前要求；AI 生成不等于版权或签约资格 | 调研：AI 正文政策「未核实」 | 一致，并加「签约前问编辑」 | 两边都认为未核实 |
| 修订轮次 | 最多 3 轮，之后退回大纲 | 调研无对应规则 | 作为默认采用，标「分享页建议值，未核实」 | 是流程建议，不是平台规则；用户可调 |
| 验收 KPI | ≥95%、100% 等 | 无 | 仅作可选内部工程自检 | 无来源且与写作质量无关 |
| 平台来源 | 页内「Grok / SpaceXSI Docs / App Store」标签 | 不是盐言官方来源 | 不当出处 | 无法核实 |
| 反转处理 | 「不得通过单纯增加反转掩盖结构问题」 | 二手经验强调强反转 | 两边并用：先结构后反转 | 不冲突 |
| Skill 目录形态 | `skills/<name>/SKILL.md` 嵌套 | 单一技能根 SKILL.md 才会被发现；嵌套 SKILL.md 不会被自动发现 | 改为 `modules/*.md` | 保证加载一致 |
