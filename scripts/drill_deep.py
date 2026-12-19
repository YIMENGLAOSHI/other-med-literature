"""院系深钻：对某校已发现的院系页，抓师资列表页并跟进分页，抽取教师。

用法：python scripts/drill_deep.py <school.json> [每系页数上限]
输出：.work/drill/<school>_deep.json
"""
import json
import os
import re
import sys
import time
from urllib.parse import urljoin, urlparse

import requests
from bs4 import BeautifulSoup

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from common import UA  # noqa: E402
from drill_school import extract, links, soup_of, get  # noqa: E402

SZ = ("师资", "教师", "导师", "队伍", "教授", "人才", "博导", "硕导", "研究方向")
PAGE = re.compile(r"(index|list|szdw|jsdw)[_-]?\d{1,2}\.htm|page=\d+|/index_\d+\.htm")


def deep(school, base, depts, per_dept=5):
    s = requests.Session()
    s.headers.update({"User-Agent": UA})
    found = {}
    info = []
    for du, dn in depts:
        r, why = get(s, du)
        if r is None:
            info.append({"unit": dn, "url": du, "status": why, "people": 0})
            continue
        sp = soup_of(r.text)
        cand = [du] + [u for u, t in links(sp, r.url, SZ, 10)]
        seen, n0 = set(), 0
        for pu in cand[: per_dept + 2]:
            if pu in seen:
                continue
            seen.add(pu)
            rp = r if pu == du else get(s, pu)[0]
            if rp is None:
                continue
            if pu != du:
                time.sleep(0.25)
            tt, ppl, _ = extract(rp.text)
            for p in ppl:
                k = (p["name"], dn)
                if k not in found:
                    found[k] = dict(p, unit=dn, page=pu)
                    n0 += 1
            # 分页
            sp2 = soup_of(rp.text)
            pages = [u for u, t in links(sp2, rp.url, ("下一页", "下页", ">", "末页"), 5)]
            pages += [urljoin(rp.url, h["href"]) for h in sp2.find_all("a", href=True)
                      if PAGE.search(urljoin(rp.url, h["href"]))
                      and urlparse(urljoin(rp.url, h["href"])).netloc == urlparse(rp.url).netloc]
            for q in list(dict.fromkeys(pages))[:6]:
                if q in seen:
                    continue
                seen.add(q)
                rq = get(s, q)[0]
                if rq is None:
                    continue
                time.sleep(0.25)
                _, pq, _ = extract(rq.text)
                for p in pq:
                    k = (p["name"], dn)
                    if k not in found:
                        found[k] = dict(p, unit=dn, page=q)
                        n0 += 1
        info.append({"unit": dn, "url": du, "status": "ok", "people": n0})
        print(f"  {dn[:18]:18} {n0:3}", flush=True)
    rec = {"school": school, "base": base, "depts": info,
           "people": [{"name": v["name"], "unit": v["unit"], "title": v["title"],
                       "src": v["src"], "page": v["page"]} for v in found.values()]}
    os.makedirs(os.path.join(ROOT, ".work", "drill"), exist_ok=True)
    json.dump(rec, open(os.path.join(ROOT, ".work", "drill", school + "_deep.json"), "w",
                        encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f'{school} 深钻合计 {len(rec["people"])} 人 / 院系 {len(info)} 个')
    return rec


if __name__ == "__main__":
    src = json.load(open(os.path.join(ROOT, ".work", "drill", sys.argv[1] + ".json"), encoding="utf-8"))
    depts = [(d["url"], d["unit"]) for d in src["depts"] if d.get("url")]
    deep(sys.argv[1], src["base"], depts, int(sys.argv[2]) if len(sys.argv) > 2 else 5)
