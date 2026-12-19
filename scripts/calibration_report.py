"""校准汇总：把逐例证据汇总成指标，并合并人工复核结果。

输入
  metadata/calibration_北医.jsonl、metadata/calibration_中山医.jsonl（scripts/calibrate.py 产出）
  metadata/calibration_manual_review.jsonl（人工复核 30 例，字段 verdict/cause/note）
输出
  reports/calibration_two_schools.md
"""
import json
import os
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load(name):
    p = os.path.join(ROOT, "metadata", name)
    if not os.path.exists(p):
        return []
    return [json.loads(l) for l in open(p, encoding="utf-8") if l.strip()]


def stat(rows):
    c = Counter(r["status"] for r in rows)
    n = len(rows)
    conf = [r for r in rows if r["status"] == "confirmed"]
    return {
        "n": n,
        "confirmed": c.get("confirmed", 0),
        "ambiguous_only": c.get("ambiguous_only", 0),
        "search_hit_unverified": c.get("search_hit_unverified", 0),
        "not_found": c.get("not_found", 0),
        "recall": (c.get("confirmed", 0) / n) if n else 0,
        "evidence": sum(len(r.get("evidence") or []) for r in rows),
        "conf_only": conf,
    }


def main():
    review = load("calibration_manual_review.jsonl")
    rv = {r["name"]: r for r in review}
    lines = ["# 两校名册校准（50 人抽样 + 30 例人工复核）", "",
             "日期：2026-12-19。口径：拼音变体 + PubMed 作者级单位核对；单字母缩写变体标 `ambiguous`，不计入确认召回。", ""]
    total = {"n": 0, "confirmed": 0, "ambiguous_only": 0, "search_hit_unverified": 0, "not_found": 0}
    for key in ("北医", "中山医"):
        rows = load(f"calibration_{key}.jsonl")
        s = stat(rows)
        for k in total:
            total[k] += s[k]
        lines += [f"## {key}", "",
                  "| 指标 | 值 |", "|---|---|",
                  f"| 抽样人数 | {s['n']} |",
                  f"| 确认命中（作者级单位一致） | {s['confirmed']} |",
                  f"| 召回率 | {s['recall']:.1%} |",
                  f"| 仅缩写命中（ambiguous） | {s['ambiguous_only']} |",
                  f"| 有检索命中但单位/作者核对未过 | {s['search_hit_unverified']} |",
                  f"| 未检索到 | {s['not_found']} |",
                  f"| 证据条数 | {s['evidence']} |", ""]
        miss = [r["name"] for r in rows if r["status"] != "confirmed"]
        if miss:
            lines += ["未确认名单：" + "、".join(miss), ""]
        kinds = Counter()
        for r in rows:
            for t in r["tries"]:
                if t.get("confirmed"):
                    kinds[t["kind"]] += 1
        if kinds:
            lines += ["命中所用变体：" + "、".join(f"{k} {v}" for k, v in kinds.most_common()), ""]
    if total["n"]:
        lines += ["## 合计", "",
                  f"- 抽样 {total['n']} 人，确认 {total['confirmed']} 人，整体召回 {total['confirmed']/total['n']:.1%}",
                  f"- 仅缩写命中（ambiguous）{total['ambiguous_only']} 人；未确认 {total['not_found'] + total['search_hit_unverified']} 人", ""]
    if review:
        vc = Counter(r["verdict"] for r in review)
        reviewed = [r for r in review if r["verdict"] != "uncertain"]
        wrong = vc.get("wrong", 0) + vc.get("wrong_affiliation", 0)
        lines += ["## 人工复核", "",
                  f"- 复核 {len(review)} 例（北医 {sum(1 for r in review if r['school']=='北医')}、"
                  f"中山医 {sum(1 for r in review if r['school']=='中山医')}）",
                  f"- 判定：correct {vc.get('correct',0)}、wrong {wrong}、uncertain {vc.get('uncertain',0)}",
                  f"- 误配率（复核样本内）：{(wrong/len(reviewed) if reviewed else 0):.1%}", "",
                  "| 学校 | 姓名 | 判定 | 成因 | 依据 |", "|---|---|---|---|---|"]
        for r in review:
            lines.append(f"| {r['school']} | {r['name']} | {r['verdict']} | {r.get('cause','')} | {r.get('note','')[:90]} |")
        lines += ["", "成因分布：" + "、".join(f"{k} {v}" for k, v in
                  Counter(r.get("cause") or "未标注" for r in review if r["verdict"] != "correct").most_common()), ""]
    out = os.path.join(ROOT, "reports", "calibration_two_schools.md")
    open(out, "w", encoding="utf-8").write("\n".join(lines))
    print("->", out, len(lines), "行")


if __name__ == "__main__":
    main()
