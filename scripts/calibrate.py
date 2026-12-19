"""名册校准：拼音变体 + 作者级单位核对（PubMed E-utilities）。

口径
  1. 变体：全拼连写（Gao Guoquan）、分写（Gao Guo Quan）、缩写（Gao GQ）；
  2. 检索用 AUTH + AFF 双条件；命中后必须 efetch 逐作者读 AffiliationInfo 才算“确认”；
  3. 单字母缩写（如 Wang X、Gao G）撞名率高，一律标 ambiguous，不计入确认召回；
  4. 每例留证据：变体、命中 PMID 数、确认数、样本作者串与单位串。

用法：python scripts/calibrate.py [北医|中山医] [样本量]
输出：metadata/calibration_<机构>.jsonl（断点续跑，已存在的姓名跳过）
"""
import json
import os
import random
import re
import sys
import time
import xml.etree.ElementTree as ET

import requests
from pypinyin import lazy_pinyin

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from common import UA  # noqa: E402

EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
AFF_TOKENS = {
    "北京大学医学部": ["Peking University Health Science Center", "Peking University"],
    "中山大学中山医学院": ["Zhongshan School of Medicine", "Sun Yat-sen University"],
}
BROAD = {"Peking University", "Sun Yat-sen University"}
META = os.path.join(ROOT, "metadata")
SEED = 20261219


def sess():
    s = requests.Session()
    s.headers.update({"User-Agent": UA})
    return s


def esearch(s, term, retmax=30):
    r = s.get(f"{EUTILS}/esearch.fcgi", params={
        "db": "pubmed", "term": term, "retmax": retmax,
        "retmode": "json", "sort": "relevance"}, timeout=30)
    if r.status_code != 200:
        return []
    try:
        return r.json()["esearchresult"].get("idlist", [])
    except Exception:
        return []


def efetch(s, pmids):
    if not pmids:
        return None
    r = s.get(f"{EUTILS}/efetch.fcgi", params={
        "db": "pubmed", "id": ",".join(pmids), "retmode": "xml"}, timeout=60)
    if r.status_code != 200:
        return None
    try:
        return ET.fromstring(r.content)
    except Exception:
        return None


def authors(root):
    out = []
    for art in root.iter("PubmedArticle"):
        pmid = art.findtext(".//PMID") or ""
        title = art.findtext(".//ArticleTitle") or ""
        for a in art.iter("Author"):
            ln = a.findtext("LastName") or ""
            fn = a.findtext("ForeName") or ""
            ini = a.findtext("Initials") or ""
            affs = [x.findtext("Affiliation") or "" for x in a.iter("AffiliationInfo")]
            out.append({"pmid": pmid, "title": title[:120], "last": ln,
                        "fore": fn, "initials": ini, "affs": affs})
    return out


def variants(name):
    py = lazy_pinyin(name)
    if len(py) < 2:
        return []
    sur = py[0].capitalize()
    given = [p.capitalize() for p in py[1:]]
    # PubMed 姓名串惯例：首音节首字母大写、其余小写（Li Zhixin），不是 Li ZhiXin
    given_concat = given[0] + "".join(g.lower() for g in given[1:])
    full_concat = sur + " " + given_concat
    full_space = sur + " " + " ".join(given)   # Li Zhi Xin
    initials = sur + " " + "".join(p[0].upper() for p in given)
    vs = [{"q": full_concat, "kind": "full_concat"}]
    if full_space != full_concat:
        vs.append({"q": full_space, "kind": "full_space"})
    # 单字母缩写单独标记，不参与确认召回
    if len(initials.split()[1]) == 1:
        vs.append({"q": initials, "kind": "initial_1", "ambiguous": True})
    else:
        vs.append({"q": initials, "kind": "initial_2"})
    return vs


def aff_ok(rec, tokens):
    for t in tokens:
        for a in rec["affs"]:
            if t.lower() in a.lower():
                return t
    return None


def name_ok(rec, sur, given_initials):
    if rec["last"].lower() != sur.lower():
        return False
    if not rec["fore"]:
        return True
    fi = "".join(w[0] for w in re.split(r"[\s-]+", rec["fore"]) if w).upper()
    return fi.startswith(given_initials) or given_initials.startswith(fi)


def sample_people(rows, n):
    """按 (unit, department) 分层轮转取样，保证院系均衡。"""
    buckets = {}
    for r in rows:
        key = (r["unit"], r["department"])
        buckets.setdefault(key, []).append(r)
    rnd = random.Random(SEED)
    for k in buckets:
        rnd.shuffle(buckets[k])
    keys = sorted(buckets)
    picked, i = [], 0
    while len(picked) < n and any(buckets[k] for k in keys):
        k = keys[i % len(keys)]
        if buckets[k]:
            picked.append(buckets[k].pop())
        i += 1
    return picked


def main():
    inst_key = sys.argv[1] if len(sys.argv) > 1 else "北医"
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 50
    inst = "北京大学医学部" if inst_key == "北医" else "中山大学中山医学院"
    rows = [json.loads(l) for l in open(os.path.join(ROOT, "roster/roster.jsonl"), encoding="utf-8")]
    rows = [r for r in rows if r["institution"] == inst]
    people = sample_people(rows, n)
    os.makedirs(META, exist_ok=True)
    out = os.path.join(META, f"calibration_{inst_key}.jsonl")
    done = set()
    if os.path.exists(out):
        for line in open(out, encoding="utf-8"):
            if line.strip():
                done.add(json.loads(line)["name"])
    s = sess()
    tokens = AFF_TOKENS[inst]
    fh = open(out, "a", encoding="utf-8")
    for p in people:
        if p["name"] in done:
            continue
        rec = {"name": p["name"], "institution": inst, "unit": p["unit"],
               "department": p["department"], "title": p["title"],
               "tries": [], "confirmed": 0, "ambiguous": 0, "status": "not_found",
               "evidence": []}
        for v in variants(p["name"]):
            term_parts = [f'"{v["q"]}"[Author]']
            pmids = []
            for t in tokens:
                pmids = esearch(s, " AND ".join(term_parts + [f'"{t}"[Affiliation]']))
                if pmids:
                    rec["tries"].append({"q": v["q"], "kind": v["kind"],
                                         "aff": t, "ambiguous": bool(v.get("ambiguous")),
                                         "pmids": len(pmids)})
                    break
                time.sleep(0.36)
            if not pmids:
                rec["tries"].append({"q": v["q"], "kind": v["kind"], "aff": "",
                                     "ambiguous": bool(v.get("ambiguous")), "pmids": 0})
                continue
            root = efetch(s, pmids[:20])
            time.sleep(0.36)
            sur = lazy_pinyin(p["name"])[0].capitalize()
            gi = "".join(x[0].upper() for x in lazy_pinyin(p["name"])[1:])
            conf = []
            for a in authors(root) if root is not None else []:
                tok = aff_ok(a, tokens)
                if tok and name_ok(a, sur, gi):
                    conf.append({"pmid": a["pmid"], "author": f'{a["last"]} {a["fore"] or a["initials"]}',
                                 "aff": next((x for x in a["affs"] if tok.lower() in x.lower()), "")[:180],
                                 "aff_token": tok, "title": a["title"],
                                 "ambiguous": bool(v.get("ambiguous"))})
            rec["tries"][-1]["confirmed"] = len(conf)
            if conf:
                rec["evidence"].extend(conf[:3])
                if v.get("ambiguous"):
                    rec["ambiguous"] += len(conf)
                else:
                    rec["confirmed"] += len(conf)
        if rec["confirmed"] > 0:
            rec["status"] = "confirmed"
        elif rec["ambiguous"] > 0:
            rec["status"] = "ambiguous_only"
        elif any(t["pmids"] for t in rec["tries"]):
            rec["status"] = "search_hit_unverified"
        fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
        fh.flush()
        print(f'{p["name"]:4} {rec["status"]:22} confirmed={rec["confirmed"]} '
              f'amb={rec["ambiguous"]} tries={[t["q"] for t in rec["tries"]]}')
    fh.close()


if __name__ == "__main__":
    main()
