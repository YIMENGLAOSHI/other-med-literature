"""b13 名册采集：山东省立医院（科室页）/ 山东医药大学附院（专家团队单页）/ 河南医药大学一附院（知名专家）。

用法：python scripts/harvest_b13.py <校名>
配置：.work/b13/<校名>.json
每页记录 {page,url,status,rows,error} -> .work/b13/harvest_log_<校>.json
输出 roster/roster_<校>_deep.jsonl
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
TITLE = re.compile(r"(主任医师|副主任医师|主治医师|主任药师|副主任药师|主任技师|副主任技师|教授|副教授|研究员|副研究员)")
DATE = "2026-12-21"


def fetch(u, tries=2):
    last = ""
    for _ in range(tries):
        try:
            s = requests.Session()
            s.cookies.set("visited", "1")
            r = s.get(u, headers=UA, timeout=30, verify=False)
            b = r.content
            for enc in ("utf-8", "gbk", "gb2312"):
                try:
                    return r.status_code, b.decode(enc), ""
                except UnicodeDecodeError:
                    continue
            return r.status_code, b.decode("utf-8", "ignore"), ""
        except Exception as e:
            last = f"{type(e).__name__}: {str(e)[:60]}"
            time.sleep(1.2)
    return 0, "", last or "unknown"


def row(school, name, unit, dept, title, detail, src, mode):
    return {"name": name, "institution": school, "unit": unit, "department": dept or "",
            "title": title or "", "role": "", "is_graduate_supervisor": "",
            "research_area": "", "source_url": src, "detail_url": detail,
            "source_type": "hospital", "extract_mode": mode, "accessed_date": DATE}


def clean(s):
    return re.sub(r"\s+", "", s or "")


def harvest_sph(school, cfg, rows, log):
    """山东省立医院：科室导航 151 个科室页，每页 /Html/Doctors/Main/Index_N.html。"""
    unit = cfg["unit"]
    st, h, err = fetch(cfg["index"])
    depts = []
    if st == 200:
        so = BeautifulSoup(h, "html.parser")
        for a in so.find_all("a", href=True):
            if re.search(r"Departments/Main/Index_\d+", a["href"]):
                dn = clean(a.get_text())
                if dn and dn not in ("名科名医", "科室导航"):
                    depts.append((dn, "https://www.sph.com.cn" + a["href"]))
    depts = sorted(set(depts), key=lambda x: x[1])
    seen = set()
    for dn, du in depts:
        st2, h2, err2 = fetch(du)
        n0 = len(rows)
        if st2 == 200:
            so2 = BeautifulSoup(h2, "html.parser")
            for a in so2.find_all("a", href=True):
                if "Doctors/Main/Index_" not in a["href"]:
                    continue
                txt = clean(a.get_text())
                if not txt:
                    continue
                mt = TITLE.search(txt)
                name = TITLE.split(txt)[0]
                if not NAME.match(name):
                    continue
                key = (name, a["href"])
                if key in seen:
                    continue
                seen.add(key)
                rows.append(row(school, name, unit, dn, mt.group(1) if mt else "",
                                "https://www.sph.com.cn" + a["href"], du, "sph_dept"))
        log.append({"page": dn, "url": du, "status": st2, "rows": len(rows) - n0, "error": err2})


def harvest_byfy(school, cfg, rows, log):
    """山东医药大学附院：专家团队单页，div.item > h2(科室) + ul li a(姓名)。"""
    unit = cfg["unit"]
    st, h, err = fetch(cfg["url"])
    n0 = len(rows)
    if st == 200:
        so = BeautifulSoup(h, "html.parser")
        for item in so.select(".personsbox .item"):
            h2 = item.find("h2")
            dn = clean(h2.get_text()) if h2 else ""
            for a in item.select("li a"):
                name = clean(a.get_text())
                if not NAME.match(name):
                    continue
                href = a["href"]
                du = href if href.startswith("http") else "https://www.byfy.cn" + href
                rows.append(row(school, name, unit, dn, "", du, cfg["url"], "byfy_persons"))
    log.append({"page": 1, "url": cfg["url"], "status": st, "rows": len(rows) - n0, "error": err})


def harvest_xyyfy(school, cfg, rows, log):
    """河南医药大学一附院：知名专家单页，逐人抓详情页补科室/职称。"""
    unit = cfg["unit"]
    st, h, err = fetch(cfg["url"])
    people, seen = [], set()
    if st == 200:
        so = BeautifulSoup(h, "html.parser")
        for a in so.find_all("a", href=True):
            if not re.search(r"zjjs_\d+\.html$", a["href"]):
                continue
            name = clean(a.get_text())
            if not NAME.match(name) or name in seen:
                continue
            seen.add(name)
            u = a["href"] if a["href"].startswith("http") else requests.compat.urljoin(cfg["url"], a["href"])
            people.append((name, u))
    log.append({"page": 1, "url": cfg["url"], "status": st, "rows": len(people), "error": err})
    for name, du in people:
        st2, h2, err2 = fetch(du)
        dept, title = "", ""
        if st2 == 200:
            tx = re.sub(r"\s+", " ", BeautifulSoup(h2, "html.parser").get_text(" ", strip=True))
            m = re.search(r"所属科室[:：]?\s*([\u4e00-\u9fa5]{2,10})", tx)
            if m:
                dept = m.group(1)
            mt = TITLE.search(tx)
            if mt:
                title = mt.group(1)
        rows.append(row(school, name, unit, dept, title, du, cfg["url"], "xyyfy_expert"))
        log.append({"page": "detail", "url": du, "status": st2, "rows": 1, "error": err2})


HANDLERS = {"山东第一医科大学": harvest_sph, "山东医药大学": harvest_byfy,
            "河南医药大学": harvest_xyyfy}


def main():
    school = sys.argv[1]
    cfg = json.load(open(os.path.join(ROOT, ".work", "b13", school + ".json"), encoding="utf-8"))
    rows, log = [], []
    HANDLERS[school](school, cfg, rows, log)
    seen, out = set(), []
    for r in rows:
        k = (r["name"], r["detail_url"])
        if k in seen:
            continue
        seen.add(k)
        out.append(r)
    with open(os.path.join(ROOT, "roster", f"roster_{school}_deep.jsonl"), "w", encoding="utf-8") as f:
        for r in out:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    bad = [l for l in log if l["status"] != 200]
    json.dump({"school": school, "pages": len(log), "ok_pages": len(log) - len(bad),
               "bad_pages": len(bad), "rows_kept": len(out), "log": log},
              open(os.path.join(ROOT, ".work", "b13", f"harvest_log_{school}.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print(f"{school}: 原始 {len(rows)} 去重后 {len(out)}；页 {len(log)}（失败 {len(bad)}）")
    for b in bad[:8]:
        print("  BAD", b)


if __name__ == "__main__":
    main()
