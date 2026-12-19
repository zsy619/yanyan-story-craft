#!/usr/bin/env python3
"""盐言稿件体检（只读）：小节字数、累计占比与 35%–42% 试读付费卡点、对话占比、标题无编号校验、碎句比、去 AI 味量化红线。
用法：python3 yanyan_lint.py 稿件.md|稿件目录 [--min 2000] [--max 8000] [--paywall-min 35] [--paywall-max 42] [--json]
约定：一个小节 = 以「# 」或「## 」开头的标题行 + 其后正文。无标题则整篇算一节。
给目录时，按文件名排序读取其中所有 .md（如项目的 manuscript/）。
小节文件末尾的「本节创作记录」区（由 <!-- 本节创作记录 --> 标记起，到下一个标题或文件结尾）不计入正文。
对话占比与付费卡点区间为实战参考，非平台硬规则；字数＝汉字数（不含标点）。"""
import argparse
import json
import re
import sys
from pathlib import Path

NUM = "零〇一二三四五六七八九十百千万两0-9０-９"
TITLE_BAD = [
    (re.compile(rf"第[{NUM}]+[章节回卷集篇话部幕]"), "序号字样「第X章/节/回…」"),
    (re.compile(rf"[{NUM}]{{2,}}"), "连续数字（如「五零一」）"),
    (re.compile(r"[0-9０-９]"), "阿拉伯数字"),
    (re.compile(r"(?:^|\s)[\(（]?[0-9一二三四五六七八九十]+[\)）、.．]"), "开头序号"),
]
HAN = re.compile(r"[\u4e00-\u9fff]")
QUOTE = re.compile(r"[「“]([^」”]*)[」”]")
DASH = re.compile(r"——|--")
REC = re.compile(r"^\s*<!--\s*本节创作记录")

AI_BLOCKING = [
    (re.compile(r"而[他她它我]不知道的是"), "上帝腔「而X不知道的是」"),
    (re.compile(r"值得注意的是|不可否认的是|综上所述|总而言之|由此可见"), "报告衔接腔"),
    (re.compile(r"命运的齿轮开始转动|空气仿佛凝固"), "高频AI陈词"),
]
AI_SUGGEST = [
    (re.compile(r"不是[^，。！？\n]{1,16}，而是"), "「不是A，而是B」"),
    (re.compile(r"一丝(?:冷笑|苦笑|笑意|寒意|慌乱|异样|不安|愧疚|得意|嘲讽)?"), "「一丝」微情绪滑词"),
    (re.compile(r"不由得|不禁|下意识地|情不自禁"), "弱驱动副词"),
    (re.compile(r"眼底闪过|眸色一沉|嘴角微扬|瞳孔骤缩|指尖发白"), "模板化微表情"),
]


def strip_records(text: str) -> str:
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


def load(path: str) -> str:
    p = Path(path)
    if p.is_dir():
        files = sorted(p.rglob("*.md"))
        if not files:
            sys.exit(f"目录里没有 .md 文件：{path}")
        return "\n".join(f.read_text(encoding="utf8") for f in files)
    return p.read_text(encoding="utf8")


def split(text: str):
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


def scan_ai_redline(full_body: str, tot_h: int) -> dict:
    per_k = max(tot_h / 1000.0, 0.1)
    blocking = []
    for rx, label in AI_BLOCKING:
        m = rx.findall(full_body)
        if m:
            blocking.append({"rule": label, "count": len(m), "samples": m[:3]})
    suggest = []
    for rx, label in AI_SUGGEST:
        m = rx.findall(full_body)
        if m and (len(m) >= 3 or len(m) / per_k >= 0.6):
            suggest.append({"rule": label, "count": len(m), "per_1k": round(len(m) / per_k, 2)})
    dashes = len(DASH.findall(full_body))
    dash_per_k = round(dashes / per_k, 2)
    return {
        "blocking_total": sum(x["count"] for x in blocking),
        "blocking": blocking,
        "suggest_total": sum(x["count"] for x in suggest),
        "suggest": suggest,
        "dash_count": dashes,
        "dash_per_1k": dash_per_k,
        "dash_over_redline": dash_per_k > 1.2,
    }


def main():
    ap = argparse.ArgumentParser(description="盐言稿件体检（只读）")
    ap.add_argument("file")
    ap.add_argument("--min", type=int, default=2000)
    ap.add_argument("--max", type=int, default=8000)
    ap.add_argument("--paywall-min", type=float, default=35.0, help="黄金试读卡点下限%%（默认 35）")
    ap.add_argument("--paywall-max", type=float, default=42.0, help="黄金试读卡点上限%%（默认 42）")
    ap.add_argument("--json", action="store_true", help="输出 JSON 格式")
    a = ap.parse_args()

    secs = split(load(a.file))
    sec_han = [len(HAN.findall(body)) for _, body in secs]
    tot_h = sum(sec_han)
    tot_d = 0
    cum = 0
    warn = 0
    rows = []
    paywall_hits = []
    all_bodies = []

    for i, ((t, body), h) in enumerate(zip(secs, sec_han), 1):
        all_bodies.append(body)
        cum += h
        cum_pct = round(cum / tot_h * 100, 2) if tot_h else 0.0
        d = sum(len(HAN.findall(q)) for q in QUOTE.findall(body))
        sents = [s for s in re.split(r"[。！？!?…\n]+", body) if HAN.search(s)]
        short = sum(1 for s in sents if len(HAN.findall(s)) <= 6)
        notes = []
        if h < a.min:
            notes.append("字数偏少")
        if h > a.max:
            notes.append("字数超上限")
        for rx, why in TITLE_BAD:
            if rx.search(t):
                notes.append("标题含" + why)
                break
        ratio = d / h if h else 0.0
        if h and ratio < 0.09:
            notes.append("对话占比<9%（二手参考）")
        sr = short / len(sents) if sents else 0.0
        if sr > 0.5:
            notes.append("碎句偏多")
        if body.count("！") + body.count("!") == 0 and h > 1000:
            notes.append("无感叹号（情绪外放待查）")
        in_paywall = a.paywall_min <= cum_pct <= a.paywall_max
        if in_paywall:
            paywall_hits.append({"index": i, "title": t, "cum_han": cum, "cum_pct": cum_pct})
            notes.append(f"★试读卡点区({cum_pct}%)")
        warn += bool(notes)
        tot_d += d
        rows.append({
            "index": i,
            "title": t,
            "han": h,
            "cum_pct": cum_pct,
            "dialogue_ratio": round(ratio, 3),
            "short_ratio": round(sr, 3),
            "notes": notes,
        })

    ai_redline = scan_ai_redline("\n".join(all_bodies), tot_h)

    if a.json:
        print(json.dumps({
            "file": a.file,
            "section_count": len(secs),
            "total_han": tot_h,
            "dialogue_ratio": round(tot_d / tot_h, 3) if tot_h else 0.0,
            "paywall_window": [a.paywall_min, a.paywall_max],
            "paywall_candidates": paywall_hits,
            "ai_redline": ai_redline,
            "sections": rows,
        }, ensure_ascii=False, indent=2))
        return

    print(f"小节数 {len(secs)}（字数区间参考 {a.min}-{a.max}，付费卡点参考 {a.paywall_min:.0f}%–{a.paywall_max:.0f}%）")
    print("序号|标题|汉字|累计%|对话占比|碎句比|提示")
    for r in rows:
        print(
            f"{r['index']}|{r['title']}|{r['han']}|{r['cum_pct']:.1f}%|"
            f"{r['dialogue_ratio']:.0%}|{r['short_ratio']:.0%}|{'；'.join(r['notes']) or '-'}"
        )
    print(f"合计汉字 {tot_h}；整体对话占比 {tot_d/tot_h:.0%}" if tot_h else "无正文")
    if paywall_hits:
        pts = ", ".join(f"第{x['index']}节「{x['title']}」({x['cum_han']}字/{x['cum_pct']}%)" for x in paywall_hits)
        print(f"黄金试读卡点命中：{pts}")
    elif len(secs) > 1:
        print(f"[卡点预警] 未有小节末点落在 {a.paywall_min:.0f}%–{a.paywall_max:.0f}% 区间，建议调整前中段节奏")
    print(
        f"去AI味量化红线：阻塞 {ai_redline['blocking_total']} | 建议 {ai_redline['suggest_total']} | "
        f"破折号 {ai_redline['dash_count']}（{ai_redline['dash_per_1k']}/千字{'，偏密' if ai_redline['dash_over_redline'] else ''}）"
    )
    print(f"有提示的小节 {warn}/{len(secs)}（提示是线索，不是判决）")


if __name__ == "__main__":
    main()
