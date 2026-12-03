#!/usr/bin/env python3
"""盐言稿件体检（只读）：小节字数、对话占比、标题序号字样、碎句比。
用法：python3 yanyan_lint.py 稿件.md|稿件目录 [--min 2000] [--max 8000]
约定：一个小节 = 以「# 」或「## 」开头的标题行 + 其后正文。无标题则整篇算一节。
给目录时，按文件名排序读取其中所有 .md（如项目的 manuscript/）。
小节文件末尾的「本节创作记录」区（由 <!-- 本节创作记录 --> 标记起，到下一个标题或文件结尾）不计入正文。
对话占比是二手口径的参考值，不是平台硬指标。字数＝汉字数（不含标点）。"""
import re, sys, argparse

NUM = "零〇一二三四五六七八九十百千万两0-9０-９"
TITLE_BAD = [
    (re.compile(rf"第[{NUM}]+[章节回卷集篇话部幕]"), "序号字样「第X章/节/回…」"),
    (re.compile(rf"[{NUM}]{{2,}}"), "连续数字（如「五零一」）"),
    (re.compile(r"[0-9０-９]"), "阿拉伯数字"),
    (re.compile(r"(?:^|\s)[\(（]?[0-9一二三四五六七八九十]+[\)）、.．]"), "开头序号"),
]
HAN = re.compile(r"[\u4e00-\u9fff]")
QUOTE = re.compile(r"「([^」]*)」")

REC = re.compile(r"^\s*<!--\s*本节创作记录")

def strip_records(text):
    out, skip = [], False
    for ln in text.splitlines():
        if REC.match(ln):
            skip = True
            continue
        if skip and re.match(r"^#{1,2}\s", ln):
            skip = False
        if not skip:
            out.append(ln)
    return "\n".join(out)

def load(path):
    from pathlib import Path
    p = Path(path)
    if p.is_dir():
        files = sorted(p.rglob("*.md"))
        if not files:
            sys.exit(f"目录里没有 .md 文件：{path}")
        return "\n".join(f.read_text(encoding="utf8") for f in files)
    return p.read_text(encoding="utf8")

def split(text):
    text = strip_records(text)
    secs, title, buf = [], None, []
    for ln in text.splitlines():
        m = re.match(r"^#{1,2}\s+(.*)", ln)
        if m:
            if title is not None or buf:
                secs.append((title or "(无标题)", "\n".join(buf)))
            title, buf = m.group(1).strip(), []
        else:
            buf.append(ln)
    if title is not None or any(b.strip() for b in buf):
        secs.append((title or "(无标题)", "\n".join(buf)))
    return secs

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file"); ap.add_argument("--min", type=int, default=2000)
    ap.add_argument("--max", type=int, default=8000)
    a = ap.parse_args()
    secs = split(load(a.file))
    warn = 0
    print(f"小节数 {len(secs)}（字数区间参考 {a.min}-{a.max}，来自平台手册，投稿前以最新手册为准）")
    print("序号|标题|汉字|对话占比|碎句比|提示")
    tot_h = tot_d = 0
    for i, (t, body) in enumerate(secs, 1):
        h = len(HAN.findall(body))
        d = sum(len(HAN.findall(q)) for q in QUOTE.findall(body))
        sents = [s for s in re.split(r"[。！？!?…\n]+", body) if HAN.search(s)]
        short = sum(1 for s in sents if len(HAN.findall(s)) <= 6)
        notes = []
        if h < a.min: notes.append("字数偏少")
        if h > a.max: notes.append("字数超上限")
        for rx, why in TITLE_BAD:
            if rx.search(t): notes.append("标题含" + why); break
        ratio = d / h if h else 0
        if h and ratio < 0.09: notes.append("对话占比<9%（二手参考）")
        sr = short / len(sents) if sents else 0
        if sr > 0.5: notes.append("碎句偏多")
        if body.count("！") + body.count("!") == 0 and h > 1000: notes.append("无感叹号（情绪外放待查）")
        warn += bool(notes)
        tot_h += h; tot_d += d
        print(f"{i}|{t}|{h}|{ratio:.0%}|{sr:.0%}|{'；'.join(notes) or '-'}")
    print(f"合计汉字 {tot_h}；整体对话占比 {tot_d/tot_h:.0%}" if tot_h else "无正文")
    print(f"有提示的小节 {warn}/{len(secs)}（提示是线索，不是判决）")

if __name__ == "__main__":
    main()
