#!/usr/bin/env python3
"""盐言无编号小节标题校验与纯文本整篇粘贴版导出器（纯 Python 3 标准库）。

功能：
- 剥离 <!-- 本节创作记录 --> 及后续记录区、Markdown 标题(#)、粗体(**)、斜体(*)、引用(>)、分割线(---)
- 自动校验小节标题是否含禁止的序号/数字字样；支持 --strip-numbers 自动清除前缀序号
- 输出干净纯文本整篇粘贴版（单空行分段），并做 0 Markdown 残留终检

用法：
  python3 scripts/yanyan_export_clean.py 稿件.md --out 稿件_盐言粘贴版.txt
  python3 scripts/yanyan_export_clean.py manuscript/ --out 全文_盐言粘贴版.txt --strip-numbers --json
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

HAN = re.compile(r"[\u4e00-\u9fff]")
REC = re.compile(r"^\s*<!--\s*本节创作记录")
HEADING = re.compile(r"^\s*#{1,3}\s+(.*)$")
NUM = "零〇一二三四五六七八九十百千万两0-9０-９"
NUM_PREFIX = re.compile(
    rf"^\s*(?:第[{NUM}]+[章节回卷集篇话部幕]|[（(]?[0-9０-９一二三四五六七八九十]+[）)、.．\s]+)\s*"
)
TITLE_BAD = [
    (re.compile(rf"第[{NUM}]+[章节回卷集篇话部幕]"), "含「第X章/节」序号"),
    (re.compile(r"[0-9０-９]"), "含阿拉伯数字"),
    (re.compile(r"(?:^|\s)[\(（]?[0-9一二三四五六七八九十]+[\)）、.．]"), "含开头序号"),
]
MD_RESIDUAL = [
    (re.compile(r"^\s*#{1,6}\s+", re.M), "Markdown标题(#)"),
    (re.compile(r"\*\*[^*\n]+\*\*"), "Markdown粗体(**)"),
    (re.compile(r"(?<!\*)\*[^*\n]+\*(?!\*)"), "Markdown斜体(*)"),
    (re.compile(r"^\s*>\s+", re.M), "Markdown引用(>)"),
    (re.compile(r"^\s*[-*_]{3,}\s*$", re.M), "Markdown分割线"),
    (re.compile(r"<!--.*?-->", re.S), "HTML注释"),
]


def load_source(path: Path) -> str:
    if path.is_dir():
        files = sorted(path.rglob("*.md"))
        if not files:
            sys.exit(f"目录里没有 .md 文件：{path}")
        return "\n\n".join(f.read_text(encoding="utf8") for f in files)
    return path.read_text(encoding="utf8")


def main() -> int:
    ap = argparse.ArgumentParser(description="盐言无编号小节校验与纯文本整篇粘贴版导出")
    ap.add_argument("source", help="源 .md 文件或 manuscript/ 目录")
    ap.add_argument("--out", required=True, help="输出纯文本文件路径")
    ap.add_argument("--strip-numbers", action="store_true", help="自动剥离小节标题前缀序号")
    ap.add_argument("--drop-titles", action="store_true", help="整篇纯正文模式：不保留任何小节标题行")
    ap.add_argument("--json", action="store_true", help="以 JSON 输出校验报告")
    args = ap.parse_args()

    src = Path(args.source)
    if not src.exists():
        print(f"错误：路径不存在 {src}", file=sys.stderr)
        return 2

    raw = load_source(src)
    out_blocks: list[str] = []
    title_warnings: list[dict] = []
    skip_rec = False

    for line in raw.splitlines():
        if REC.match(line):
            skip_rec = True
            continue
        if skip_rec and HEADING.match(line):
            skip_rec = False
        if skip_rec:
            continue

        s = line.strip()
        if not s or re.match(r"^[-*_]{3,}$", s):
            continue

        m = HEADING.match(s)
        if m:
            title = m.group(1).strip()
            if args.strip_numbers:
                title = NUM_PREFIX.sub("", title).strip()
            for rx, why in TITLE_BAD:
                if rx.search(title):
                    title_warnings.append({"title": title, "reason": why})
                    break
            if not args.drop_titles and title:
                out_blocks.append(title)
            continue

        s = re.sub(r"^>\s*", "", s)
        s = re.sub(r"\*\*([^*]+)\*\*", r"\1", s)
        s = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"\1", s)
        s = re.sub(r"<!--.*?-->", "", s)
        if s.strip():
            out_blocks.append(s.strip())

    cleaned = "\n\n".join(out_blocks) + "\n"
    out_path = Path(args.out)
    out_path.write_text(cleaned, encoding="utf8")

    residuals = []
    for rx, label in MD_RESIDUAL:
        found = rx.findall(cleaned)
        if found:
            residuals.append({"rule": label, "count": len(found)})

    report = {
        "source": str(src),
        "output": str(out_path),
        "han_count": len(HAN.findall(cleaned)),
        "paragraphs": len(out_blocks),
        "title_warnings": title_warnings,
        "markdown_residuals": residuals,
        "clean_passed": len(residuals) == 0 and len(title_warnings) == 0,
    }

    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(f"=== 盐言纯文本粘贴版导出：{out_path} ===")
        print(f"纯汉字：{report['han_count']} | 段落数：{report['paragraphs']} | Markdown残留：{len(residuals)} | 标题序号警告：{len(title_warnings)}")
        for w in title_warnings:
            print(f"  [标题警告] {w['title']} -> {w['reason']}")
        for r in residuals:
            print(f"  [残留] {r['rule']}: {r['count']} 处")
    return 0 if len(residuals) == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
