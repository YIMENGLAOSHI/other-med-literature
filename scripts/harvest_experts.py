"""附属医院专家列表抓取（fractal CMS 的 /Html/Doctors/Main/Index_<id>.html 模式）。

用法：python scripts/harvest_experts.py <学校名>
配置：.work/experts/<学校名>.json
    {"sources": [{"url": "https://.../Html/Hospitals/Doctors/Overview0.html",
                  "unit": "首都医科大学宣武医院", "source_type": "hospital"}]}
输出：roster/roster_<学校名>_专家页.jsonl（每条带来源页与医生详情页 URL）

只收列表页里 2–4 个汉字、且链接指向医生详情页的条目；同一医院内按详情页去重，
跨医院不去重（同名不同院是两个人，交给校准按医院级英文串区分）。
"""
import json
import os
import re
import sys
import time

import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = os.path.join(ROOT, ".work", "experts")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120.0 Safari/537.36"}
NAME_RE = re.compile(r"^[\u4e00-\u9fa5]{2,4}$")
DOC_RE = re.compile(r"/Html/Doctors/Main/Index_\d+\.html")
STOP = ("专家","医师","团队","名医","更多","详情","首页","科室","简介","预约","挂号","导航")


def clean(s):
    return re.sub(r"\s+", "", s or "")


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return
    school = sys.argv[1]
    cfg = json.load(open(os.path.join(CFG, school + ".json"), encoding="utf-8"))
    os.makedirs(os.path.join(ROOT, "roster"), exist_ok=True)
    out = os.path.join(ROOT, f"roster/roster_{school}_专家页.jsonl")
    seen = set()
    if os.path.exists(out):
        for line in open(out, encoding="utf-8"):
            if line.strip():
                r = json.loads(line)
                seen.add(r["_key"])
    rows, log = [], []
    for src in cfg["sources"]:
        try:
            r = requests.get(src["url"], headers=UA, timeout=25, verify=False)
            r.encoding = r.apparent_encoding
        except Exception as e:
            log.append({"url": src["url"], "status": "err", "err": type(e).__name__})
            print(f'ERR {src["unit"]} {type(e).__name__}')
            continue
        if r.status_code != 200:
            log.append({"url": src["url"], "status": r.status_code})
            print(f'{r.status_code} {src["unit"]}')
            continue
        soup = BeautifulSoup(r.text, "html.parser")
        got, per_page = 0, set()
        for a in soup.find_all("a", href=True):
            href = a["href"]
            if not DOC_RE.search(href):
                continue
            name = clean(a.get_text())
            if not NAME_RE.match(name) or any(k in name for k in STOP):
                continue
            key = f'{src["unit"]}|{href}'
            if key in per_page:
                continue
            per_page.add(key)
            if key in seen:
                continue
            seen.add(key)
            # 卡片结构 ul.dep_box > li.lv2_li：li 首段文字是科室名，可补 department
            dept = ""
            li = a.find_parent("li")
            if li:
                parts = re.split(r"\s+", li.get_text(" ", strip=True))
                if parts and not NAME_RE.match(parts[0]) and 2 <= len(parts[0]) <= 12:
                    dept = parts[0]
            rows.append({"name": name, "institution": school, "unit": src["unit"],
                         "department": dept, "title": "",
                         "detail_url": urljoin(r.url, href),
                         "source_url": src["url"], "source_type": src.get("source_type", "hospital"),
                         "extract_mode": "doctor_list", "accessed_date": "2026-12-20",
                         "_key": key})
            got += 1
        log.append({"url": src["url"], "status": 200, "hits": got})
        print(f'{src["unit"]:28} {got:5} 人')
        time.sleep(0.4)
    with open(out, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"\n{school}: {len(rows)} 条 / {len({r['name'] for r in rows})} 个唯一姓名 / "
          f"{len({r['unit'] for r in rows})} 个单位 → {os.path.relpath(out, ROOT)}")


if __name__ == "__main__":
    main()
