"""b14 名册采集：广东省中医院（专家分类列表）/ 广州中医药大学第三附属医院（专家名医）。

用法：python scripts/harvest_b14.py 广州中医药大学
配置：.work/b14/广州中医药大学.json
逐页记录 status/rows/error -> .work/b14/harvest_log_广州中医药大学.json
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
TITLE = re.compile(r"(主任中医师|副主任中医师|主治中医师|主任医师|副主任医师|主治医师|主任药师|副主任药师|主任技师|副主任技师|教授|副教授|研究员|副研究员)")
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
            time.sleep(1.2)
    return 0, "", last or "unknown"


def row(school, name, unit, dept, title, detail, src, mode):
    return {"name": name, "institution": school, "unit": unit, "department": dept or "",
            "title": title or "", "role": "", "is_graduate_supervisor": "",
            "research_area": "", "source_url": src, "detail_url": detail,
            "source_type": "hospital", "extract_mode": mode, "accessed_date": DATE}


CAMPUS = ("大德路总院", "二沙岛医院", "芳村医院", "大学城医院", "珠海医院", "贵州医院",
          "下塘门诊", "天河门诊", "石井门诊", "琶洲门诊", "海南医院", "骨伤科分院", "山村门诊部")


def clean(s):
    return re.sub(r"\s+", "", s or "")


def strip_campus(d):
    for c in CAMPUS:
        if d.startswith(c):
            return d[len(c):]
    return d


def harvest_gd(school, cfg, rows, log, seen):
    """广东省中医院：/expert/index_<id>.html，条目 li>a[show_*] 内 .name/.wen。"""
    for u in cfg["gd_pages"]:
        st, h, err = fetch(u)
        n0 = len(rows)
        if st == 200:
            so = BeautifulSoup(h, "html.parser")
            for a in so.find_all("a", href=True):
                if "/expert/show_" not in a["href"]:
                    continue
                name = clean((a.select_one(".name").get_text() if a.select_one(".name") else "") or
                             (a.find("img").get("alt") if a.find("img") else ""))
                if not NAME.match(name):
                    continue
                wens = [clean(x.get_text()) for x in a.select(".wen")]
                title = next((TITLE.search(w).group(1) for w in wens if TITLE.search(w)), "")
                dept = strip_campus(next((w for w in wens if w and not TITLE.search(w)), ""))
                du = a["href"] if a["href"].startswith("http") else "https://www.gdhtcm.com" + a["href"]
                if du in seen:
                    continue
                seen.add(du)
                rows.append(row(school, name, "广东省中医院", dept, title, du, u, "gd_expert"))
        log.append({"page": u, "url": u, "status": st, "rows": len(rows) - n0, "error": err})


def harvest_gz3(school, cfg, rows, log, seen):
    """广中医三附院：/wsjs/zjmy.htm，条目 .zjlb-cont li 内 h4 姓名 + .txt 职称。"""
    for u in cfg["gz3_pages"]:
        st, h, err = fetch(u)
        n0 = len(rows)
        if st == 200:
            so = BeautifulSoup(h, "html.parser")
            for li in so.select(".zjlb-cont li"):
                a = li.find("a", href=True)
                h4 = li.find("h4")
                name = clean(h4.get_text()) if h4 else ""
                if not (a and NAME.match(name)):
                    continue
                txt = clean(li.select_one(".txt").get_text()) if li.select_one(".txt") else ""
                mt = TITLE.search(txt)
                du = a["href"] if a["href"].startswith("http") else requests.compat.urljoin(u, a["href"])
                if du in seen:
                    continue
                seen.add(du)
                rows.append(row(school, name, "广州中医药大学第三附属医院", "", mt.group(1) if mt else "",
                                du, u, "gz3_expert"))
        log.append({"page": u, "url": u, "status": st, "rows": len(rows) - n0, "error": err})


HANDLERS = {"广州中医药大学": (harvest_gd, harvest_gz3)}


def main():
    school = sys.argv[1]
    cfg = json.load(open(os.path.join(ROOT, ".work", "b14", school + ".json"), encoding="utf-8"))
    rows, log, seen = [], [], set()
    for fn in HANDLERS[school]:
        fn(school, cfg, rows, log, seen)
    with open(os.path.join(ROOT, "roster", f"roster_{school}_deep.jsonl"), "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    bad = [l for l in log if l["status"] != 200]
    json.dump({"school": school, "pages": len(log), "ok_pages": len(log) - len(bad),
               "bad_pages": len(bad), "rows_kept": len(rows), "log": log},
              open(os.path.join(ROOT, ".work", "b14", f"harvest_log_{school}.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print(f"{school}: {len(rows)} 行；页 {len(log)}（失败 {len(bad)}）")
    for b in bad:
        print("  BAD", b)


if __name__ == "__main__":
    main()
