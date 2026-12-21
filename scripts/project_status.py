"""项目累计状态复算：按批次统计学校数、入册人数、论文、OA、全文与缺口。

用法：python scripts/project_status.py
读取：roster/batch_plan.csv、roster/*.jsonl、metadata/papers_*.jsonl、metadata/oa_manifest_*.jsonl
输出：reports/project_status.json，并在终端打印 b03–b12 表与累计值。

口径：
- 入册人数 = 该校全部 roster 文件的行数（与 b11 报告一致，已对 b11 四校回验）；
- 论文 = metadata/papers_<校>.jsonl 行数；OA = access=="oa"；
- 全文 = metadata/oa_manifest_<校>.jsonl 行数（每行一份落地全文）；
- 缺口 = OA - 全文。
"""
import csv
import glob
import json
import os
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ALIAS = {"北医": "北京大学医学部", "中山医": "中山大学中山医学院", "河北医科": "河北医科大学"}
# 可用入口数：b03–b08 为当时报告的定性回填（b11 报告表一注†‡），b09–b12 为实测
ENTRIES = {"b03": "3.0†", "b04": "3.0†", "b05": "0.5‡", "b06": "2.0‡", "b07": "0.75‡",
           "b08": "0.75‡", "b09": "1.0", "b10": "1.5", "b11": "1.0", "b12": "1.0", "b13": "1.0", "b14": "1.0", "b15": "1.0", "b16": "1.0", "b17": "1.0"}


def load(p):
    return [json.loads(l) for l in open(p, encoding="utf-8") if l.strip()]


def main():
    batches = {}
    with open(os.path.join(ROOT, "roster", "batch_plan.csv"), encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if row["batch"].startswith("b") and row["batch"][1:].isdigit():
                batches[row["batch"]] = [x for x in row["schools"].split("；") if x]
    roster = defaultdict(list)
    for p in glob.glob(os.path.join(ROOT, "roster", "*.jsonl")):
        for r in load(p):
            roster[r["institution"]].append(r)
    papers = defaultdict(list)
    for p in glob.glob(os.path.join(ROOT, "metadata", "papers_*.jsonl")):
        for r in load(p):
            papers[r["institution"]].append(r)
    man = Counter()
    for p in glob.glob(os.path.join(ROOT, "metadata", "oa_manifest_*.jsonl")):
        k = os.path.basename(p)[len("oa_manifest_"):-len(".jsonl")]
        man[ALIAS.get(k, k)] += len(load(p))

    out = {"date": "2026-12-21", "batches": [], "cumulative": {}}
    seen = set()
    done = [b for b in sorted(batches) if "b03" <= b <= "b17"]
    for b in done:
        schools = batches[b]
        seen.update(schools)
        n_rows = sum(len(roster.get(s, [])) for s in schools)
        n_roster = sum(len({r["name"] for r in roster.get(s, [])}) for s in schools)
        n_paper = sum(len(papers.get(s, [])) for s in schools)
        n_oa = sum(1 for s in schools for r in papers.get(s, []) if r.get("access") == "oa")
        n_ft = sum(man.get(s, 0) for s in schools)
        out["batches"].append({
            "batch": b, "schools": len(schools), "school_names": schools,
            "roster_rows": n_rows, "roster": n_roster, "papers": n_paper, "oa": n_oa, "fulltext": n_ft,
            "gap": n_oa - n_ft, "entries": ENTRIES.get(b, ""),
            "schools_with_roster": sum(1 for s in schools if roster.get(s)),
            "schools_with_fulltext": sum(1 for s in schools if man.get(s)),
        })
    c = Counter()
    for x in out["batches"]:
        for k in ("schools", "roster_rows", "roster", "papers", "oa", "fulltext", "gap"):
            c[k] += x[k]
    unbatched = sorted(set(roster) - seen)
    pilot = ["北京大学医学部", "中山大学中山医学院"]
    out["cumulative"] = {"batches": len(out["batches"]), **dict(c),
                         "roster_institutions": len(roster),
                         "pilot_rosters": {s: len(roster[s]) for s in pilot if s in roster},
                         "pilot_papers": {s: len(papers[s]) for s in pilot if s in papers},
                         "pilot_fulltext": {s: man[s] for s in pilot if man[s]},
                         "unbatched_rosters": unbatched,
                         "unbatched_roster_rows": sum(len(roster[s]) for s in unbatched),
                         "papers_institutions": len(papers),
                         "fulltext_total_files": sum(man.values())}
    json.dump(out, open(os.path.join(ROOT, "reports", "project_status.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print("| 批次 | 学校数 | 名册行 | 去重人数 | 论文 | OA | 全文 | 缺口 | 可用入口数 |")
    print("|---|---:|---:|---:|---:|---:|---:|---:|---:|")
    for x in out["batches"]:
        print(f"| {x['batch']} | {x['schools']} | {x['roster_rows']} | {x['roster']} | {x['papers']} | {x['oa']} | "
              f"{x['fulltext']} | {x['gap']} | {x['entries']} |")
    print(json.dumps(out["cumulative"], ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
