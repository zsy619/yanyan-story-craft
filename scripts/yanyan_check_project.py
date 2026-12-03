#!/usr/bin/env python3
"""盐言小说项目体检（只读）。
用法：python3 yanyan_check_project.py <项目目录> [--strict]
检查：
  1. 必需文件是否缺失（缺失 = 错误）
  2. 连续性表是否为空（已有正文却是空表 = 警告；尚无正文 = 提示）
  3. manuscript/ 里小节标题是否含序号字样（含 = 错误）
  4. 模板占位符 {{...}} 是否残留（警告）；小节汉字数是否在 2000–8000（警告）
退出码：0 无错误；1 有错误（--strict 时警告也算）；2 目录不存在。只用标准库。
"""
import argparse, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import yanyan_lint as L

REQUIRED = [
    "project.md", "concept.md", "outline/section-plan.md", "authorization-log.md",
    "continuity/story-bible.md", "continuity/character-state.md", "continuity/event-timeline.md",
    "continuity/foreshadowing.md", "continuity/information-ledger.md", "continuity/world-rules.md",
]
TABLES = ["continuity/character-state.md", "continuity/event-timeline.md", "continuity/foreshadowing.md",
          "continuity/information-ledger.md", "continuity/world-rules.md",
          "continuity/clue-ledger.md", "continuity/scene-type-ledger.md"]
HEAD = re.compile(r"^#{1,2}\s+(.*)")


def data_rows(text):
    """返回表格数据行数（排除表头与分隔行；全空单元格不算）。None = 没有表格。"""
    rows = [ln.strip() for ln in text.splitlines() if ln.strip().startswith("|")]
    if len(rows) < 2:
        return None
    n = 0
    for r in rows[2:]:
        cells = [c.strip() for c in r.strip("|").split("|")]
        if any(c for c in cells):
            n += 1
    return n


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project"); ap.add_argument("--strict", action="store_true")
    a = ap.parse_args()
    root = Path(a.project)
    if not root.is_dir():
        print(f"目录不存在：{root}"); sys.exit(2)

    errors, warns, infos = [], [], []
    req = list(REQUIRED)
    proj = root / "project.md"
    if proj.exists():
        m = re.search(r"形态：\s*(short|medium|long)", proj.read_text(encoding="utf-8"))
        if m and m.group(1) in ("medium", "long"):
            req.append("outline/unit-plan.md")
    for rel in req:
        if not (root / rel).is_file():
            errors.append(f"缺少必需文件：{rel}")

    ms_dir = root / "manuscript"
    sections = sorted(ms_dir.glob("*.md")) if ms_dir.is_dir() else []
    if not ms_dir.is_dir():
        errors.append("缺少目录：manuscript/")

    # 连续性表
    for rel in TABLES:
        f = root / rel
        if not f.is_file():
            continue
        n = data_rows(f.read_text(encoding="utf-8"))
        if n is None:
            warns.append(f"{rel}：没有表格")
        elif n == 0:
            (warns if sections else infos).append(
                f"{rel}：空表" + ("（已有正文，请补记）" if sections else "（尚无正文，正常）"))

    # 小节标题与字数
    total_titles = 0
    for f in sections:
        text = f.read_text(encoding="utf-8")
        body = L.strip_records(text)
        titles = [m.group(1).strip() for ln in body.splitlines() if (m := HEAD.match(ln))]
        if not titles:
            warns.append(f"manuscript/{f.name}：没有标题行（# 小节标题）")
        for t in titles:
            total_titles += 1
            for rx, why in L.TITLE_BAD:
                if rx.search(t):
                    errors.append(f"manuscript/{f.name}：标题「{t}」含{why}")
                    break
            if "{{" in t:
                warns.append(f"manuscript/{f.name}：标题仍是占位符")
        han = len(L.HAN.findall(body))
        if han < 2000 or han > 8000:
            warns.append(f"manuscript/{f.name}：汉字数 {han}，不在 2000–8000（以最新手册为准）")

    # 残留占位符
    for f in root.rglob("*.md"):
        rel = f.relative_to(root)
        if rel.parts[0] == "manuscript":
            continue
        if "{{" in f.read_text(encoding="utf-8"):
            warns.append(f"{rel}：仍有 {{{{…}}}} 占位符")

    print(f"项目：{root}")
    print(f"小节文件 {len(sections)} 个；标题 {total_titles} 个")
    for lab, arr in (("错误", errors), ("警告", warns), ("提示", infos)):
        print(f"{lab} {len(arr)}")
        for x in arr:
            print(f"  [{lab}] {x}")
    bad = errors or (a.strict and warns)
    print("结果：" + ("未通过" if bad else "通过（警告与提示只是线索，不是判决）"))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
