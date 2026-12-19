"""核对画像评级与各批次回报是否一致（防止抽取口径漂移）。

逐批读取 reports/critique_*.json 中记录的评级分布，用 build_profile.parse_rating
对同一批 pid 重算，逐档比对；同时处理两份 order 文件（HTML round2/round3），
因为这两批的报告里没有逐篇 pid 列表。

用法：python3 profile/verify_batches.py
输出：profile/batch_reconciliation.csv 与终端表格
"""
import csv
import glob
import json
import os
import re
import sys
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "profile"))
import importlib.util

spec = importlib.util.spec_from_file_location("bp", os.path.join(ROOT, "profile", "build_profile.py"))
bp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bp)

CRIT = os.path.join(ROOT, "critiques")
REP = os.path.join(ROOT, "reports")

# order 文件 → 对应报告
ORDER_MAP = [
    ("critique_order_html_round2.json", "critique_html_round2_127.json"),
    ("critique_order_html_round3.json", "critique_html_round3_42.json"),
]


def rating_of(pid):
    return bp.parse_rating(open(os.path.join(CRIT, pid, "verdict.md"), encoding="utf-8").read())[1]


def norm_reported(rep):
    """把报告里的原始档位词按画像映射归一（中低→中偏低、有限→中、可信→高），
    使比对不受标签写法影响；档位词本身不参与比对，语义一致性由映射保证。"""
    out = Counter()
    for k, v in rep.items():
        out[bp.RATING_NORM.get(k, k)] += v
    return out


def fmt(counter):
    return "、".join(f"{k}{counter[k]}" for k in bp.LEVELS if counter.get(k))


def main():
    rows = []
    for fp in sorted(glob.glob(os.path.join(REP, "critique_*batch*.json"))):
        d = json.load(open(fp, encoding="utf-8"))
        reported = d.get("rating") or d.get("ratings") or {}
        pids = [x["pid"] if isinstance(x, dict) else x for x in d.get("items", [])]
        if not pids:
            continue
        got = Counter(rating_of(p) for p in pids)
        rows.append({
            "批次": os.path.basename(fp),
            "篇数": len(pids),
            "报告分布": "、".join(f"{k}{v}" for k, v in reported.items()),
            "重算分布": fmt(got),
            "一致": "是" if got == norm_reported(reported) else "否",
            "_rep": reported, "_got": got,
        })

    for order_name, report_name in ORDER_MAP:
        op = os.path.join(REP, order_name)
        if not os.path.exists(op):
            continue
        order = json.load(open(op, encoding="utf-8"))
        pids = [x["pid"] if isinstance(x, dict) else x for x in order]
        got = Counter(rating_of(p) for p in pids)
        rp = os.path.join(REP, report_name)
        reported = {}
        if os.path.exists(rp):
            d = json.load(open(rp, encoding="utf-8"))
            reported = d.get("ratings") or {}
        rows.append({
            "批次": f"{order_name} → {report_name}",
            "篇数": len(pids),
            "报告分布": "、".join(f"{k}{v}" for k, v in reported.items()),
            "重算分布": fmt(got),
            "一致": "是" if got == norm_reported(reported) else "否",
            "_rep": reported, "_got": got,
        })

    # 第二轮核对：报告里按学校拆分的分布
    rp = os.path.join(REP, "critique_html_round2_127.json")
    if os.path.exists(rp):
        d = json.load(open(rp, encoding="utf-8"))
        by_school = d.get("ratings_by_school") or {}
        if by_school:
            order = json.load(open(os.path.join(REP, "critique_order_html_round2.json"), encoding="utf-8"))
            for school, rep in by_school.items():
                pids = [x["pid"] for x in order if x["school"] == school]
                got = Counter(rating_of(p) for p in pids)
                rows.append({
                    "批次": f"html_round2/{school}",
                    "篇数": len(pids),
                    "报告分布": "、".join(f"{k}{v}" for k, v in rep.items()),
                    "重算分布": fmt(got),
                    "一致": "是" if got == norm_reported(rep) else "否",
                    "_rep": rep, "_got": got,
                })

    out = os.path.join(ROOT, "profile", "batch_reconciliation.csv")
    with open(out, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["批次", "篇数", "报告分布", "重算分布", "一致"])
        w.writeheader()
        for r in rows:
            w.writerow({k: r[k] for k in ("批次", "篇数", "报告分布", "重算分布", "一致")})

    for r in rows:
        print(f"{r['一致']}  {r['批次']}  n={r['篇数']}  报告[{r['报告分布']}]  重算[{r['重算分布']}]")
    bad = [r for r in rows if r["一致"] != "是"]
    print(f"\n共 {len(rows)} 项，一致 {len(rows) - len(bad)} 项，不一致 {len(bad)} 项")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
