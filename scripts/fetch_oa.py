"""OA 全文抓取：PDF → JATS/XML → HTML，原件入库；并生成批判用文本。

用法：python scripts/fetch_oa.py 北医 [上限篇数]
输出：papers/oa/<pid>.{pdf,xml,html}、metadata/oa_manifest_<校>.jsonl、
      critiques/_texts/<pid>.txt（7 行元数据头）、critiques/_batches/<校>_batch01.txt
"""
import hashlib
import json
import os
import re
import sys
import time

import requests
from bs4 import BeautifulSoup

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from common import UA  # noqa: E402

EPMC = "https://www.ebi.ac.uk/europepmc/webservices/rest"
CAP_N, CAP_B = 200, 650 * 1024 * 1024


def load(p):
    return [json.loads(l) for l in open(os.path.join(ROOT, p), encoding="utf-8") if l.strip()]


def meta(s, pmid):
    r = s.get(f"{EPMC}/search", params={"query": f"EXT_ID:{pmid} AND SRC:MED", "format": "json",
                                        "resultType": "core", "pageSize": 1}, timeout=20)
    if r.status_code != 200 or not r.json().get("resultList", {}).get("result"):
        return {}
    d = r.json()["resultList"]["result"][0]
    return {"pmcid": d.get("pmcid") or "", "doi": d.get("doi") or "",
            "license": d.get("license") or "", "journal": (d.get("journalInfo") or {}).get("journal", {}).get("title") or "",
            "year": (d.get("pubYear") or "")}


def plain(xml_bytes):
    try:
        sp = BeautifulSoup(xml_bytes.decode("utf-8", "ignore"), "lxml")
        for t in sp(["ref-list", "back"]):
            t.decompose()
        return re.sub(r"\s+\n", "\n", sp.get_text("\n", strip=True))
    except Exception:
        return ""


def main():
    key = sys.argv[1]
    limit = int(sys.argv[2]) if len(sys.argv) > 2 else CAP_N
    papers = [p for p in load(f"metadata/papers_{key}.jsonl") if p["access"] == "oa"]
    todo = papers[:limit]
    d = os.path.join(ROOT, "papers", "oa")
    os.makedirs(d, exist_ok=True)
    os.makedirs(os.path.join(ROOT, "critiques", "_texts"), exist_ok=True)
    os.makedirs(os.path.join(ROOT, "critiques", "_batches"), exist_ok=True)
    man, texts, total = [], [], 0
    s = requests.Session()
    s.headers.update({"User-Agent": UA})
    for i, p in enumerate(todo, 1):
        pid = str(p["pid"])
        m = meta(s, pid)
        time.sleep(0.3)
        got = None
        if m.get("pmcid"):
            u = f"{EPMC}/{m['pmcid']}/fullTextXML"
            try:
                r = s.get(u, timeout=30)
                if r.status_code == 200 and b"<article" in r.content[:4000]:
                    fp = os.path.join(d, pid + ".xml")
                    open(fp, "wb").write(r.content)
                    got = ("xml", fp, r.content, u)
            except Exception:
                pass
        if not got and m.get("pmcid"):
            u = f"https://europepmc.org/articles/{m['pmcid']}?pdf=render"
            try:
                r = s.get(u, timeout=40)
                if r.status_code == 200 and r.content[:5] == b"%PDF-":
                    fp = os.path.join(d, pid + ".pdf")
                    open(fp, "wb").write(r.content)
                    got = ("pdf", fp, r.content, u)
            except Exception:
                pass
        if not got:
            man.append({"pid": pid, "name": p["name"], "status": "no_fulltext", "pmcid": m.get("pmcid", "")})
            continue
        kind, fp, data, src = got
        total += len(data)
        h = hashlib.sha256(data).hexdigest()
        man.append({"pid": pid, "name": p["name"], "path": os.path.relpath(fp, ROOT), "content_type": kind,
                    "bytes": len(data), "sha256": h, "source_url": src, "license": m.get("license", ""),
                    "access": "oa", "redistributable": "yes" if m.get("license") else "unknown",
                    "redaction": "source-pdf-unmodified" if kind == "pdf" else "source-unmodified",
                    "batch": "oa-batch01", "accessed_date": "2026-12-19"})
        body = plain(data) if kind == "xml" else ""
        if body:
            tf = os.path.join(ROOT, "critiques", "_texts", f"{pid}.txt")
            with open(tf, "w", encoding="utf-8") as f:
                f.write(f"PID: {pid}\nTITLE: {p['title']}\nAUTHOR: {p['name']}\n")
                f.write(f"UNIT: {p.get('unit','')} / {p.get('department','')}\nJOURNAL: {m.get('journal','')} ({m.get('year','')})\n")
                f.write(f"DOI: {m.get('doi','')}\nSOURCE: {kind}\nLICENSE: {m.get('license','')}\n\n")
                f.write(body[:200000])
            texts.append(pid)
        print(f"{i:3} {pid:10} {kind:5} {len(data)//1024:5}KB {p['name']}", flush=True)
        if total >= CAP_B:
            print("达到 650MB 上限，停止")
            break
    mf = os.path.join(ROOT, f"metadata/oa_manifest_{key}.jsonl")
    with open(mf, "w", encoding="utf-8") as f:
        for r in man:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    ok = [x for x in man if x.get("path")]
    open(os.path.join(ROOT, "critiques", "_batches", f"{key}_batch01.txt"), "w", encoding="utf-8").write(
        "\n".join(texts) + "\n")
    print(f"\n{key}: 目标 {len(todo)}，成功 {len(ok)}（pdf {sum(1 for x in ok if x['content_type']=='pdf')} / "
          f"xml {sum(1 for x in ok if x['content_type']=='xml')}），文本 {len(texts)}，合计 {total/1048576:.1f} MB")


if __name__ == "__main__":
    main()
