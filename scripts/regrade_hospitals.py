"""校准复核：按「附属医院英文串」复核已存证据，拦掉同名跨院误配。

只读已落盘的 calibration_v2_*.jsonl（含每条证据的 aff 原文），不重复请求 PubMed。
输出 manual review json：confirmed / rejected_other_hospital / ambiguous_manual / not_found。
"""
import json
import os
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from calibrate import ROOT, hospital_hit  # noqa: E402


def regrade(key, unit_prefix=""):
    src = os.path.join(ROOT, "metadata", f"calibration_v2_{key}.jsonl")
    recs = [json.loads(l) for l in open(src, encoding="utf-8") if l.strip()]
    out = []
    for r in recs:
        affs = [e.get("aff", "") for e in r.get("evidence", [])]
        st, tok = hospital_hit(r.get("unit", ""), affs)
        item = {"name": r["name"], "unit": r.get("unit", ""),
                "department": r.get("department", ""), "status": r["status"],
                "confidence": r.get("confidence"), "reason": r.get("reason", ""),
                "hospital_check": st, "hospital_token": tok}
        if r["status"] == "not_found":
            item["final"] = "not_found"
        elif st == "miss":
            item["final"] = "rejected_other_hospital"
            item["reason"] = "同名作者在其他附属医院（%s 未出现），按误配拦截" % tok
        elif st == "hit":
            item["final"] = "confirmed"
            item["reason"] = "医院级命中（%s）" % tok
            item["confidence"] = "high" if r["status"] == "confirmed" else "medium"
        elif st == "unmapped":
            if r["status"] == "confirmed":
                item["final"] = "confirmed"
                item["reason"] = (r.get("reason") or "") + "；单位未入医院表，医院级无法复核"
            else:
                item["final"] = "ambiguous_manual"
        else:
            item["final"] = r["status"]
        out.append(item)

    dst = os.path.join(ROOT, "metadata", f"calibration_hospital_review_v2_{key}.json")
    cnt = Counter(x["final"] for x in out)
    json.dump({"key": key, "total": len(out), "counts": dict(cnt), "records": out},
              open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(key, "总", len(out), dict(cnt))
    for x in out:
        if x["final"] in ("rejected_other_hospital", "ambiguous_manual"):
            print("  -", x["name"], x["unit"], "->", x["final"], "|", x["reason"][:60])
    return dst


if __name__ == "__main__":
    for k in (sys.argv[1:] or ["复旦大学"]):
        regrade(k)
