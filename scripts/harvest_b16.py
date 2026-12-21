"""b16 名册采集：安徽省中医院（名医风采）/ 安徽医科大学第一附属医院（科室专家页）。

用法：python scripts/harvest_b16.py <校名>
配置：.work/b16/<校名>.json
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
TITLE = re.compile(r"(主任中医师|副主任中医师|主任医师|副主任医师|主治医师|教授|副教授|主任药师|副主任药师)")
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


def harvest_azyfy(school, cfg, rows, log, seen):
    unit = cfg["unit"]
    st, h, err = fetch(cfg["url"])
    n0 = len(rows)
    if st == 200:
        so = BeautifulSoup(h, "html.parser")
        for a in so.find_all("a", href=True):
            h3 = a.find("h3", class_="bt")
            if not h3:
                continue
            name = clean(h3.get_text())
            if not NAME.match(name):
                continue
            p = a.find("p")
            t = clean(p.get_text()) if p else ""
            mt = TITLE.search(t)
            du = requests.compat.urljoin(cfg["url"], a["href"])
            # 首页同一医生可能在多个板块重复挂卡，单页名录按姓名去重
            if du in seen or ("n", name) in seen:
                continue
            seen.add(du)
            seen.add(("n", name))
            rows.append(row(school, name, unit, "", mt.group(1) if mt else "", du, cfg["url"], "azyfy_doctor"))
    log.append({"page": "doctor_list", "url": cfg["url"], "status": st, "rows": len(rows) - n0, "error": err})


def harvest_ayfy(school, cfg, rows, log, seen):
    unit = cfg["unit"]
    depts = []
    for cat in cfg["categories"]:
        st, h, err = fetch(cat)
        if st != 200:
            log.append({"page": "category", "url": cat, "status": st, "rows": 0, "error": err})
            continue
        so = BeautifulSoup(h, "html.parser")
        for a in so.find_all("a", href=True):
            if re.search(r"(nkxt|wkxt|yjxt|qkyxx|jzyxx)/[^/]+\.htm$", a["href"]):
                depts.append((clean(a.get_text()), requests.compat.urljoin(cat, a["href"])))
    depts = sorted(set(depts), key=lambda x: x[1])
    for dn, du in depts:
        st2, h2, err2 = fetch(du)
        n0 = len(rows)
        if st2 == 200:
            so2 = BeautifulSoup(h2, "html.parser")
            for p in so2.find_all("p"):
                t = re.sub(r"\s+", " ", p.get_text(" ", strip=True))
                m = re.match(r"^([\u4e00-\u9fa5]{2,4})\s+(.{2,60})$", t)
                if not m:
                    continue
                name, rest = m.group(1), m.group(2)
                if not TITLE.search(rest):
                    continue
                mt = TITLE.search(rest)
                key = (name, dn)
                if key in seen:
                    continue
                seen.add(key)
                rows.append(row(school, name, unit, dn, mt.group(1), du, du, "ayfy_dept"))
        log.append({"page": dn, "url": du, "status": st2, "rows": len(rows) - n0, "error": err2})


HANDLERS = {"安徽中医药大学": harvest_azyfy, "安徽医科大学": harvest_ayfy}


def main():
    school = sys.argv[1]
    cfg = json.load(open(os.path.join(ROOT, ".work", "b16", school + ".json"), encoding="utf-8"))
    rows, log, seen = [], [], set()
    HANDLERS[school](school, cfg, rows, log, seen)
    with open(os.path.join(ROOT, "roster", f"roster_{school}_deep.jsonl"), "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    bad = [l for l in log if l["status"] != 200]
    json.dump({"school": school, "pages": len(log), "ok_pages": len(log) - len(bad),
               "bad_pages": len(bad), "rows_kept": len(rows), "log": log},
              open(os.path.join(ROOT, ".work", "b16", f"harvest_log_{school}.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print(f"{school}: {len(rows)} 行；页 {len(log)}（失败 {len(bad)}）")
    for b in bad[:5]:
        print("  BAD", b)


if __name__ == "__main__":
    main()
