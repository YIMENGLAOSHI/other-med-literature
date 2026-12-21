"""b17 名册采集：厦门医学院附属第二医院（科室专家页）。

用法：python scripts/harvest_b17.py 厦门医学院
配置：.work/b17/厦门医学院.json
"""
import json
import os
import re
import sys
import time

import requests
import urllib3
from bs4 import BeautifulSoup

urllib3.disable_warnings()
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"}
NAME = re.compile(r"^[\u4e00-\u9fa5]{2,4}$")
TITLE = re.compile(r"(主任医师|副主任医师|主治医师|主任药师|副主任药师|主任技师|副主任技师|教授|副教授)")
DATE = "2026-12-21"


def fetch(u, tries=2):
    last = ""
    for _ in range(tries):
        try:
            s = requests.Session()
            s.cookies.set("visited", "1")
            r = s.get(u, headers=UA, timeout=30, verify=False)
            b = r.content
            for enc in ("utf-8", "gbk"):
                try:
                    return r.status_code, b.decode(enc), ""
                except UnicodeDecodeError:
                    continue
            return r.status_code, b.decode("utf-8", "ignore"), ""
        except Exception as e:
            last = f"{type(e).__name__}: {str(e)[:60]}"
            time.sleep(1.0)
    return 0, "", last or "unknown"


def row(school, name, unit, dept, title, detail, src, mode):
    return {"name": name, "institution": school, "unit": unit, "department": dept or "",
            "title": title or "", "role": "", "is_graduate_supervisor": "",
            "research_area": "", "source_url": src, "detail_url": detail,
            "source_type": "hospital", "extract_mode": mode, "accessed_date": DATE}


def clean(s):
    return re.sub(r"\s+", "", s or "")


def main():
    school = sys.argv[1]
    cfg = json.load(open(os.path.join(ROOT, ".work", "b17", school + ".json"), encoding="utf-8"))
    unit = cfg["unit"]
    st, h, err = fetch(cfg["index"])
    depts = {}
    if st == 200:
        so = BeautifulSoup(h, "html.parser")
        for a in so.find_all("a", href=True):
            m = re.search(r"hzb_ksdh_([a-z0-9]+)", a["href"])
            if m:
                depts.setdefault(m.group(1), clean(a.get_text())[:12])
    rows, log, seen = [], [], set()
    for slug, dn in sorted(depts.items()):
        u = f"https://www.xmdeyy.com/hzb_ksdh_{slug}_zjtd/"
        st2, h2, err2 = fetch(u)
        n0 = len(rows)
        if st2 == 200:
            so2 = BeautifulSoup(h2, "html.parser")
            for li in so2.find_all("li"):
                a = li.find("a", href=True)
                p = li.select_one("p.name")
                if not (a and p):
                    continue
                name = clean(p.get_text())
                if not NAME.match(name):
                    continue
                span = li.select_one(".protit span")
                t = clean(span.get_text()) if span else ""
                mt = TITLE.search(t)
                du = a["href"]
                if du in seen:
                    continue
                seen.add(du)
                rows.append(row(school, name, unit, dn, mt.group(1) if mt else "", du, u, "xmdeyy_dept"))
        log.append({"page": dn or slug, "url": u, "status": st2, "rows": len(rows) - n0, "error": err2})
    with open(os.path.join(ROOT, "roster", f"roster_{school}_deep.jsonl"), "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    bad = [l for l in log if l["status"] != 200]
    json.dump({"school": school, "dept_count": len(depts), "pages": len(log),
               "ok_pages": len(log) - len(bad), "bad_pages": len(bad),
               "rows_kept": len(rows), "log": log},
              open(os.path.join(ROOT, ".work", "b17", f"harvest_log_{school}.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print(f"{school}: 科室 {len(depts)}，名册 {len(rows)} 行，页 {len(log)}（失败 {len(bad)}）")


if __name__ == "__main__":
    main()
