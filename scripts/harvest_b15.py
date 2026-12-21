"""b15 名册采集：江苏省中西医结合医院（科室专家列表）/ 湖北省中西医结合医院（名医推介单页）。

用法：python scripts/harvest_b15.py <校名>
配置：.work/b15/<校名>.json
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
UA = {"User-Agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 16_0 like Mac OS X) AppleWebKit/605.1.15 Mobile/15E148"}
NAME = re.compile(r"^[\u4e00-\u9fa5]{2,4}$")
TITLE = re.compile(r"(主任中医师|副主任中医师|主任医师|副主任医师|主治中医师|主治医师|主任药师|副主任药师|主任技师|副主任技师|教授|副教授)")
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


def harvest_jsatcm(school, cfg, rows, log, seen):
    unit = cfg["unit"]
    st, h, err = fetch(cfg["index"])
    depts = []
    if st == 200:
        so = BeautifulSoup(h, "html.parser")
        for a in so.find_all("a", href=True):
            if re.search(r"/mobile/doctor/intro/pid/\d+", a["href"]):
                dn = clean(a.get_text())
                if dn:
                    depts.append((dn, "https://www.jsatcm.com" + a["href"]))
    depts = sorted(set(depts), key=lambda x: x[1])
    for dn, du in depts:
        st2, h2, err2 = fetch(du)
        n0 = len(rows)
        if st2 == 200:
            so2 = BeautifulSoup(h2, "html.parser")
            for li in so2.find_all("li"):
                h3 = li.find("h3")
                if not h3:
                    continue
                name = clean(h3.get_text())
                if not NAME.match(name):
                    continue
                p = li.find("p")
                t = clean(p.get_text()) if p else ""
                mt = TITLE.search(t)
                a = li.find("a", href=True)
                du2 = requests.compat.urljoin("https://www.jsatcm.com", a["href"]) if a else du
                if du2 in seen:
                    continue
                seen.add(du2)
                rows.append(row(school, name, unit, dn, mt.group(1) if mt else "", du2, du, "jsatcm_dept"))
        log.append({"page": dn, "url": du, "status": st2, "rows": len(rows) - n0, "error": err2})


def harvest_hbszxy(school, cfg, rows, log, seen):
    unit = cfg["unit"]
    st, h, err = fetch(cfg["url"])
    n0 = len(rows)
    if st == 200:
        so = BeautifulSoup(h, "html.parser")
        for a in so.find_all("a", href=True):
            if "tjdoctordetail" not in a["href"]:
                continue
            txt = re.sub(r"\s+", " ", a.get_text(" ", strip=True))
            m = re.match(r"^([\u4e00-\u9fa5]{2,4})", txt)
            if not m:
                continue
            name = m.group(1)
            mt = TITLE.search(txt)
            mid = txt[len(name):mt.start()] if mt else txt[len(name):]
            dept = re.sub(r"(主任|副|科主任|主任医师|教授|$)", "", mid)[:20] if mid else ""
            du = requests.compat.urljoin("https://hbszxyjhyy.org.cn", a["href"])
            if du in seen:
                continue
            seen.add(du)
            rows.append(row(school, name, unit, dept, mt.group(1) if mt else "", du, cfg["url"], "hbszxy_list"))
    log.append({"page": 1, "url": cfg["url"], "status": st, "rows": len(rows) - n0, "error": err})


HANDLERS = {"南京中医药大学": harvest_jsatcm, "湖北中医药大学": harvest_hbszxy}


def main():
    school = sys.argv[1]
    cfg = json.load(open(os.path.join(ROOT, ".work", "b15", school + ".json"), encoding="utf-8"))
    rows, log, seen = [], [], set()
    HANDLERS[school](school, cfg, rows, log, seen)
    with open(os.path.join(ROOT, "roster", f"roster_{school}_deep.jsonl"), "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    bad = [l for l in log if l["status"] != 200]
    json.dump({"school": school, "pages": len(log), "ok_pages": len(log) - len(bad),
               "bad_pages": len(bad), "rows_kept": len(rows), "log": log},
              open(os.path.join(ROOT, ".work", "b15", f"harvest_log_{school}.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print(f"{school}: {len(rows)} 行；页 {len(log)}（失败 {len(bad)}）")


if __name__ == "__main__":
    main()
