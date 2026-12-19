"""按 DOI 逐个校正 OA 全文：DOI -> EPMC pmcid -> fullTextXML。

背景：`fetch_oa2.py` 的 pmcid 来自 PubMed efetch 批量返回，
本轮北医批次的 `papers/oa/*.xml` 有 18 篇与 `metadata/papers_北医.jsonl`
的 DOI 不符（抓到了别的文章）。本脚本逐篇按 DOI 反查 EPMC，
下载后用 DOI 复核，只保留 DOI 一致的全文，并输出修复清单。

用法：python scripts/refetch_oa_by_doi.py 北医
输出：papers/oa/<pid>.xml（DOI 校验通过才落盘）、reports/oa_repair_<校>.json
"""
import json
import os
import re
import sys
import time

import requests

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from common import UA  # noqa: E402

EPMC = "https://www.ebi.ac.uk/europepmc/webservices/rest"
BATCH = os.path.join(ROOT, "critiques", "_batches")


def load(p):
    return [json.loads(l) for l in open(os.path.join(ROOT, p), encoding="utf-8") if l.strip()]


def verify(xml, doi):
    m = re.search(r'pub-id-type="doi">([^<]+)<', xml[:8000])
    return bool(m) and m.group(1).strip().lower() == doi.lower()


def main():
    school = sys.argv[1] if len(sys.argv) > 1 else "北医"
    meta = {str(p["pid"]): p for p in load(f"metadata/papers_{school}.jsonl")}
    pids = [x.strip() for x in open(os.path.join(BATCH, f"{school}_batch01.txt"), encoding="utf-8")
            if x.strip() and not x.startswith("#")]
    s = requests.Session()
    s.headers.update({"User-Agent": UA})
    out, ok = [], 0
    for pid in pids:
        p = meta.get(pid)
        if not p:
            out.append({"pid": pid, "status": "no-metadata"})
            continue
        doi = p["doi"]
        rec = {"pid": pid, "doi": doi, "status": "", "pmcid": "", "bytes": 0}
        fp = os.path.join(ROOT, "papers", "oa", f"{pid}.xml")
        cur = open(fp, encoding="utf-8", errors="ignore").read() if os.path.exists(fp) else ""
        if cur and verify(cur, doi):
            rec["status"] = "already-correct"
            rec["bytes"] = len(cur.encode())
            ok += 1
            out.append(rec)
            continue
        try:
            r = s.get(f"{EPMC}/search", params={"query": f'DOI:"{doi}"', "format": "json",
                                                "resultType": "core", "pageSize": 1}, timeout=45)
            res = r.json()["resultList"]["result"]
            if not res:
                rec["status"] = "no-record"
                out.append(rec)
                continue
            pmcid = res[0].get("pmcid") or ""
            rec["pmcid"] = pmcid
            if not pmcid:
                rec["status"] = "no-pmcid"
                out.append(rec)
                continue
            time.sleep(0.4)
            r2 = s.get(f"{EPMC}/{pmcid}/fullTextXML", timeout=90)
            if r2.status_code != 200 or not r2.text.lstrip().startswith("<?xml"):
                rec["status"] = f"xml_http_{r2.status_code}"
                out.append(rec)
                continue
            if not verify(r2.text, doi):
                rec["status"] = "doi-mismatch-after-fetch"
                out.append(rec)
                continue
            with open(fp, "w", encoding="utf-8") as f:
                f.write(r2.text)
            rec["status"] = "replaced" if cur else "added"
            rec["bytes"] = len(r2.text.encode())
            rec["had_body"] = "<body" in r2.text
            ok += 1
        except Exception as e:
            rec["status"] = f"error: {type(e).__name__}"
        out.append(rec)
        print(f"{pid} {rec['status']:9} {rec['pmcid']:12} {rec['bytes']}")
    with open(os.path.join(ROOT, "reports", f"oa_repair_{school}.json"), "w", encoding="utf-8") as f:
        json.dump({"school": school, "n": len(pids), "verified": ok, "items": out},
                  f, ensure_ascii=False, indent=1)
    print(f"\nDOI 校验通过 {ok}/{len(pids)}")
    return 0 if ok == len(pids) else 1


if __name__ == "__main__":
    sys.exit(main())
