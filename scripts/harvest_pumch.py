"""北京协和医院「医师介绍」抓全量：科室页 → /doctor.html → 分页 p/N。

用法：python scripts/harvest_pumch.py
配置：.work/experts/北京协和医学院.json（可覆盖 depart_index / unit）
输出：roster/roster_北京协和医学院_专家页.jsonl

结构依据（2026-12-20 实测）：
  科室导航 https://www.pumch.cn/department.html 内含 /department_<key>.html
  每科医师页 /department_<key>/doctor.html 正文「共 N 名医生」，每页 10 条，
  条目 DOM 为 <a><div class="info"><div class="h2">姓名</div><div class="inline">职称…</div>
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
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120.0 Safari/537.36"}
NAME_RE = re.compile(r"^[\u4e00-\u9fa5]{2,4}$")
DEPT_RE = re.compile(r"/department_[a-z0-9]+\.html$")


def get(url):
    for _ in range(3):
        try:
            r = requests.get(url, headers=UA, timeout=25, verify=False)
            r.encoding = r.apparent_encoding
            if r.status_code == 200:
                return r
        except Exception:
            pass
        time.sleep(1.2)
    return None


def dept_name(soup):
    for a in soup.find_all("a", href=True):
        if re.search(r"/department_[a-z0-9]+\.html$", a["href"]):
            t = re.sub(r"\s+", "", a.get_text())
            if NAME_RE.match(t) and t not in ("科室导航",):
                return t
    return ""


def parse_doctors(html):
    soup = BeautifulSoup(html, "html.parser")
    out = []
    for div in soup.find_all("div", class_="info"):
        h2 = div.find("div", class_="h2")
        if not h2:
            continue
        name = re.sub(r"\s+", "", h2.get_text())
        if not NAME_RE.match(name):
            continue
        inline = div.find("div", class_="inline")
        title = re.sub(r"\s+", " ", inline.get_text(" ", strip=True)) if inline else ""
        out.append((name, title[:80]))
    return soup, out


def main():
    cfgf = os.path.join(ROOT, ".work", "experts", "北京协和医学院.json")
    cfg = json.load(open(cfgf, encoding="utf-8")) if os.path.exists(cfgf) else {}
    index = cfg.get("depart_index", "https://www.pumch.cn/department.html")
    unit = cfg.get("unit", "北京协和医院")
    school = "北京协和医学院"
    r = get(index)
    if not r:
        print("科室导航不可达")
        return
    soup = BeautifulSoup(r.text, "html.parser")
    depts, dept_of = [], {}
    for a in soup.find_all("a", href=True):
        u = urljoin(r.url, a["href"])
        if DEPT_RE.search(u) and u not in depts:
            depts.append(u)
            t = re.sub(r"\s+", "", a.get_text())
            if NAME_RE.match(t):
                dept_of[u] = t
    print("科室数", len(depts), "有名字映射", len(dept_of))
    rows, seen = [], set()
    out = os.path.join(ROOT, f"roster/roster_{school}_专家页.jsonl")
    if os.path.exists(out):
        for line in open(out, encoding="utf-8"):
            if line.strip():
                rows.append(json.loads(line))
                seen.add((json.loads(line)["unit"], json.loads(line)["name"]))
    for du in depts:
        key = du.rsplit("/", 1)[-1].replace(".html", "")
        base = f"https://www.pumch.cn/{key}/doctor"
        r1 = get(base + ".html")
        if not r1:
            print(f"{key:28} 医师页不可达")
            continue
        s1, first = parse_doctors(r1.text)
        dn = dept_of.get(du) or dept_name(s1) or key
        if dn in ("首页", ""):
            dn = key
        text = s1.get_text(" ", strip=True)
        m = re.search(r"共\s*(\d+)\s*名医生", text)
        total = int(m.group(1)) if m else len(first)
        pages = max(1, (total + 9) // 10)
        docs = list(first)
        for pno in range(2, pages + 1):
            rp = get(f"{base}/p/{pno}.html")
            if not rp:
                break
            _, more = parse_doctors(rp.text)
            if not more:
                break
            docs += more
            time.sleep(0.3)
        got = 0
        for name, title in docs:
            k = (f"{unit}·{dn}", name)
            if k in seen:
                continue
            seen.add(k)
            rows.append({"name": name, "institution": school, "unit": f"{unit}·{dn}",
                         "department": dn, "title": title,
                         "detail_url": base + ".html", "source_url": index,
                         "source_type": "hospital", "extract_mode": "pumch_doctor_list",
                         "accessed_date": "2026-12-20", "_key": f"{k[0]}|{name}"})
            got += 1
        print(f"{dn:20} 报表 {total:4}  取到 {len(docs):4}  新增 {got:4}")
        time.sleep(0.4)
    with open(out, "w", encoding="utf-8") as f:
        for x in rows:
            f.write(json.dumps(x, ensure_ascii=False) + "\n")
    print(f"\n{school}: {len(rows)} 条 / {len({x['name'] for x in rows})} 唯一姓名 → {os.path.relpath(out, ROOT)}")


if __name__ == "__main__":
    main()
