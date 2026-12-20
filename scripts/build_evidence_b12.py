"""生成 reports/evidence_b12.json：候选排序、WAF 截断量化、四校统计与缺口。

用法：python scripts/build_evidence_b12.py
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCHOOLS = ["山东中医药大学", "湖南中医药大学", "江西中医药大学", "陕西中医药大学"]


def load(p):
    if not os.path.exists(os.path.join(ROOT, p)):
        return []
    return [json.loads(l) for l in open(os.path.join(ROOT, p), encoding="utf-8") if l.strip()]


def main():
    matrix = json.load(open(os.path.join(ROOT, ".work/b12/probe_matrix.json"), encoding="utf-8"))
    out = {"batch": "b12", "date": "2026-12-20",
           "selection": matrix["criterion"],
           "probe_matrix": matrix["candidates"],
           "ranking": matrix["ranking"],
           "waf_truncation": {}, "schools": {}}
    for s in SCHOOLS:
        log = json.load(open(os.path.join(ROOT, ".work/b12", f"harvest_log_{s}.json"), encoding="utf-8"))
        page_rows = [l for l in log["log"] if l["page"] != "detail"]
        detail_rows = [l for l in log["log"] if l["page"] == "detail"]
        blocked = [l for l in log["log"] if l["status"] != 200]
        out["waf_truncation"][s] = {
            "pages_total": len(page_rows), "detail_pages_total": len(detail_rows),
            "pages_ok": sum(1 for l in log["log"] if l["status"] == 200),
            "pages_bad": len(blocked), "blocked_from": (blocked[0]["page"] if blocked else None),
            "rows_cut_by_waf": 0 if not blocked else None,
            "supply_cut": 0, "fetch_failed": len(blocked)}
        roster = load(f"roster/roster_{s}_deep.jsonl")
        cal = load(f"metadata/calibration_v2_{s}.jsonl")
        revp = os.path.join(ROOT, "metadata", f"calibration_hospital_review_v2_{s}.json")
        rev = json.load(open(revp, encoding="utf-8")) if os.path.exists(revp) else {"counts": {}}
        papers = load(f"metadata/papers_{s}.jsonl")
        reps = load(f"metadata/representatives_{s}.jsonl")
        man = load(f"metadata/oa_manifest_{s}.jsonl")
        oa = sum(1 for p in papers if p.get("access") == "oa")
        shards = {}
        for i in (0, 1):
            sp = os.path.join(ROOT, "metadata", f"calibration_v2_{s}_s{i}.jsonl")
            if os.path.exists(sp):
                shards[f"s{i}"] = len(load(f"metadata/calibration_v2_{s}_s{i}.jsonl"))
        out["schools"][s] = {
            "roster_rows": len(roster), "roster_unique_names": len({r["name"] for r in roster}),
            "est": next((c["est"] for c in matrix["candidates"] if c["school"] == s), None),
            "calibration_shards": shards,
            "calibration_total": len(cal), "calibration_unique_names": len({r["name"] for r in cal}),
            "calibration_usable": sum(1 for r in cal if r.get("usable")),
            "regrade": rev["counts"],
            "papers": len(papers), "oa": oa, "paywalled": len(papers) - oa,
            "representatives": len(reps), "rep_people": len({r["name"] for r in reps}),
            "fulltext_files": len(man), "fulltext_gap": oa - len(man)}
    json.dump(out, open(os.path.join(ROOT, "reports", "evidence_b12.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print(json.dumps({k: v for k, v in out["schools"].items()}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
