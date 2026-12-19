"""试点校准：对名册随机抽样，用 Europe PMC 作者名 + 单位串反查候选作者，记录证据强度。

判定口径（与 njmu 仓一致）：
- 有候选：hitCount>0；
- 强证据：首条结果的 affiliation 含目标单位英文串；
- 弱证据：仅有姓名命中，单位串未出现。
"""
import json
import os
import random
import sys
import time
import urllib.parse

import requests

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EPMC = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
AFF = {"中山大学中山医学院": "Sun Yat-sen University"}


def query(sess, name, aff):
    q = f'AUTH:"{name}" AND AFF:"{aff}"'
    u = EPMC + "?" + urllib.parse.urlencode({"query": q, "format": "json", "pageSize": 5})
    r = sess.get(u, timeout=25)
    return r.json()


def main(inst=None, n=50, seed=7):
    rows = [json.loads(l) for l in open(f"{ROOT}/roster/roster.jsonl", encoding="utf-8")]
    if inst:
        rows = [r for r in rows if r["institution"] == inst]
    random.seed(seed)
    smp = random.sample(rows, min(n, len(rows)))
    s = requests.Session()
    s.headers["User-Agent"] = "academic-research-bot/1.0 (mailto:research@example.org)"
    out = []
    for r in smp:
        aff = AFF.get(r["institution"], "")
        if not aff:
            continue
        try:
            d = query(s, r["name"], aff)
        except Exception as e:
            out.append({"name": r["name"], "hits": -1, "err": str(e)[:60]})
            time.sleep(0.5)
            continue
        cnt = d.get("hitCount", 0)
        res = d.get("resultList", {}).get("result", [])
        strong = any(aff.lower() in (x.get("affiliation") or "").lower() for x in res)
        out.append({"name": r["name"], "hits": cnt, "strong_affil": strong,
                    "first_title": res[0].get("title", "")[:80] if res else "",
                    "first_affil": (res[0].get("affiliation") or "")[:100] if res else ""})
        time.sleep(0.45)
    p = f"{ROOT}/metadata/pilot_calibration.json"
    json.dump(out, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    hit = sum(1 for x in out if x.get("hits", 0) > 0)
    strong = sum(1 for x in out if x.get("strong_affil"))
    print(f"样本 {len(out)}｜有候选 {hit}｜强证据 {strong}")


if __name__ == "__main__":
    main(*([sys.argv[1]] if len(sys.argv) > 1 else []))
