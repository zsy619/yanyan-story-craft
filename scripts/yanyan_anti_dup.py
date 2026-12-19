#!/usr/bin/env python3
"""盐言 100% 原创重构防洗稿自动化避重检查（纯 Python 3 标准库，只读）。

扫描既有作品目录（.md / .txt），核验新稿的人名、地名、职业、核心设定词、关键数字/时间线是否做到 0 命中。

用法：
  python3 scripts/yanyan_anti_dup.py --corpus-dir /workspace/stories --terms "乔知宁,槐州市,质检员,86万" --exclude /workspace/stories/当前作品
  python3 scripts/yanyan_anti_dup.py --corpus-dir /workspace/stories --terms-file ./设定避重词表.txt --json
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


def is_excluded(fp: Path, excludes: list[Path]) -> bool:
    r = fp.resolve()
    for ex in excludes:
        try:
            r.relative_to(ex)
            return True
        except ValueError:
            if r == ex:
                return True
    return False


def main() -> int:
    ap = argparse.ArgumentParser(description="盐言跨作品人名/地名/设定/时间线 0 命中避重检查")
    ap.add_argument("--corpus-dir", required=True, help="既有作品库根目录")
    ap.add_argument("--terms", default="", help="逗号/空格分隔的待查词（人名,地名,职业,设定词,数字）")
    ap.add_argument("--terms-file", default=None, help="每行一个待查词的文本文件（支持 # 注释）")
    ap.add_argument("--exclude", action="append", default=[], help="排除当前作品目录或文件（可多次传参）")
    ap.add_argument("--max-hits-per-term", type=int, default=5, help="每词最多展示命中数")
    ap.add_argument("--json", action="store_true", help="以 JSON 输出")
    args = ap.parse_args()

    corpus = Path(args.corpus_dir)
    if not corpus.exists():
        print(f"错误：目录不存在 {corpus}", file=sys.stderr)
        return 2

    terms = [t.strip() for t in re.split(r"[,，\s]+", args.terms) if t.strip()]
    if args.terms_file:
        tf = Path(args.terms_file)
        if not tf.exists():
            print(f"错误：词表文件不存在 {tf}", file=sys.stderr)
            return 2
        for ln in tf.read_text(encoding="utf8").splitlines():
            s = ln.strip()
            if s and not s.startswith("#"):
                terms.append(s)
    terms = list(dict.fromkeys(terms))
    if not terms:
        print("错误：请通过 --terms 或 --terms-file 至少提供一个待查词", file=sys.stderr)
        return 2

    excludes = [Path(e).resolve() for e in args.exclude]
    hits: dict[str, list[dict]] = {t: [] for t in terms}
    scanned = 0

    for ext in ("*.md", "*.txt"):
        for fp in sorted(corpus.rglob(ext)):
            if is_excluded(fp, excludes):
                continue
            try:
                text = fp.read_text(encoding="utf8", errors="ignore")
            except OSError:
                continue
            scanned += 1
            for lineno, line in enumerate(text.splitlines(), 1):
                for t in terms:
                    if t in line and len(hits[t]) < args.max_hits_per_term:
                        hits[t].append({
                            "file": str(fp),
                            "line": lineno,
                            "excerpt": line.strip()[:80],
                        })

    collisions = {k: v for k, v in hits.items() if v}
    total_hits = sum(len(v) for v in collisions.values())
    result = {
        "corpus_dir": str(corpus),
        "scanned_files": scanned,
        "terms_checked": len(terms),
        "collision_terms": len(collisions),
        "total_hits": total_hits,
        "passed_zero_collision": total_hits == 0,
        "hits": collisions,
    }

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        status = "通过（全库 0 命中）" if total_hits == 0 else f"未通过（{len(collisions)} 词撞车，共 {total_hits} 处）"
        print(f"=== 盐言跨作品避重报告：{status} ===")
        print(f"扫描目录：{corpus} | 文件数：{scanned} | 待查词：{len(terms)}")
        for term, items in collisions.items():
            print(f"  [撞车] {term} ({len(items)} 处展示)：")
            for it in items:
                print(f"    - {it['file']}:{it['line']} | {it['excerpt']}")
    return 0 if total_hits == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
