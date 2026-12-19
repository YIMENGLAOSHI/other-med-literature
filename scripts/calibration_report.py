"""校准汇总：把逐例证据汇总成指标，并合并人工复核结果。

输入
  metadata/calibration_北医.jsonl、metadata/calibration_中山医.jsonl（scripts/calibrate.py 产出）
  metadata/calibration_manual_review.jsonl（人工复核每校 50 例，字段 verdict/cause/note）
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
    n = len(rows)
    c = Counter(r.get("confidence") or "-" for r in rows)
    amb = c.get("ambiguous", 0)
    low = c.get("low", 0)
    usable = c.get("high", 0) + c.get("medium", 0)
    effective = n - amb          # ambiguous 排除出可用集，不计入召回分母
    return {
        "n": n, "high": c.get("high", 0), "medium": c.get("medium", 0),
        "low": low, "ambiguous": amb, "usable": usable,
        "not_found": c.get("-", 0), "effective": effective,
        "recall": (usable / effective) if effective else 0,
        "evidence": sum(len(r.get("evidence") or []) for r in rows),
    }


def main():
    review = load("calibration_manual_review.jsonl")
    rv = {r["name"]: r for r in review}
    lines = ["# 两校名册校准（严格口径：50 人抽样 + 每校 50 例人工复核）", "",
             "日期：2026-12-19。口径：拼音变体 + PubMed 作者级单位核对；单字母缩写变体标 `ambiguous`，不计入确认召回。", ""]
    total = {"n": 0, "usable": 0, "ambiguous": 0, "effective": 0}
    for key in ("北医", "中山医"):
        rows = load(f"calibration_{key}.jsonl")
        s = stat(rows)
        for k in total:
            total[k] += s[k]
        lines += [f"## {key}", "",
                  "| 指标 | 值 |", "|---|---|",
                  f"| 抽样人数 | {s['n']} |",
                  f"| 有效样本（剔除 ambiguous） | {s['effective']} |",
                  f"| high（全拼+院系命中） | {s['high']} |",
                  f"| medium（全拼+学院命中） | {s['medium']} |",
                  f"| low（仅缩写命中） | {s['low']} |",
                  f"| ambiguous（同校同名/单字母缩写/院系冲突） | {s['ambiguous']} |",
                  f"| 未匹配 | {s['not_found']} |",
                  f"| **召回率（usable/有效样本）** | **{s['recall']:.1%}** |",
                  f"| 证据条数 | {s['evidence']} |", ""]
        miss = [r["name"] for r in rows if not r.get("usable")]
        if miss:
            lines += ["未进入可用集：" + "、".join(miss), ""]
        kinds = Counter()
        for r in rows:
            for t in r["tries"]:
                if t.get("graded"):
                    kinds[t["kind"]] += 1
        if kinds:
            lines += ["命中所用变体：" + "、".join(f"{k} {v}" for k, v in kinds.most_common()), ""]
    if total["n"]:
        lines += ["## 合计", "",
                  f"- 抽样 {total['n']} 人，可用（high+medium）{total['usable']} 人，"
                  f"整体召回 {total['usable']/total['effective']:.1%}（有效样本 {total['effective']}）",
                  f"- ambiguous 排除 {total['ambiguous']} 人，不计入召回分母", ""]
    if review:
        vc = Counter(r["verdict"] for r in review)
        wrong = vc.get("wrong", 0) + vc.get("wrong_affiliation", 0) + vc.get("wrong_name", 0)
        usable_n = sum(1 for k in ("北医", "中山医")
                       for r in load(f"calibration_{k}.jsonl") if r.get("usable"))
        lines += ["## 人工复核（每校 50 例）", "",
                  f"- 复核 {len(review)} 例（北医 {sum(1 for r in review if r['school']=='北医')}、"
                  f"中山医 {sum(1 for r in review if r['school']=='中山医')}）",
                  f"- 判定：correct {vc.get('correct',0)}、ambiguous 正确降级 {vc.get('ambiguous_ok',0)}、"
                  f"wrong {wrong}、uncertain {vc.get('uncertain',0)}、漏召回 {vc.get('missed',0)}",
                  f"- **误配率（wrong / usable）**：{wrong}/{usable_n} = "
                  f"{(wrong/usable_n if usable_n else 0):.1%}", "",
                  "| 学校 | 姓名 | 判定 | 成因/依据 |", "|---|---|---|---|"]
        for r in review:
            lines.append(f"| {r['school']} | {r['name']} | {r['verdict']} | {r.get('cause','')[:80]} |")
        lines += ["", "成因分布：" + "、".join(f"{k} {v}" for k, v in
                  Counter(r["verdict"] for r in review).most_common()), ""]
    out = os.path.join(ROOT, "reports", "calibration_two_schools.md")
    open(out, "w", encoding="utf-8").write("\n".join(lines))
    print("->", out, len(lines), "行")


if __name__ == "__main__":
    main()
