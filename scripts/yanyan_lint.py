#!/usr/bin/env python3
"""盐言稿件体检（只读）：小节字数、累计占比与 35%–42% 试读付费卡点、对话占比、标题无编号校验、碎句比、去 AI 味量化红线。
用法：python3 yanyan_lint.py 稿件.md|稿件目录 [--min 2000] [--max 8000] [--paywall-min 35] [--paywall-max 42] [--json] [--voice-ref 改前稿] [--deai50-only]
v2.5.0 新增：50 分去 AI 味评分卡（总分 <40 或任一维 <7 → 定向重写，最多 2 轮）、声线锚点、中文 AI 套话与公文/互联网黑话机检。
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


# ---------------------------------------------------------------------------
# vNext 新增：50 分去 AI 味评分卡 + 声线锚点（体检优先；只读，不改稿）
# 来源映射：avoid-ai-writing（先体检/保声线）· humanizer 26 类 / Humanizer-zh 31 检查点
#          · stop-slop 5 维 × 10 分 · no-ai-slop 最小改动与 eval 复查闭环
# 立场：分数与命中是毛刺线索，不是判决；只为好读，不为躲检测；有辨识度的笔法不为分数磨平。
# ---------------------------------------------------------------------------

DEAI50_PASS_TOTAL = 40
DEAI50_PASS_DIM = 7
DEAI50_MAX_ROUNDS = 2

# 中文 AI 高频套话 / 翻译腔 / 总结升华（humanizer + Humanizer-zh）
ZH_AI_CLICHE_PATTERNS = [
    (re.compile(r"值得一提的是|值得注意的是|不得不说|不可否认"), "论文衔接腔「值得一提的是/不得不说」"),
    (re.compile(r"不仅如此|更重要的是|与此同时|换句话说|某种程度上|总的来说|总体而言"), "翻译/书面衔接腔"),
    (re.compile(r"事实上[，,]|显而易见|毋庸置疑"), "书面断言腔"),
    (re.compile(r"在这个[^。！？\n]{0,12}的(?:时代|世界)|随着[^。！？\n]{0,16}的(?:发展|深入|推进|普及)"), "宏大社论起手「随着……的发展」"),
    (re.compile(r"[嘴唇]角(?:勾起|扬起|浮现|噙着|泛起|扯出)(?:了)?一抹|一抹(?:笑意|弧度|冷笑|苦笑|嘲讽|讥讽|红晕)"), "模板神态「一抹弧度/笑意」"),
    (re.compile(r"空气(?:仿佛|似乎|瞬间)?凝固|时间(?:仿佛|似乎)(?:静止|停滞)|命运的齿轮"), "高频 AI 陈词"),
    (re.compile(r"空气中弥漫着|空气里弥漫着|眼中闪过|眼底闪过|眸[中底光]"), "模板化氛围/眼神"),
    (re.compile(r"而[他她它我]不知道的是|殊不知"), "上帝腔"),
]
# 公文 / 互联网黑话（Humanizer-zh §12 点名「赋能、闭环」；职场/现代/现实文叙述中误入）
ZH_JARGON_PATTERNS = [
    (re.compile(r"赋能|闭环|抓手|底层逻辑|顶层设计|组合拳|颗粒度|方法论|护城河|降本增效|链路|心智"), "公文/互联网黑话"),
    (re.compile(r"维度"), "黑话「维度」"),
]
# 情绪直接贴标签（展示而非告知）
EMOTION_LABEL_RE = re.compile(
    r"(?:感到|感觉到|心中|心里|内心)(?:一阵|一股|无比|十分|非常|深深的?|难以言喻的?)?(?:愤怒|委屈|悲伤|难过|恐惧|害怕|绝望|无力|愧疚|失落|痛苦|复杂|酸楚|喜悦|紧张|焦虑)"
    r"|(?:愤怒|悲伤|绝望|恐惧|愧疚|委屈)(?:涌上心头|涌了上来|袭来)"
    r"|复杂的情绪|五味杂陈|百感交集"
)
# 总结升华尾句
SUMMARY_ENDING_RE = re.compile(
    r"这一刻[，,]?.{0,6}(?:终于)?(?:明白|懂得|知道)|或许这就是|这就是所谓的|原来[，,]?(?:人生|生活|这世上)|"
    r"从那以后[，,]?.{0,6}(?:学会|懂得)|人生就是|生活还在继续|未来(?:可期|充满)|一切都(?:变了|结束了)"
)
NOT_BUT_RE = re.compile(r"不(?:只|仅|单单)?是[^，。！？\n]{1,20}[，,](?:而|更)是|不是[^。！？\n]{1,20}。\s*(?:而|却)是")
FANGFU_RE = re.compile(r"仿佛|似乎|好像")
ABSTRACT_NOUN_RE = re.compile(r"意义|命运|成长|人生|价值|灵魂|时光|岁月")
DE_CHAIN_RE = re.compile(r"的[^的，。！？\n]{1,8}的[^的，。！？\n]{1,8}的")
TRIAD_RE = re.compile(r"[^，。！？、\n]{1,6}、[^，。！？、\n]{1,6}(?:、|和|与)[^，。！？、\n]{1,6}")
CONCRETE_RE = re.compile(
    r"[0-9０-９一二三四五六七八九十百千万两]+(?:块|元|万|千|百|年|月|日|号|点|分|秒|次|页|张|层|楼|斤|米|厘米|岁|个|只|条|杯|碗|遍)"
    r"|[桌椅门窗杯碗筷锅盆纸笔手机钥匙发票单据账本信封盒箱袋瓶灯床被鞋衣袖口兜口袋墙地砖台阶楼梯车轮烟火水雨雪]"
)
VOICE_PARTICLES = "啊呀嘛呢吧啦呗咧哦噢哎唉"
PRONOUNS = ["我", "你", "他", "她", "它", "我们", "他们"]


def _deai_body(text: str) -> str:
    clean = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    return "\n".join(ln for ln in clean.splitlines() if not re.match(r"^\s*#{1,6}\s+", ln))


def _han(s: str) -> int:
    return len(re.findall(r"[\u4e00-\u9fff]", s))


def _narration_only(body: str) -> str:
    """去掉引号内对白，只留叙述（公文黑话在人物对白里可能是职业口语，不算叙述腔）。"""
    return re.sub(r"[「“][^」”]*[」”]", "", body)


def _sentences(body: str) -> list[str]:
    return [s.strip() for s in re.split(r"[。！？!?…\n]+", body) if _han(s) > 0]


def voice_anchors(text: str) -> dict:
    """声线锚点：句长分布、人称与口癖、叙述体温（对白占比、语气词、感叹/问句）。"""
    import statistics as _st
    body = _deai_body(text)
    han = max(_han(body), 1)
    lens = [_han(s) for s in _sentences(body)]
    lens_sorted = sorted(lens)
    def pct(p):
        if not lens_sorted:
            return 0
        return lens_sorted[min(len(lens_sorted) - 1, int(p * (len(lens_sorted) - 1)))]
    quotes = re.findall(r"[「“]([^」”]*)[」”]", body)
    dlg = sum(_han(q) for q in quotes)
    narr = _narration_only(body)
    per_k = lambda n: round(n / han * 1000, 2)
    pron = {p: narr.count(p) for p in PRONOUNS}
    pron_total = max(sum(pron.values()), 1)
    first = pron["我"] + pron["我们"]
    person = "第一人称倾向" if first / pron_total >= 0.45 else ("第三人称倾向" if (pron["他"] + pron["她"]) / pron_total >= 0.45 else "混合/不明显")
    paras = [p.strip() for p in body.splitlines() if _han(p) > 0]
    sents_all = _sentences(body)
    return {
        "han": _han(body),
        "sentence_count": len(lens),
        "sentence_len_mean": round(_st.mean(lens), 1) if lens else 0.0,
        "sentence_len_std": round(_st.pstdev(lens), 1) if len(lens) > 1 else 0.0,
        "sentence_len_p10": pct(0.10),
        "sentence_len_p90": pct(0.90),
        "short_sentence_ratio": round(sum(1 for n in lens if n <= 6) / max(len(lens), 1), 3),
        "paragraph_count": len(paras),
        "avg_paragraph_han": round(_han(body) / max(len(paras), 1), 1),
        "person": person,
        "pronoun_counts": pron,
        "dialogue_ratio": round(dlg / han, 3),
        "particle_per_1k": per_k(sum(body.count(c) for c in VOICE_PARTICLES)),
        "exclaim_question_per_1k": per_k(body.count("！") + body.count("!") + body.count("？") + body.count("?")),
        "ellipsis_dash_per_1k": per_k(body.count("……") + len(re.findall(r"——", body))),
        "_sentences": len(sents_all),
    }


def compare_voice(before: dict, after: dict) -> dict:
    """声线保真：对比改前/改后（或作者样本/改后）锚点漂移。"""
    drift = []
    notes = []
    b_mean, a_mean = before["sentence_len_mean"], after["sentence_len_mean"]
    if b_mean:
        r = (a_mean - b_mean) / b_mean
        if abs(r) > 0.25:
            drift.append(f"平均句长变化 {r:+.0%}（{b_mean} → {a_mean}）")
    b_std, a_std = before["sentence_len_std"], after["sentence_len_std"]
    if b_std >= 4 and a_std < b_std * 0.7:
        drift.append(f"句长起伏被抹平（标准差 {b_std} → {a_std}）")
    if before["person"] != after["person"] and "不明显" not in before["person"] + after["person"]:
        drift.append(f"人称倾向改变（{before['person']} → {after['person']}）")
    if abs(after["dialogue_ratio"] - before["dialogue_ratio"]) > 0.15:
        drift.append(f"对白占比变化 {before['dialogue_ratio']:.0%} → {after['dialogue_ratio']:.0%}")
    bp, ap = before["particle_per_1k"], after["particle_per_1k"]
    if bp >= 3 and ap < bp * 0.5:
        drift.append(f"语气词/口癖密度下降过半（{bp} → {ap}/千字）")
    if before["short_sentence_ratio"] >= 0.15 and after["short_sentence_ratio"] < before["short_sentence_ratio"] * 0.4:
        notes.append("有力短句比例明显下降，检查是否被合并成平庸长句")
    return {"drift": drift, "notes": notes, "voice_preserved": not drift}


def _deduct(score: float, amount: float) -> float:
    return max(0.0, score - amount)


def deai50_score(text: str, voice_ref: dict | None = None) -> dict:
    """5 维 × 10 分 = 50 分。返回各维度得分、扣分依据、声线锚点与是否触发定向重写。"""
    import statistics as _st
    body = _deai_body(text)
    narr = _narration_only(body)
    han = max(_han(body), 1)
    per_k = han / 1000.0

    def hits(patterns, src):
        out = []
        for rx, label in patterns:
            m = rx.findall(src)
            if m:
                out.append({"rule": label, "count": len(m), "samples": sorted(set(m))[:3]})
        return out

    # 维度 1 词汇洁净度
    d1, d1_why = 10.0, []
    cliche = hits(ZH_AI_CLICHE_PATTERNS, body)
    cliche_n = sum(h["count"] for h in cliche)
    if cliche_n:
        d1 = _deduct(d1, min(6.0, cliche_n / max(per_k, 0.3) * 1.2))
        d1_why.append(f"中文 AI 套话/翻译腔 {cliche_n} 处")
    jargon = hits(ZH_JARGON_PATTERNS, narr)
    jargon_n = sum(h["count"] for h in jargon)
    if jargon_n:
        d1 = _deduct(d1, min(4.0, jargon_n * 1.0))
        d1_why.append(f"叙述中公文/互联网黑话 {jargon_n} 处")

    # 维度 2 句式节奏自然度
    d2, d2_why = 10.0, []
    lens = [_han(s) for s in _sentences(body)]
    std = _st.pstdev(lens) if len(lens) > 1 else 0.0
    if len(lens) >= 20 and std < 5.5:
        d2 = _deduct(d2, 2.0); d2_why.append(f"句长过于均匀（标准差 {std:.1f}）")
    # 节拍器节奏：只看叙述句（对白天然短促，不算），且要求连续 5 句长度几乎一致
    narr_lens = [_han(x) for x in _sentences(narr)]
    same_runs = 0
    run = 1
    for i in range(1, len(narr_lens)):
        if abs(narr_lens[i] - narr_lens[i - 1]) <= 1 and narr_lens[i] >= 4:
            run += 1
            if run == 5:
                same_runs += 1
        else:
            run = 1
    if same_runs >= 1 and same_runs / max(per_k, 0.3) >= 0.5:
        d2 = _deduct(d2, min(2.0, same_runs * 0.5)); d2_why.append(f"连续 5 句以上长度相近 {same_runs} 处（节拍器节奏）")
    # 句式开头复读：只看叙述句，比前两个汉字（「我」「她」单字起手多为正常人称声口）
    sents = _sentences(narr)
    opener_runs = 0
    run = 1
    for i in range(1, len(sents)):
        a = "".join(re.findall(r"[\u4e00-\u9fff]", sents[i - 1]))[:2]
        b = "".join(re.findall(r"[\u4e00-\u9fff]", sents[i]))[:2]
        if len(a) == 2 and a == b:
            run += 1
            if run == 3:
                opener_runs += 1
        else:
            run = 1
    if opener_runs >= 2:
        d2 = _deduct(d2, min(2.0, opener_runs * 0.7)); d2_why.append(f"连续 3 句同两字起手 {opener_runs} 处（句式开头复读）")
    dashes = len(re.findall(r"——|--", body))
    if dashes / max(per_k, 0.1) > 1.2:
        d2 = _deduct(d2, 1.5); d2_why.append(f"破折号偏密（{dashes} 处，{dashes / max(per_k, 0.1):.1f}/千字）")
    nb = len(NOT_BUT_RE.findall(body))
    if nb >= 2 or (nb and nb / max(per_k, 0.1) >= 0.8):
        d2 = _deduct(d2, min(2.0, nb * 0.8)); d2_why.append(f"「不是A，而是B」假对比 {nb} 处")
    tri = len(TRIAD_RE.findall(narr))
    if tri / max(per_k, 0.1) >= 3:
        d2 = _deduct(d2, 1.0); d2_why.append(f"三项并列偏密（{tri} 处）")
    de_chain = len(DE_CHAIN_RE.findall(narr))
    if de_chain / max(per_k, 0.1) >= 2:
        d2 = _deduct(d2, 1.0); d2_why.append(f"层叠「的」长定语 {de_chain} 处")

    # 维度 3 细节具象度
    d3, d3_why = 10.0, []
    fangfu = len(FANGFU_RE.findall(body))
    if fangfu / max(per_k, 0.1) >= 3:
        d3 = _deduct(d3, min(3.0, fangfu / max(per_k, 0.1) * 0.6)); d3_why.append(f"「仿佛/似乎/好像」偏密（{fangfu} 处）")
    abstract = len(ABSTRACT_NOUN_RE.findall(narr))
    concrete = len(CONCRETE_RE.findall(body))
    if han >= 300 and concrete / max(per_k, 0.1) < 4:
        d3 = _deduct(d3, 2.0); d3_why.append(f"具体数字/物件偏少（{concrete} 处，{concrete / max(per_k, 0.1):.1f}/千字）")
    if abstract >= 3 and abstract > concrete:
        d3 = _deduct(d3, 2.0); d3_why.append(f"抽象名词多于具体细节（抽象 {abstract} / 具体 {concrete}）")

    # 维度 4 情绪克制（展示而非告知）
    d4, d4_why = 10.0, []
    emo = EMOTION_LABEL_RE.findall(body)
    if emo:
        d4 = _deduct(d4, min(5.0, len(emo) / max(per_k, 0.3) * 1.5)); d4_why.append(f"情绪直接贴标签 {len(emo)} 处")
    tail_paras = [p.strip() for p in body.splitlines() if p.strip()][-3:]
    tail = "\n".join(tail_paras)
    summ = SUMMARY_ENDING_RE.findall(tail)
    if summ:
        d4 = _deduct(d4, 3.0); d4_why.append(f"结尾总结升华 {summ[:2]}")
    judge = len(re.findall(r"其实|毕竟|说到底|归根结底", narr))
    if judge / max(per_k, 0.1) >= 2:
        d4 = _deduct(d4, 1.5); d4_why.append(f"作者裁决词偏密（{judge} 处）")

    # 维度 5 声线保真度
    anchors = voice_anchors(text)
    d5, d5_why = 10.0, []
    voice_cmp = None
    if voice_ref is not None:
        voice_cmp = compare_voice(voice_ref, anchors)
        d5 = _deduct(d5, 3.5 * len(voice_cmp["drift"]))
        d5_why.extend(voice_cmp["drift"])
        if voice_cmp["notes"]:
            d5 = _deduct(d5, 0.5 * len(voice_cmp["notes"]))
            d5_why.extend(voice_cmp["notes"])
    else:
        if len(lens) >= 20 and std < 4.5:
            d5 = _deduct(d5, 1.5); d5_why.append("句长起伏过小，叙述体温偏平（无参照，仅提示）")
        d5_why.append("未提供改前稿/作者样本（--voice-ref），声线保真只能粗判；改写前后请带 --voice-ref 复测")

    dims = [
        ("词汇洁净度", d1, d1_why),
        ("句式节奏自然度", d2, d2_why),
        ("细节具象度", d3, d3_why),
        ("情绪克制（展示而非告知）", d4, d4_why),
        ("声线保真度", d5, d5_why),
    ]
    rows = [{"dimension": n, "score": round(s, 1), "max": 10, "reasons": w} for n, s, w in dims]
    total = round(sum(r["score"] for r in rows), 1)
    weak = [r["dimension"] for r in rows if r["score"] < DEAI50_PASS_DIM]
    passed = total >= DEAI50_PASS_TOTAL and not weak
    return {
        "total": total,
        "max": 50,
        "pass_line": f"总分 ≥ {DEAI50_PASS_TOTAL}/50 且每维 ≥ {DEAI50_PASS_DIM}/10",
        "passed": passed,
        "rewrite_required": not passed,
        "weak_dimensions": weak,
        "dimensions": rows,
        "cliche_hits": cliche,
        "jargon_hits": jargon,
        "voice_anchors": {k: v for k, v in anchors.items() if not k.startswith("_")},
        "voice_compare": voice_cmp,
        "rewrite_loop": (
            "过关：保留原稿，不为提分继续磨稿。" if passed else
            f"未过关：只针对弱项维度（{'、'.join(weak) or '总分'}）做最小定向改写，保留声线锚点与剧情事实；"
            f"改后带 --voice-ref <改前稿> 复测；最多 {DEAI50_MAX_ROUNDS} 轮，仍不过则停下交作者定夺。"
        ),
        "note": "分数是毛刺线索，不是判决；对白中的职业口语、作者有意的笔法请人工复核，不为分数磨平。",
    }


def print_deai50(rep: dict, title: str = "50 分去 AI 味评分卡") -> None:
    flag = "过关" if rep["passed"] else "未过关→定向重写"
    print(f"{title}：{rep['total']}/50 [{flag}]（过关线：{rep['pass_line']}）")
    for r in rep["dimensions"]:
        why = "；".join(r["reasons"]) or "-"
        print(f"  {r['dimension']}：{r['score']}/10 ｜ {why}")
    va = rep["voice_anchors"]
    print(f"  声线锚点：{va['person']} | 句长均值 {va['sentence_len_mean']} / 标准差 {va['sentence_len_std']}（P10 {va['sentence_len_p10']}–P90 {va['sentence_len_p90']}）| 对白占比 {va['dialogue_ratio']:.0%} | 语气词 {va['particle_per_1k']}/千字")
    print(f"  闭环：{rep['rewrite_loop']}")


def main():
    ap = argparse.ArgumentParser(description="盐言稿件体检（只读）")
    ap.add_argument("file")
    ap.add_argument("--min", type=int, default=2000)
    ap.add_argument("--max", type=int, default=8000)
    ap.add_argument("--paywall-min", type=float, default=35.0, help="黄金试读卡点下限%%（默认 35）")
    ap.add_argument("--paywall-max", type=float, default=42.0, help="黄金试读卡点上限%%（默认 42）")
    ap.add_argument("--json", action="store_true", help="输出 JSON 格式")
    ap.add_argument("--voice-ref", default=None, help="可选：改前稿/样章/作者样本，用于声线锚点对比（声线保真度）")
    ap.add_argument("--deai50-only", action="store_true", help="只输出 50 分去 AI 味评分卡（改前体检）")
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
    voice_ref = None
    if a.voice_ref:
        vrf = Path(a.voice_ref)
        if not vrf.exists():
            sys.exit(f"声线参照文件不存在：{vrf}")
        voice_ref = voice_anchors(vrf.read_text(encoding="utf8"))
    deai50 = deai50_score("\n".join(all_bodies), voice_ref)
    # 中文 AI 痕迹 / 公文黑话明细（叙述部分），并入去 AI 味红线
    ai_redline["zh_cliche_hits"] = deai50["cliche_hits"]
    ai_redline["zh_jargon_hits"] = deai50["jargon_hits"]

    if a.json:
        print(json.dumps({
            "file": a.file,
            "section_count": len(secs),
            "total_han": tot_h,
            "dialogue_ratio": round(tot_d / tot_h, 3) if tot_h else 0.0,
            "paywall_window": [a.paywall_min, a.paywall_max],
            "paywall_candidates": paywall_hits,
            "ai_redline": ai_redline,
            "deai50": deai50,
            "sections": rows,
        }, ensure_ascii=False, indent=2))
        return

    if a.deai50_only:
        print(f"=== 盐言去 AI 味改前体检：{a.file} ===")
        print_deai50(deai50)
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
    for h in ai_redline["zh_cliche_hits"]:
        print(f"  [中文AI套话] {h['rule']}: {h['count']} 次 {h['samples']}")
    for h in ai_redline["zh_jargon_hits"]:
        print(f"  [公文/互联网黑话·叙述] {h['rule']}: {h['count']} 次 {h['samples']}")
    print_deai50(deai50)
    print(f"有提示的小节 {warn}/{len(secs)}（提示是线索，不是判决）")


if __name__ == "__main__":
    main()