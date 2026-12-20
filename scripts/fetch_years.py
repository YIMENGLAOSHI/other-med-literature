"""补年份索引：用 Europe PMC 批量取 pubYear，写入 reports/year_lookup_all.json。

只补缺失的 pid，已有且合法的年份不覆盖；请求按 20 个 EXT_ID 一批，串行带间隔。

用法：python3 scripts/fetch_years.py [--limit N]
"""
import argparse
import json
import os
import re
import time
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QUEUE = os.path.join(ROOT, "reports", "pending_queue.json")
OUT = os.path.join(ROOT, "reports", "year_lookup_all.json")
API = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
THIS_YEAR = 2026


def fetch(ids):
    q = " OR ".join(f"EXT_ID:{i}" for i in ids)
    url = API + "?" + urllib.parse.urlencode({
        "query": q, "format": "json", "resultType": "core", "pageSize": 100})
    with urllib.request.urlopen(url, timeout=30) as r:
        data = json.loads(r.read().decode("utf-8"))
    out = {}
    for it in data.get("resultList", {}).get("result", []):
        pid = str(it.get("pmid") or it.get("id") or "")
        y = it.get("pubYear")
        if pid and str(y).isdigit():
            out[pid] = int(y)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=0)
    args = ap.parse_args()

    years = {}
    if os.path.exists(OUT):
        years = json.load(open(OUT, encoding="utf-8"))
    rows = json.load(open(QUEUE, encoding="utf-8"))
    pids = [r["pid"] for r in rows]
    if args.limit:
        pids = pids[:args.limit]
    need = []
    for p in pids:
        v = years.get(p)
        y = v.get("year") if isinstance(v, dict) else v
        if not (isinstance(y, int) and 1950 <= y <= THIS_YEAR):
            need.append(p)
    print(f"待补年份 {len(need)} 篇")

    got, fail = {}, []
    for i in range(0, len(need), 20):
        chunk = need[i:i + 20]
        try:
            got.update(fetch(chunk))
        except Exception as e:
            fail.extend(chunk)
            print(f"  批次 {i // 20 + 1} 失败：{e}")
        time.sleep(0.4)
        if (i // 20 + 1) % 10 == 0:
            print(f"  已处理 {min(i + 20, len(need))}/{len(need)}，命中 {len(got)}")

    for p, y in got.items():
        years[p] = {"year": y}
    json.dump(years, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    miss = [p for p in need if p not in got]
    print(f"命中 {len(got)}；未命中 {len(miss)}；请求失败 {len(fail)}")
    if miss:
        print("未命中示例：", ", ".join(miss[:10]))


if __name__ == "__main__":
    main()
