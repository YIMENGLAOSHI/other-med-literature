"""生成「不可核验教师清单」（other-med-literature 仓）。

只对名册中尚无 match_confidence 的条目做检索（已有 high/medium 的不入清单）。
判定口径与 calibrate.py 一致：PubMed 作者级 affiliation + 院系核对。
输出：reports/unverifiable_faculty.csv、reports/unverifiable_faculty.md
"""
import csv
import json
import os
import re
import sys
import time
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import calibrate as C  # noqa: E402

DATE = "2026-12-19"
OUTJ = os.path.join(ROOT, ".work", "unverif.jsonl")


def load(p):
    return [json.loads(l) for l in open(os.path.join(ROOT, p), encoding="utf-8") if l.strip()]


def check(s, row):
    sur, given = C.parts(row["name"])
    if not given:
        return "roster_parse_suspect", "姓名无法转写为拼音", []
    concat = given[0] + "".join(x.lower() for x in given[1:])
    space = " ".join(given)
    ini = "".join(x[0].upper() for x in given)
    inst = row["institution"]
    school = C.SCHOOL.get(inst) or {"unit_tokens": [], "broad": []}
    pmids_all, hits, used = [], [], []
    for v in C.variants(row["name"])[:2]:
        if v.get("ambiguous"):
            continue
        for t in school.get("broad", []):
            term = f'"{v["q"]}"[Author] AND "{t}"[Affiliation]'
            used.append(term)
            ids = C.esearch(s, term, 10)
            time.sleep(0.9)
            pmids_all += ids
            if not ids:
                continue
            root = C.efetch(s, ids[:10])
            time.sleep(0.9)
            for a in C.authors(root):
                if not C.name_ok(a, sur, concat, space, ini):
                    continue
                c, why = C.grade(row, a, v["kind"], False, school)
                hits.append({"pmid": a["pmid"], "aff": C.pick_aff(a["affs"], row.get("department"), t)[:160],
                             "confidence": c, "reason": why, "q": v["q"]})
    best = None
    rank = {"high": 3, "medium": 2, "low": 1, "ambiguous": 0}
    for h in hits:
        if not h["confidence"]:
            continue
        if not best or rank[h["confidence"]] > rank[best["confidence"]]:
            best = h
    if best and best["confidence"] in ("high", "medium"):
        return "", "", used
    if not pmids_all:
        return "no_index_found", "", used
    if best and best["confidence"] == "ambiguous":
        return "ambiguous_name", json.dumps(best, ensure_ascii=False), used
    if hits:
        return "no_affiliation_match", json.dumps(hits[0], ensure_ascii=False), used
    return "no_affiliation_match", json.dumps({"pmid": pmids_all[0], "aff": "", "confidence": "",
                                               "reason": "姓名命中但作者级单位未对上"}, ensure_ascii=False), used


def main():
    shard = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    shards = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    rows = load("roster/roster.jsonl")
    todo = [r for r in rows if not r.get("match_confidence")]
    todo = [r for i, r in enumerate(todo) if i % shards == shard]
    done = set()
    if os.path.exists(OUTJ):
        for line in open(OUTJ, encoding="utf-8"):
            if line.strip():
                done.add(json.loads(line)["name"] + "|" + json.loads(line)["department"])
    s = C.sess()
    f = open(OUTJ, "a", encoding="utf-8")
    for r in todo:
        k = r["name"] + "|" + (r.get("department") or "")
        if k in done:
            continue
        code, ev, used = check(s, r)
        rec = {"name": r["name"], "institution": r["institution"], "department": r.get("department") or "",
               "title": r.get("title") or "", "unit": r.get("unit") or "", "reason_code": code,
               "evidence": ev, "queries": used[:3], "source_url": r.get("source_url") or ""}
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        f.flush()
        print(f'{r["name"]:4} {code or "ok":22} {r["department"] or "-"}', flush=True)


if __name__ == "__main__":
    main()
