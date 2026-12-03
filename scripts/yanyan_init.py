#!/usr/bin/env python3
"""盐言小说项目脚手架：按 templates/ 生成一个新的 Novel-Project 目录。
用法：python3 yanyan_init.py <目标目录> <作品名> <short|medium|long> [--mystery] [--dry-run]
- 目标目录本身就是项目根（不会再套一层作品名文件夹）。
- 绝不覆盖已有文件：只要有一个目标文件已存在，就列出冲突并退出（退出码 2），一个文件都不写。
- 只用标准库。模板里的 {{TITLE}} {{FORM}} {{DATE}} {{ROLE}} 会被替换。
"""
import argparse, datetime, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TPL = HERE.parent / "templates"

FORMS = {"short": "短篇", "medium": "中篇", "long": "长篇连载"}

# 目标文件 → (模板文件, 额外替换)
BASE = {
    "project.md": ("project-template.md", {}),
    "concept.md": ("concept-template.md", {}),
    "positioning.md": ("positioning-template.md", {}),
    "style-parameters.md": ("style-parameters-template.md", {}),
    "authorization-log.md": ("authorization-log-template.md", {}),
    "golden-lines.md": ("golden-lines-template.md", {}),
    "postmortem.md": ("postmortem-template.md", {}),
    "characters/protagonist.md": ("character-template.md", {"{{ROLE}}": "主角（第一人称「我」）"}),
    "characters/antagonist.md": ("character-template.md", {"{{ROLE}}": "对立面"}),
    "characters/supporting-characters.md": ("character-template.md", {"{{ROLE}}": "关键旁人（每人一节，复制本模板）"}),
    "world/setting.md": ("world-setting-template.md", {}),
    "outline/synopsis.md": ("outline-template.md", {}),
    "outline/full-outline.md": ("outline-template.md", {}),
    "outline/section-plan.md": ("section-plan-template.md", {}),
    "continuity/story-bible.md": ("continuity/story-bible.md", {}),
    "continuity/character-state.md": ("continuity/character-state.md", {}),
    "continuity/event-timeline.md": ("continuity/event-timeline.md", {}),
    "continuity/foreshadowing.md": ("continuity/foreshadowing.md", {}),
    "continuity/information-ledger.md": ("continuity/information-ledger.md", {}),
    "continuity/world-rules.md": ("continuity/world-rules.md", {}),
    "continuity/scene-type-ledger.md": ("continuity/scene-type-ledger.md", {}),
    "review/style-checklist.md": ("style-checklist-template.md", {}),
    "review/revision-plan.md": ("revision-plan-template.md", {}),
    "delivery/delivery-checklist.md": ("delivery-checklist-template.md", {}),
}
LONG_EXTRA = {"outline/unit-plan.md": ("unit-plan-template.md", {})}
MYSTERY_EXTRA = {"continuity/clue-ledger.md": ("continuity/clue-ledger.md", {})}
KEEP_DIRS = ["manuscript", "review/section-reviews", "versions/v1"]


def main():
    ap = argparse.ArgumentParser(description="生成盐言小说项目目录（不覆盖已有文件）")
    ap.add_argument("target"); ap.add_argument("title")
    ap.add_argument("form", choices=sorted(FORMS))
    ap.add_argument("--mystery", action="store_true", help="悬疑 / 推理题材：加线索表")
    ap.add_argument("--dry-run", action="store_true", help="只列出将创建的文件")
    a = ap.parse_args()

    if not TPL.is_dir():
        sys.exit(f"找不到模板目录：{TPL}")
    plan = dict(BASE)
    if a.form in ("medium", "long"):
        plan.update(LONG_EXTRA)
    if a.mystery:
        plan.update(MYSTERY_EXTRA)

    root = Path(a.target)
    conflicts = [rel for rel in plan if (root / rel).exists()]
    for d in KEEP_DIRS:
        if (root / d / ".gitkeep").exists():
            conflicts.append(f"{d}/.gitkeep")
    if conflicts:
        print("拒绝覆盖：以下文件已存在，未写入任何文件：", file=sys.stderr)
        for c in conflicts:
            print("  - " + c, file=sys.stderr)
        sys.exit(2)

    subs = {"{{TITLE}}": a.title, "{{FORM}}": a.form + "（" + FORMS[a.form] + "）",
            "{{DATE}}": datetime.date.today().isoformat()}
    if a.dry_run:
        for rel in plan:
            print("将创建", rel)
        return
    for rel, (tpl, extra) in plan.items():
        text = (TPL / tpl).read_text(encoding="utf-8")
        for k, v in {**subs, **extra}.items():
            text = text.replace(k, v)
        dst = root / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        with open(dst, "x", encoding="utf-8") as f:   # "x"：已存在则报错，双保险
            f.write(text)
        print("创建", rel)
    for d in KEEP_DIRS:
        (root / d).mkdir(parents=True, exist_ok=True)
        with open(root / d / ".gitkeep", "x", encoding="utf-8"):
            pass
        print("创建", d + "/")
    print(f"\n完成：{len(plan)} 个文件 + {len(KEEP_DIRS)} 个目录。下一步：补 project.md，进入阶段 1 选题。")


if __name__ == "__main__":
    main()
