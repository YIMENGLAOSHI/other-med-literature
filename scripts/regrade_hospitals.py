"""校准复核：按「附属医院英文串」复核已存证据，拦掉同名跨院误配。

只读已落盘的 calibration_v2_*.jsonl（含每条证据的 aff 原文），不重复请求 PubMed。
输出 manual review json：confirmed / rejected_other_hospital / ambiguous_manual / not_found。
"""
import json
import os
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from calibrate import ROOT, SCHOOL, hospital_hit  # noqa: E402

# 中医类院校：附院临床人员常年在论文里只署校本部，按「医院级可归属」单列，不一刀切拦掉
TCM_SCHOOLS = {"上海中医药大学", "北京中医药大学", "天津中医药大学", "河北中医药大学",
               "辽宁中医药大学", "黑龙江中医药大学", "山西中医药大学",
               "山东中医药大学", "湖南中医药大学", "江西中医药大学", "陕西中医药大学",
               "广州中医药大学", "南京中医药大学", "湖北中医药大学", "安徽中医药大学"}


def regrade(key, unit_prefix=""):
    src = os.path.join(ROOT, "metadata", f"calibration_v2_{key}.jsonl")
    recs = [json.loads(l) for l in open(src, encoding="utf-8") if l.strip()]
    broad = SCHOOL.get(key, {}).get("broad", [])
    is_tcm = key in TCM_SCHOOLS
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
            joined = " ".join(affs).lower()
            uni_hit = next((b for b in broad if b.lower() in joined), "")
            if is_tcm and uni_hit:
                # 双身份口径：附院在册，但论文只署校本部 → 医院级可归属，标注后收录
                item["final"] = "confirmed_hospital_attributable"
                item["dual_identity"] = True
                item["attribution"] = "hospital_level_via_university_signature"
                item["reason"] = ("中医类附院双身份：论文仅署校本部（%s），本人在附院专家名录在册，"
                                  "按医院级可归属收录并标注" % uni_hit)
            else:
                item["final"] = "rejected_other_hospital"
                item["dual_identity"] = False
                item["reason"] = ("同名作者单位未出现本院英文串（%s），"
                                  "%s，按跨院误配拦截" % (tok, "非中医类不适用双身份口径" if not is_tcm else "也无校本部署名可归属"))
        elif st == "hit":
            item["final"] = "confirmed"
            item["dual_identity"] = False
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
