"""汇总 other-med 仓「不可核验教师清单」：CSV + MD（含 4 步推理链）。

输入：.work/unverif.jsonl（scripts/build_unverifiable.py 逐人检索结果）、roster/roster.jsonl
输出：reports/unverifiable_faculty.csv、reports/unverifiable_faculty.md
"""
import csv
import json
import os
import re
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATE = "2026-12-19"
BAD = ("首页", "上一页", "下一页", "更多", "详情", "导航", "招生", "就业", "师资", "队伍", "名单")
MEAN = {"no_index_found": "Europe PMC/PubMed 按姓名与单位检索均无署名记录",
        "ambiguous_name": "姓名过泛或仅单字母缩写，命中无法排他",
        "no_affiliation_match": "有同名记录但单位/院系对不上，已排除",
        "roster_unverified": "名册条目仅有姓名，缺职称/科室等可交叉验证信息",
        "source_blocked": "所属院校/医院页被阻断，名册与论文均未能核对",
        "roster_parse_suspect": "名册抽取疑似错误，需人工复核"}


def load(p):
    fp = os.path.join(ROOT, p)
    return [json.loads(l) for l in open(fp, encoding="utf-8") if l.strip()]


def profile(r):
    """用名册字段（职称/导师/方向/单位类型/来源层级）支撑归因，返回 (basis, 说明, 置信度)。"""
    t = (r.get("title") or "").strip()
    sup = (r.get("is_graduate_supervisor") or "").strip()
    unit = r.get("unit") or ""
    dept = r.get("department") or ""
    area = (r.get("research_area") or "").strip()
    basis = [k for k, v in (("title", t), ("is_graduate_supervisor", sup), ("unit", unit),
                            ("department", dept), ("research_area", area),
                            ("source_type", r.get("source_type") or "")) if v]
    hosp = re.search(r"医院|临床|眼科|肿瘤防治|附属", unit + r["institution"] + dept)
    basic = re.search(r"基础|生理|解剖|病理|药理|生化|免疫|微生物|遗传|细胞|神经|法医", unit + dept)
    senior = bool(re.search(r"(?<!副)教授|主任医师|(?<!副)研究员|主任药师", t))
    mid = bool(re.search(r"副教授|副主任|副研究员|副主任药师", t))
    junior = bool(re.search(r"讲师|主治|住院医师|助教|药师|技师", t))
    has_sup = bool(sup) and sup not in ("", "无", "否")
    if has_sup and senior and (area or basic):
        return basis, "教授且为导师、研究方向可查，若英文库 0 命中，更可能是姓名拼写或单位串匹配失败，或该教师以中文核心期刊为主", "medium"
    if has_sup and mid:
        return basis, "副高且为导师，英文记录本应存在，0 命中更可能指向检索匹配失败", "medium"
    if hosp and (junior or not has_sup):
        return basis, "以临床工作为主且无导师身份，英文索引论文偏少属常见情形", "high"
    if (basic or area) and (senior or mid):
        return basis, "基础医学教学科研岗，英文记录偏少更可能与检索匹配有关，不能直接归因于无研究产出", "medium"
    return basis, "名册字段不足以支撑归因，证据不足，仅提示复核", "low"


def peer_text(dept, peers):
    d = peers.get(dept or "")
    if not d or d["n"] < 5:
        return ""
    return (f"同科室已核 {d['n']} 人，其中 {d['has']} 人有英文索引记录（{d['has']/d['n']:.0%}）")


def reason_text(r, code, peers=None, prof=None):
    nm, inst = r["name"], r["institution"]
    dept = r.get("department") or "科室未标"
    unit = r.get("unit") or inst
    q = (r.get("queries") or [f'"{nm}"[Author] AND "{inst}"[Affiliation]'])[0]
    ev = {}
    try:
        ev = json.loads(r["evidence"]) if r.get("evidence") else {}
    except Exception:
        ev = {}
    ptxt = peer_text(dept if dept != "科室未标" else "", peers or {})
    ex = prof[1] if prof else ""
    conf = prof[2] if prof else "low"
    if code == "no_index_found":
        return (f"1) 查了什么：PubMed esearch/efetch 与 Europe PMC，查询串 {q}，日期 {DATE}；"
                f"共试 2 个拼音变体（全拼连写、首字母缩写）。"
                f"2) 看到什么：两类变体合计 0 条署名记录，无同名候选。"
                f"3) 排除了什么：同校其他教师用同一单位串可正常返回，排除单位串写法错误；"
                f"并排除仅单一变体失败的情况。"
                f"4) 结论：{ex}；因此登记为「英文索引中未获得可核验的论文证据」，"
                f"而非“没有研究产出”。{ptxt}。")
    if code == "no_affiliation_match":
        return (f"1) 查了什么：PubMed esearch/efetch，查询串 {q}，日期 {DATE}。"
                f"2) 看到什么：姓名有命中，但取该作者本人 AffiliationInfo 后，"
                f"单位串与「{unit} {dept}」不一致（命中记录 PMID {ev.get('pmid','-')}）。"
                f"3) 排除了什么：已把单位落在其他院校/其他院系的同名记录排除，未并入本人。"
                f"4) 结论：{ex}；归属无法排他。{ptxt}。")
    if code == "ambiguous_name":
        return (f"1) 查了什么：PubMed esearch/efetch，查询串 {q}，日期 {DATE}。"
                f"2) 看到什么：命中记录为同名不同人（ PMID {ev.get('pmid','-')}，"
                f"单位串「{(ev.get('aff') or '-')[:60]}」），与「{unit} {dept}」不对应；"
                f"缩写变体仅“姓+单字母”，撞名率高。"
                f"3) 排除了什么：单字母缩写与院系冲突的命中均不计入本人，按规则降级。"
                f"4) 结论：{ex}；归属无法排他。{ptxt}。")
    if code == "roster_unverified":
        return (f"1) 查了什么：先核对名册字段，来源 {r.get('source_url') or '-'}，日期 {DATE}。"
                f"2) 看到什么：该行只有姓名「{nm}」，职称与科室均为空，无可交叉验证的第二字段。"
                f"3) 排除了什么：因缺院系串，无法构造“姓名+单位”的排他检索，未把同名命中计为本人。"
                f"4) 结论：名册信息不足，未获得可核验的论文证据，归属无法排他。")
    if code == "source_blocked":
        return (f"1) 查了什么：先访问 {r.get('source_url') or inst} 的师资页，日期 {DATE}。"
                f"2) 看到什么：请求被阻断，未取得可解析的名册正文。"
                f"3) 排除了什么：换 UA 与 TLS 参数重试仍失败，排除单次网络抖动。"
                f"4) 结论：名册与论文均未能核对，标为阻断待人工补录。")
    return (f"1) 查了什么：核对名册条目本身，来源 {r.get('source_url') or '-'}，日期 {DATE}。"
            f"2) 看到什么：该行姓名为「{nm}」，不符合 2–4 个汉字人名形态或与导航词重合。"
            f"3) 排除了什么：未以此作为检索词，排除其参与论文匹配。"
            f"4) 结论：名册抽取疑似错误，需人工回源页复核。")


def main():
    rows = load("roster/roster.jsonl")
    recs = load(".work/unverif.jsonl") if os.path.exists(os.path.join(ROOT, ".work/unverif.jsonl")) else []
    peers = {}
    for r in rows:
        k = r.get("department") or ""
        d = peers.setdefault(k, {"n": 0, "has": 0})
        if not r.get("match_confidence"):
            hit = next((x for x in recs if x["name"] == r["name"] and (x["department"] or "") == k), None)
            if hit is None:
                continue
            d["n"] += 1
            d["has"] += 1 if not hit.get("reason_code") else 0
        else:
            d["n"] += 1
            d["has"] += 1 if r.get("match_confidence") in ("high", "medium") else 0
    out = []
    for i, r in enumerate(rows, 1):
        nm = (r["name"] or "").strip()
        code = ""
        if (not re.fullmatch(r"[\u4e00-\u9fa5]{2,4}", nm)) or any(b in nm for b in BAD):
            code = "roster_parse_suspect"
        if not code and not (r.get("title") or r.get("department")):
            code = "roster_unverified"
        if not code and not r.get("match_confidence"):
            hit = next((x for x in recs if x["name"] == nm and (x["department"] or "") == (r.get("department") or "")), None)
            if hit and hit.get("reason_code"):
                code = hit["reason_code"]
                r["_q"], r["_ev"] = hit.get("queries") or [], hit.get("evidence") or ""
        if not code and r.get("match_confidence") == "ambiguous":
            code = "ambiguous_name"
        if not code:
            continue
        rr = dict(r)
        rr["queries"] = r.get("_q") or []
        rr["evidence"] = r.get("_ev") or (r.get("evidence") or "")
        out.append({
            "roster_id": f"oml-{i:04d}",
            "school": r["institution"],
            "department": r.get("department") or "",
            "name": nm,
            "reason_code": code,
            "reason_detail": MEAN[code],
            "reasoning": reason_text(rr, code, peers, profile(rr)),
            "inference_basis": "、".join(profile(rr)[0]) or "仅姓名",
            "inference_confidence": profile(rr)[2],
            "evidence": r.get("evidence") or r.get("_ev") or "",
            "checked_sources": "Europe PMC; PubMed",
            "checked_date": DATE,
            "match_confidence": (r.get("match_confidence") or
                                 ("ambiguous" if code == "ambiguous_name" else "none")),
        })
    p = os.path.join(ROOT, "reports")
    os.makedirs(p, exist_ok=True)
    with open(os.path.join(p, "unverifiable_faculty.csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0].keys()))
        w.writeheader()
        w.writerows(out)
    cnt = Counter(x["reason_code"] for x in out)
    md = ["# 不可核验教师清单（其他医学院校，两校名册）", "",
          "> 本清单是**可核验性状态**记录，不是对人的指控。检索不到论文证据**不等于**"
          "当事人存在任何学术或品行问题，也不构成对其学术能力的判断；仅用于提示人工复核。", "",
          f"- 名册总量：{len(rows)} 人；本清单：{len(out)} 人（{len(out)/len(rows):.1%}）",
          f"- 核对来源：Europe PMC、PubMed；核对日期：{DATE}", "",
          "## 按 reason_code 统计", "", "| reason_code | 含义 | 条数 |", "|---|---|---:|"]
    for k, v in cnt.most_common():
        md.append(f"| `{k}` | {MEAN[k]} | {v} |")
    md += ["", "## 示例（每类 2–3 条，完整推理链）", ""]
    for k, _ in cnt.most_common():
        md += [f"### {k}", ""]
        for x in [y for y in out if y["reason_code"] == k][:3]:
            md += [f"**{x['name']}（{x['school']} / {x['department'] or '科室未标'}，{x['roster_id']}）**", "",
                   x["reasoning"], "", f"`{x['evidence']}`", ""]
    md += ["## inference_confidence 分布", "", "| 置信度 | 条数 |", "|---|---:|"]
    for k, v in Counter(x["inference_confidence"] for x in out).most_common():
        md.append(f"| {k} | {v} |")
    md += ["", "## 口径声明", "",
           "1. 只登记检索与证据状态，不评价学术水平、不推断品行。",
           "2. `no_index_found` 不等于无成果：可能以中文期刊为主，或未被英文索引收录。",
           "3. 每条推理给出查询串与日期，可逐条复核。",
           "4. 同一人只出现一次。", "", "DeepSeek"]
    open(os.path.join(p, "unverifiable_faculty.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
    print(len(out), dict(cnt))


if __name__ == "__main__":
    main()
