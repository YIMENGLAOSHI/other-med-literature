"""按校采集论文元数据与代表作（v2 主要单位优先口径）。

用法：python scripts/harvest_metadata.py 北医
输入：roster/*.jsonl（该校名册）、metadata/calibration_v2_<校>.jsonl（v2 匹配结论）
输出：metadata/papers_<key>.jsonl、metadata/representatives_<key>.jsonl

口径：
- 只用 v2 中 usable=True 的教师，且只认第一 aff（主要单位）；
- 姓名需精确匹配（全拼或首字母串全等），缩写仅姓+单字母不入库；
- OA 判定取 Europe PMC isOpenAccess；付费墙只留元数据，不下载。
"""
import json
import os
import re
import sys
import time
import xml.etree.ElementTree as ET

import requests

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import calibrate as C  # noqa: E402

EPMC = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
# 中医类院校：附院人员论文只署校本部时按医院级可归属，不一刀切拦掉
C_TCM = {"上海中医药大学", "北京中医药大学", "天津中医药大学", "河北中医药大学",
         "辽宁中医药大学", "黑龙江中医药大学", "山东中医药大学",
         "湖南中医药大学", "江西中医药大学", "陕西中医药大学"}


def load(p):
    return [json.loads(l) for l in open(os.path.join(ROOT, p), encoding="utf-8") if l.strip()]


def epmc_oa(s, pmid):
    try:
        r = s.get(EPMC, params={"query": f"EXT_ID:{pmid} AND SRC:MED", "format": "json",
                                "resultType": "core", "pageSize": 1}, timeout=20)
        if r.status_code != 200:
            return None
        res = r.json().get("resultList", {}).get("result", [])
        if not res:
            return None
        d = res[0]
        return {"oa": d.get("isOpenAccess") == "Y", "doi": d.get("doi") or "",
                "journal": (d.get("journalInfo") or {}).get("journal", {}).get("title") or "",
                "cites": d.get("citedByCount") or 0}
    except Exception:
        return None


def main():
    key = sys.argv[1]
    inst = {"北医": "北京大学医学部", "中山医": "中山大学中山医学院",
            "河北医科": "河北医科大学", "同济": "同济大学", "同济大学": "同济大学",
            "复旦大学": "复旦大学", "上海交通大学": "上海交通大学",
            "上海中医药大学": "上海中医药大学",
            "北京中医药大学": "北京中医药大学", "北京协和医学院": "北京协和医学院",
            "首都医科大学": "首都医科大学", "天津中医药大学": "天津中医药大学",
            "天津医科大学": "天津医科大学",
            "承德医学院": "承德医学院", "河北中医药大学": "河北中医药大学",
            "邢台医学院": "邢台医学院", "山西医科大学": "山西医科大学",
            "山西医药学院": "山西医药学院", "山西中医药大学": "山西中医药大学",
            "长治医学院": "长治医学院", "内蒙古医科大学": "内蒙古医科大学",
            "晋中健康学院": "晋中健康学院",
            "内蒙古科技大学包头医学院": "内蒙古科技大学包头医学院",
            "山西大同大学医学院": "山西大同大学医学院",
            "河北北方学院": "河北北方学院",
            "承德护理职业学院": "承德护理职业学院",
            "中国医科大学": "中国医科大学", "大连医科大学": "大连医科大学",
            "锦州医科大学": "锦州医科大学", "辽宁中医药大学": "辽宁中医药大学",
            "吉林医药学院": "吉林医药学院", "牡丹江医科大学": "牡丹江医科大学",
            "黑龙江中医药大学": "黑龙江中医药大学", "齐齐哈尔医学院": "齐齐哈尔医学院",
            "山东中医药大学": "山东中医药大学", "湖南中医药大学": "湖南中医药大学",
            "江西中医药大学": "江西中医药大学", "陕西中医药大学": "陕西中医药大学",
            "山东第一医科大学": "山东第一医科大学", "山东医药大学": "山东医药大学",
            "河南医药大学": "河南医药大学",
            "广州中医药大学": "广州中医药大学",
            "南京中医药大学": "南京中医药大学", "湖北中医药大学": "湖北中医药大学",
            "安徽中医药大学": "安徽中医药大学", "安徽医科大学": "安徽医科大学",
            "厦门医学院": "厦门医学院"}[key]
    cal = load(f"metadata/calibration_v2_{key}.jsonl")
    ok = {r["name"]: r for r in cal if r.get("usable")}
    rows = []
    for fn in sorted(os.listdir(os.path.join(ROOT, "roster"))):
        if fn.endswith(".jsonl"):
            rows += [r for r in load(f"roster/{fn}") if r.get("institution") == inst]
    by = {}
    for r in rows:
        by.setdefault(r["name"], r)
    school = C.SCHOOL[inst]
    s = C.sess()
    papers, reps = {}, []
    # 断点续采：已落盘的论文先读回，已有论文的教师跳过
    pf = os.path.join(ROOT, f"metadata/papers_{key}.jsonl")
    if os.path.exists(pf):
        for line in open(pf, encoding="utf-8"):
            if line.strip():
                r = json.loads(line)
                papers[r["pid"]] = r
    done_names = {r["name"] for r in papers.values()}
    print("续采：已有论文", len(papers), "篇 /", len(done_names), "人", flush=True)
    for name, c in ok.items():
        if name in done_names:
            continue
        p = by.get(name)
        if not p:
            continue
        sur, given = C.parts(name)
        concat = given[0] + "".join(x.lower() for x in given[1:]) if given else ""
        space = " ".join(given)
        ini = "".join(x[0].upper() for x in given)
        mine = C.DEPT_TOKENS.get(p.get("department") or "", [])
        got = []
        for v in C.variants(name)[:3]:
            if v.get("ambiguous"):
                continue
            # 同一学校可能有多个英文写法（如 Chengde Medical University / College），逐个试
            for bt in (["Peking University"] if key == "北医" else school["broad"]):
                term = f'"{v["q"]}"[Author] AND "{bt}"[Affiliation]'
                ids = C.esearch(s, term, 20)
                time.sleep(0.6)
                if not ids:
                    continue
                root = C.efetch(s, ids[:20])
                time.sleep(0.6)
                for a in C.authors(root):
                    if not C.name_ok(a, sur, concat, space, ini):
                        continue
                    affs = [x for x in a["affs"] if x.strip()]
                    if not affs:
                        continue
                    prim = affs[0]
                    if not any(t.lower() in prim.lower() for t in school["unit_tokens"]):
                        continue
                    # 附属医院人员：主要单位必须出现该院英文串；中医类附院允许「仅署校本部」的双身份，
                    # 按医院级可归属收录并标注 attribution_level=hospital_attributable
                    dual = False
                    if C.hospital_hit(p.get("unit") or "", [prim])[0] == "miss":
                        if inst in C_TCM and any(t.lower() in prim.lower() for t in school["broad"]):
                            dual = True
                        else:
                            continue
                    dept_ok = any(t.lower() in prim.lower() for t in mine) if mine else False
                    got.append({"pmid": a["pmid"], "title": a["title"], "aff": prim[:200],
                                "dept_ok": dept_ok, "dual": dual})
                if got:
                    break
            if got:
                break
        for g in got:
            if g["pmid"] in papers:
                continue
            oa = epmc_oa(s, g["pmid"]) or {}
            time.sleep(0.3)
            papers[g["pmid"]] = {
                "pid": g["pmid"], "institution": inst, "name": name,
                "department": p.get("department") or "", "unit": p.get("unit") or "",
                "title": g["title"], "aff": g["aff"], "doi": oa.get("doi", ""),
                "journal": oa.get("journal", ""), "cites": oa.get("cites", 0),
                "oa": bool(oa.get("oa")), "access": "oa" if oa.get("oa") else "paywalled",
                "dept_level": g["dept_ok"],
                "attribution_level": ("hospital_attributable" if g["dual"] else
                                      "department" if g["dept_ok"] else "school"),
                "source": "pubmed+europepmc", "accessed_date": "2026-12-19",
            }
        print(f'{name:6} {len(got):3} 篇', flush=True)
        # 逐人落盘，长跑被中断也不丢已采结果
        with open(os.path.join(ROOT, f"metadata/papers_{key}.jsonl"), "w", encoding="utf-8") as f:
            for r in sorted(papers.values(), key=lambda x: (-x["cites"], x["pid"])):
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
    pl = sorted(papers.values(), key=lambda x: (-x["cites"], x["pid"]))
    with open(os.path.join(ROOT, f"metadata/papers_{key}.jsonl"), "w", encoding="utf-8") as f:
        for r in pl:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    # 代表作只收归属明确的论文：同校同名的教师整体不进代表作；优先 department 级
    cal_dup = {r["name"] for r in cal if r.get("name_dup")}
    byname = {}
    for r in pl:
        if r["name"] in cal_dup:
            continue
        byname.setdefault(r["name"], []).append(r)
    for name, lst in byname.items():
        lst = sorted(lst, key=lambda x: (not x["dept_level"], -x["cites"]))
        for r in lst[:3]:
            reps.append({**r, "rank": lst.index(r) + 1})
    with open(os.path.join(ROOT, f"metadata/representatives_{key}.jsonl"), "w", encoding="utf-8") as f:
        for r in reps:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    oa = sum(1 for r in pl if r["access"] == "oa")
    print(f"\n{key}: 教师 {len(byname)}/{len(ok)}，论文 {len(pl)}，OA {oa}，付费墙 {len(pl)-oa}，"
          f"代表作覆盖 {len(byname)} 人 / {len(reps)} 篇")


if __name__ == "__main__":
    main()
