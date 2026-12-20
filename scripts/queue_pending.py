"""盘点待批队列：OA 全文存量 − 已批判 = 待批，按 单位 → 科室 → 年份(新到旧) 排，代表作优先。

口径：
- 存量：metadata/papers_<校>.jsonl 中 oa=true 或 access=oa 的篇目（全文可得）；
- 已批：critiques/<pid>/ 存在（含 4 文件）；
- 代表作：metadata/representatives_<校>.jsonl 的 rank（该校按被引/期刊的代表作排序）；
- 年份：reports/year_lookup_all.json，缺失或明显异常（>当前年）记「未知」，排在最后。

用法：
  python3 scripts/queue_pending.py                  # 打印总览 + 写 reports/pending_queue.csv
  python3 scripts/queue_pending.py --school 同济大学 --limit 24 --out reports/batch_next.json
"""
import argparse
import csv
import glob
import json
import os
import re
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
META = os.path.join(ROOT, "metadata")
CRIT = os.path.join(ROOT, "critiques")
REP = os.path.join(ROOT, "reports")
THIS_YEAR = 2026


def load_papers():
    out = {}
    for fp in sorted(glob.glob(os.path.join(META, "papers_*.jsonl"))):
        for line in open(fp, encoding="utf-8"):
            if not line.strip():
                continue
            d = json.loads(line)
            pid = str(d.get("pid") or "")
            if not pid:
                continue
            d["_school_file"] = os.path.basename(fp).replace("papers_", "").replace(".jsonl", "")
            # 同一 pid 可能在校内多份记录里出现，优先保留 OA 记录
            if pid not in out or (d.get("oa") and not out[pid].get("oa")):
                out[pid] = d
    return out


def load_representatives():
    rank = {}
    for fp in glob.glob(os.path.join(META, "representatives_*.jsonl")):
        for line in open(fp, encoding="utf-8"):
            if not line.strip():
                continue
            d = json.loads(line)
            pid = str(d.get("pid") or "")
            r = d.get("rank")
            if pid and isinstance(r, int):
                rank[pid] = r
    return rank


def load_years():
    fp = os.path.join(REP, "year_lookup_all.json")
    if not os.path.exists(fp):
        return {}
    raw = json.load(open(fp, encoding="utf-8"))
    out = {}
    for pid, v in raw.items():
        y = v.get("year") if isinstance(v, dict) else v
        if isinstance(y, int) and 1950 <= y <= THIS_YEAR:
            out[str(pid)] = y
    return out


def done_pids():
    return {d for d in os.listdir(CRIT)
            if os.path.isdir(os.path.join(CRIT, d)) and not d.startswith("_")
            and os.path.exists(os.path.join(CRIT, d, "verdict.md"))}


def dept_kind(dept):
    if not dept:
        return "未标注"
    return "学科代码" if re.fullmatch(r"\d{4,6}[A-Z]?\d?", dept) else "名称"


def build():
    papers = load_papers()
    reps = load_representatives()
    years = load_years()
    done = done_pids()
    oa = {p for p, d in papers.items() if d.get("oa") or d.get("access") == "oa"}
    pending = [p for p in oa if p not in done]
    rows = []
    for p in pending:
        d = papers[p]
        rows.append({
            "pid": p,
            "单位": d.get("institution", ""),
            "科室": d.get("department", ""),
            "科室标注类型": dept_kind(d.get("department", "")),
            "教师": d.get("name", ""),
            "年份": years.get(p, ""),
            "代表作排名": reps.get(p, ""),
            "cites": d.get("cites", ""),
            "journal": d.get("journal", ""),
            "doi": d.get("doi", ""),
            "access": d.get("access", ""),
            "attribution_level": d.get("attribution_level", ""),
            "title": d.get("title", ""),
        })
    # 单位按待批量降序；同单位内科室按待批量降序；同科室内年份新到旧；代表作排在同年前面
    by_school = Counter(r["单位"] for r in rows)
    by_dept = Counter((r["单位"], r["科室"]) for r in rows)
    school_order = {s: i for i, (s, _) in enumerate(by_school.most_common())}
    rows.sort(key=lambda r: (
        school_order.get(r["单位"], 99),
        -by_dept[(r["单位"], r["科室"])],
        r["科室"] == "",
        -(r["年份"] if isinstance(r["年份"], int) else 0),
        0 if r["代表作排名"] != "" else 1,
        r["代表作排名"] if r["代表作排名"] != "" else 10 ** 6,
        -int(r["cites"] or 0),
        r["pid"],
    ))
    return rows, oa, done, by_school, by_dept


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--school", default="")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--out", default=os.path.join(REP, "pending_queue.json"))
    args = ap.parse_args()

    rows, oa, done, by_school, by_dept = build()
    sel = [r for r in rows if not args.school or r["单位"] == args.school]
    if args.limit:
        sel = sel[:args.limit]

    csv_path = os.path.join(REP, "pending_queue.csv")
    fields = ["pid", "单位", "科室", "科室标注类型", "教师", "年份", "代表作排名", "cites",
              "journal", "doi", "access", "attribution_level", "title"]
    with open(csv_path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for r in rows:
            w.writerow({k: r[k] for k in fields})
    json.dump(sel, open(args.out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    print(f"OA 全文存量 {len(oa)}；已批 {len(oa & done)}；待批 {len(rows)}")
    print("按单位：")
    for s, n in by_school.most_common():
        d = sum(1 for r in rows if r["单位"] == s and r["代表作排名"] != "")
        print(f"  {s}: 待批 {n}（其中代表作 {d}）")
    print("按科室（前 12）：")
    for (s, dp), n in by_dept.most_common(12):
        print(f"  {s} / {dp or '（未标注）'}: {n}")
    yrs = Counter(r["年份"] if r["年份"] != "" else "未知" for r in rows)
    print("按年份（前 8）：", ", ".join(f"{y}:{n}" for y, n in sorted(
        yrs.items(), key=lambda kv: -(kv[0] if isinstance(kv[0], int) else 0))[:8]))
    print(f"队列已写 reports/pending_queue.csv；本次选取 {len(sel)} 篇 → {args.out}")
    print("前 10 篇：")
    for r in sel[:10]:
        flag = f"代表作#{r['代表作排名']}" if r["代表作排名"] != "" else "—"
        print(f"  {r['pid']} {r['单位']}/{r['科室'] or '未标注'} {r['年份'] or '年份未知'} "
              f"引{r['cites']} {flag} {r['title'][:60]}")


if __name__ == "__main__":
    main()
