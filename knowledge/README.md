# knowledge/ 知识库设计（K01–K10）

分享页提出 10 类长期知识库。本目录给出**结构、命名与写回规则**，并只在有真实材料处放种子内容（K01、K09、K10）；其余是空结构。

## 重要边界
- 技能目录里的 `knowledge/` 是**种子与规范**。使用者自己的积累（案例、人物资产等）放在使用者设定的知识库路径里，**路径由使用者设定，本技能不写死**；可同步到 Obsidian（Markdown 文件夹即可），也可只放在项目文件里。
- 单部作品的记忆在项目目录（见 [references/project-layout.md](../references/project-layout.md)），不是知识库。K05–K08 是跨作品的可复用资产。
- 不保存他人作品正文；不放书名、作品号、账号；不放任何编造的市场数字。

## 索引
| 库 | 目录 | 保存内容 | 种子 |
|---|---|---|---|
| K01 盐言风格库 | [K01-yanyan-style](K01-yanyan-style/README.md) | 叙事规律、题材特征（带级别） | 有：[style-evidence.md](K01-yanyan-style/style-evidence.md) |
| K02 作品案例库 | [K02-cases](K02-cases/README.md) | 公开作品拆解（不存正文） | 空 |
| K03 创作方法库 | [K03-methods](K03-methods/README.md) | 开篇、反转、情绪曲线等手法 | 空 |
| K04 题材创意库 | [K04-ideas](K04-ideas/README.md) | 选题、故事创意 | 空 |
| K05 人物资产库 | [K05-characters](K05-characters/README.md) | 人物设定、关系模式 | 空 |
| K06 世界观库 | [K06-worldbuilding](K06-worldbuilding/README.md) | 时间、地点、规则 | 空 |
| K07 情节资产库 | [K07-plot-assets](K07-plot-assets/README.md) | 小节事件、伏笔、线索模式 | 空 |
| K08 作品项目库 | [K08-projects](K08-projects/README.md) | 项目索引（大纲、正文、修改稿位置） | 空 |
| K09 审稿标准库 | [K09-review-standards](K09-review-standards/README.md) | 评分规则、检查清单 | 有：[review-standards.md](K09-review-standards/review-standards.md) |
| K10 经验复盘库 | [K10-lessons](K10-lessons/README.md) | 修改经验、成功与失败案例 | 有：[lessons.md](K10-lessons/lessons.md) |

## 命名
目录用 `Kxx-英文短名`；条目文件用 `类型-日期或主题.md`（日期 YYYYMMDD）；每个库根有 README.md 说明用途。

## 每个项目结束后的写回（总编负责）
1. 复盘（含被拒、被通过、被要求修改的反馈）写入 **K10**：先写 `postmortem-YYYYMMDD.md`，再把通用教训追加到 `lessons.md`（去书名、作品号、账号）。
2. 风格研究的新结论写入 **K01**（带来源级别与日期；与旧条目冲突并列保留）。
3. 被审稿修订过的标准同步到 **K09**，并更新 `modules/quality-review.md`、`references/review-checklist.md`。
4. 未被选中的选题写入 **K04**；可复用的手法、人物、设定、情节资产分别入 K03、K05、K06、K07。
5. 项目索引写入 **K08**（目录位置，不复制正文）。
6. 公开作品拆解只入 K02 的抽象结论。
