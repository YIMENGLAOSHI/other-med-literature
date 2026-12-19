"""Wayback 快照采集：CDX 枚举 → 关键词筛师资页 → 取最近一次 `id_` 原始快照 → 解析入库。

用法：python scripts/wayback_harvest.py            # 跑全部目标校
      python scripts/wayback_harvest.py 河北医科大学

网络不可达时写 .work/wayback/<school>.json（status=snapshot_unreachable），不重试、不翻旧年份。
输出字段：source=wayback、snapshot_time、data_freshness；快照存 snapshots/<school>/<slug>__<ts>.html
"""
import json
import os
import re
import sys
import time
from datetime import datetime
from urllib.parse import quote, urlparse

import requests

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from common import UA  # noqa: E402
from drill_school import extract, soup_of, links  # noqa: E402

WORK = os.path.join(ROOT, ".work", "wayback")
SNAP = os.path.join(ROOT, "snapshots")
CDX = "http://web.archive.org/cdx/search/cdx"
KEY = ("师资", "导师", "专家", "队伍", "人才", "教授", "教师")
KEYH = ("szdw", "jsdw", "dsml", "shizi", "daoshi", "zhuanjia", "faculty", "teacher", "yjs")

TARGETS = {
    "河北医科大学": ["hebmu.edu.cn"],
    "河北医科大学临床学院": ["lcyxy.hebmu.edu.cn"],
    "山西中医药大学": ["sxtcm.edu.cn"],
    "河北中医药大学": ["hebcm.edu.cn"],
    "长治医学院": ["czmc.edu.cn"],
}


def sess():
    s = requests.Session()
    s.headers.update({"User-Agent": UA})
    return s


def cdx(s, domain, limit=2000):
    r = s.get(CDX, params={"url": domain, "matchType": "domain", "output": "json",
                           "collapse": "urlkey", "filter": "statuscode:200", "limit": limit},
              timeout=40)
    if r.status_code != 200:
        return None, f"cdx_http_{r.status_code}"
    try:
        rows = r.json()
    except Exception:
        return None, "cdx_not_json"
    return rows[1:] if rows else [], ""


def slug(u):
    p = urlparse(u)
    s = (p.netloc + p.path).strip("/").replace("/", "_")
    return re.sub(r"[^0-9A-Za-z_.-]", "", s)[:90] or "page"


def run(school, domains):
    os.makedirs(WORK, exist_ok=True)
    rec = {"school": school, "domains": domains, "cdx": "", "pages": [], "people": [],
           "status": "", "note": ""}
    s = sess()
    urls = []
    for d in domains:
        try:
            rows, why = cdx(s, d)
        except Exception as e:
            rows, why = None, f"cdx_error:{type(e).__name__}"
        if rows is None:
            rec["status"] = "snapshot_unreachable"
            rec["note"] = f"CDX 不可达（{why}；web.archive.org 连接被关闭）"
            json.dump(rec, open(os.path.join(WORK, school + ".json"), "w", encoding="utf-8"),
                      ensure_ascii=False, indent=1)
            return rec
        for o, ts, st in rows:
            if any(k in o for k in KEYH) or any(quote(k) in o or k in o for k in KEY):
                urls.append((o, ts))
    urls = list(dict.fromkeys(urls))[:40]
    if not urls:
        rec["status"] = "snapshot_no_roster"
        rec["note"] = "CDX 有记录但无师资类 URL"
        json.dump(rec, open(os.path.join(WORK, school + ".json"), "w", encoding="utf-8"),
                  ensure_ascii=False, indent=1)
        return rec
    found = {}
    for u, ts in urls:
        snap_url = f"https://web.archive.org/web/{ts}id_/{u}"
        try:
            r = s.get(snap_url, timeout=40)
        except Exception as e:
            rec["pages"].append({"original_url": u, "snapshot_time": ts,
                                 "http_status": 0, "error": type(e).__name__})
            continue
        if r.status_code != 200:
            rec["pages"].append({"original_url": u, "snapshot_time": ts, "http_status": r.status_code})
            continue
        d = os.path.join(SNAP, school)
        os.makedirs(d, exist_ok=True)
        fp = os.path.join(d, f"{slug(u)}__{ts}.html")
        open(fp, "wb").write(r.content)
        tt, ppl, chars = extract(r.content.decode(r.apparent_encoding or "utf-8", "ignore"))
        rec["pages"].append({"original_url": u, "snapshot_time": ts, "http_status": 200,
                             "path": os.path.relpath(fp, ROOT), "people": len(ppl), "chars": chars})
        for p in ppl:
            found.setdefault(p["name"], dict(p, page=u, ts=ts))
        time.sleep(0.4)
    rec["people"] = list(found.values())
    rec["status"] = "ok" if rec["people"] else "snapshot_no_roster"
    json.dump(rec, open(os.path.join(WORK, school + ".json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    return rec


def main():
    want = sys.argv[1:] or list(TARGETS)
    for school in want:
        rec = run(school, TARGETS[school])
        tss = [p["snapshot_time"] for p in rec["pages"] if p.get("http_status") == 200]
        rng = f"{min(tss)[:8]}–{max(tss)[:8]}" if tss else "-"
        print(f'{school:12} {rec["status"]:22} pages={len(rec["pages"]):3} '
              f'people={len(rec["people"]):4} range={rng} {rec["note"][:40]}')


if __name__ == "__main__":
    main()
