"""合并各采集脚本的中间结果，生成 roster/roster.csv 与 roster/roster.jsonl。

合并口径：
  1. 同机构同姓名视为同一人，按 (姓名, 机构) 归并；
  2. 教研室/学系字段互补，不覆盖已填值；
  3. 同一人出现在不同院系（跨系双聘）时保留两行，notes 标注“跨院系兼任”；
  4. 姓名含空格（如“庄 辉”）在采集阶段已合并，此处不再处理。
"""
import csv
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORK = os.path.join(ROOT, ".work")
ROSTER = os.path.join(ROOT, "roster")

COLS = ["name", "institution", "institution_en", "unit", "department", "title",
        "role", "is_graduate_supervisor", "research_area", "source_url",
        "source_type", "accessed_date", "match_confidence", "evidence", "notes"]

INST_EN = {
    "北京大学医学部": "Peking University Health Science Center",
    "中山大学中山医学院": "Sun Yat-sen University Zhongshan School of Medicine",
}


def load(name):
    p = os.path.join(WORK, name)
    if not os.path.exists(p):
        return []
    return [json.loads(line) for line in open(p, encoding="utf-8") if line.strip()]


def norm_bjmu(r):
    title = r.get("title") or ""
    role = "faculty"
    if "专职" in title:
        role = "research_staff"
    return {
        "name": r["name"],
        "institution": "北京大学医学部",
        "unit": r["unit"],
        "department": r.get("department") or "",
        "title": title,
        "role": role,
        "is_graduate_supervisor": r.get("is_graduate_supervisor") or "",
        "research_area": r.get("research_area") or "",
        "source_url": r["source_url"],
        "source_type": "official_university_site",
        "accessed_date": "2026-12-19",
        "notes": r.get("notes") or "",
    }


def norm_zssom(r):
    title = r.get("title") or ""
    role = "research_staff" if "专职" in title else "faculty"
    notes = []
    if r.get("faculty_group"):
        notes.append("学系：" + r["faculty_group"])
    if r.get("post"):
        notes.append("任职：" + r["post"])
    if not r.get("department"):
        notes.append("页面未给出教研室")
    return {
        "name": r["name"],
        "institution": "中山大学中山医学院",
        "unit": "中山大学中山医学院",
        "department": r.get("department") or "",
        "title": title,
        "role": role,
        "is_graduate_supervisor": "",
        "research_area": r.get("area") or "",
        "source_url": "https://zssom.sysu.edu.cn/faculty",
        "source_type": "official_university_site",
        "accessed_date": "2026-12-19",
        "notes": "；".join(notes),
    }


JUNK = {"导师介绍", "教师队伍", "师资队伍", "研究人员", "课题组长", "学术骨干"}


def merge(rows):
    rows = [r for r in rows if r["name"] not in JUNK and len(r["name"]) <= 4]

    """同机构同名归并；不同院系保留多行。"""
    out = []
    index = {}
    for r in rows:
        key = (r["institution"], r["name"])
        cands = index.get(key, [])
        same = None
        for i in cands:
            a, b = out[i]["department"], r["department"]
            if not a or not b or a == b:
                same = i
                break
        if same is None:
            index.setdefault(key, []).append(len(out))
            out.append(dict(r))
            continue
        cur = out[same]
        for f in ("department", "title", "is_graduate_supervisor", "research_area"):
            if not cur[f] and r[f]:
                cur[f] = r[f]
        if r["notes"] and r["notes"] not in cur["notes"]:
            cur["notes"] = "；".join(x for x in [cur["notes"], r["notes"]] if x)
    # 跨院系兼任标注
    by_name = {}
    for r in out:
        by_name.setdefault((r["institution"], r["name"]), []).append(r)
    for (inst, nm), rs in by_name.items():
        if len(rs) > 1:
            for r in rs:
                tag = "跨院系兼任（同校多单位同名）"
                if tag not in r["notes"]:
                    r["notes"] = "；".join(x for x in [r["notes"], tag] if x)
    return out


def main():
    rows = [norm_bjmu(r) for r in load("bjmu_roster.jsonl")]
    rows += [norm_zssom(r) for r in load("zssom_roster.jsonl")]
    rows = merge(rows)
    # 校准结论回填：match_confidence / evidence；low 与 ambiguous 不参与论文归属统计
    cal = {}
    for k in ("北医", "中山医"):
        fp = os.path.join(ROOT, "metadata", f"calibration_{k}.jsonl")
        if not os.path.exists(fp):
            continue
        for line in open(fp, encoding="utf-8"):
            d = json.loads(line)
            cal[(d["institution"], d["name"])] = d
    for r in rows:
        d = cal.get((r["institution"], r["name"]))
        if not d:
            r["match_confidence"] = ""
            r["evidence"] = ""
            continue
        r["match_confidence"] = d.get("confidence") or ""
        ev = d.get("evidence") or []
        r["evidence"] = " | ".join(
            f'{e["pmid"]}:{e["author"]}@{e["aff"][:60]}({e["confidence"]})' for e in ev[:2])
    rows.sort(key=lambda r: (r["institution"], r["unit"], r["department"], r["name"]))
    os.makedirs(ROSTER, exist_ok=True)
    with open(os.path.join(ROSTER, "roster.csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLS, lineterminator="\n")
        w.writeheader()
        for r in rows:
            r = dict(r)
            r["institution_en"] = INST_EN.get(r["institution"], "")
            w.writerow({k: r.get(k, "") for k in COLS})
    with open(os.path.join(ROSTER, "roster.jsonl"), "w", encoding="utf-8") as f:
        for r in rows:
            r = dict(r)
            r["institution_en"] = INST_EN.get(r["institution"], "")
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    import collections
    c = collections.Counter(r["institution"] for r in rows)
    print("总条数", len(rows), dict(c))
    print("唯一姓名", len({(r["institution"], r["name"]) for r in rows}))
    for inst in c:
        sub = [r for r in rows if r["institution"] == inst]
        print(f"  {inst}: 有教研室 {sum(1 for r in sub if r['department'])}/{len(sub)}, "
              f"有职称 {sum(1 for r in sub if r['title'])}, "
              f"单位数 {len({r['unit'] for r in sub})}")


if __name__ == "__main__":
    main()
