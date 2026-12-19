"""试点：12 所院校校级师资名册采集（首页发现师资入口 → 抓列表页 → 抽取姓名）。

策略：
1. 访问院校首页与若干已知入口，收集含"师资/教师/导师/人才/队伍/专家"的链接；
2. 对候选页抓取，抽取形如 2–4 个汉字的链接文本作为姓名候选；
3. 同页出现 >=3 个姓名候选才认定为名录页，记录来源 URL；
4. 输出 roster.csv / roster.jsonl / coverage.md，并保存 HTML 快照。

不做的事：不登录、不绕验证码、不猜个人邮箱、不合并同名。
"""
import json
import os
import re
import sys
from urllib.parse import urljoin, urlparse

from bs4 import BeautifulSoup

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import SNAP, clean, get, snapshot  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TODAY = "2026-12-19"

SCHOOLS = [
    ("北京协和医学院", "Peking Union Medical College", ["https://www.pumc.edu.cn/"]),
    ("北京大学医学部", "Peking University Health Science Center", ["https://www.bjmu.edu.cn/"]),
    ("复旦大学上海医学院", "Fudan University Shanghai Medical College", ["https://shmc.fudan.edu.cn/"]),
    ("上海交通大学医学院", "Shanghai Jiao Tong University School of Medicine", ["https://www.shsmu.edu.cn/"]),
    ("浙江大学医学院", "Zhejiang University School of Medicine", ["http://www.med.zju.edu.cn/"]),
    ("中山大学中山医学院", "Sun Yat-sen University Zhongshan School of Medicine", ["https://zssom.sysu.edu.cn/"]),
    ("四川大学华西临床医学院", "West China School of Medicine Sichuan University", ["https://wcsm.scu.edu.cn/"]),
    ("中南大学湘雅医学院", "Xiangya School of Medicine Central South University", ["https://xysm.csu.edu.cn/"]),
    ("华中科技大学同济医学院", "Tongji Medical College Huazhong University of Science and Technology",
     ["http://www.tjmu.edu.cn/"]),
    ("首都医科大学", "Capital Medical University", ["https://www.ccmu.edu.cn/"]),
    ("中国医科大学", "China Medical University", ["https://www.cmu.edu.cn/"]),
    ("南方医科大学", "Southern Medical University", ["https://www.smu.edu.cn/"]),
]

LINK_KW = ("师资", "教师", "导师", "人才", "队伍", "专家", "教授", "教研", "faculty", "staff")
NAME_RE = re.compile(r"^[\u4e00-\u9fa5]{2,4}$")
BAD = {"教授", "副教授", "讲师", "主任", "教师", "师资", "更多", "首页", "名单", "队伍", "简介",
       "详情", "姓名", "职称", "学院", "学校", "医学", "导师", "人才", "专家", "全部", "列表"}
TITLE_RE = re.compile(r"(主任医师|副主任医师|教授|副教授|讲师|研究员|副研究员|主治医师|博导|硕导)")


def same_site(a, b):
    ha, hb = urlparse(a).netloc, urlparse(b).netloc
    root = lambda h: ".".join(h.split(".")[-3:]) if h.endswith(".edu.cn") else ".".join(h.split(".")[-2:])
    return ha and root(ha) == root(hb)


def discover_links(base, html, limit=12):
    soup = BeautifulSoup(html, "lxml")
    out = []
    for a in soup.find_all("a", href=True):
        t = clean(a.get_text())
        if not t or len(t) > 24:
            continue
        if any(k in t for k in LINK_KW) or any(k in a["href"] for k in ("szdw", "shizi", "faculty", "teacher")):
            u = urljoin(base, a["href"])
            if same_site(u, base):
                if u not in out:
                    out.append(u)
        if len(out) >= limit:
            break
    return out


def extract_names(html, url):
    soup = BeautifulSoup(html, "lxml")
    names, titles = [], {}
    for a in soup.find_all("a", href=True):
        t = clean(a.get_text()).strip()
        if NAME_RE.match(t) and t not in BAD:
            if t not in names:
                names.append(t)
            block = clean(a.parent.get_text())[:80] if a.parent else ""
            m = TITLE_RE.search(block)
            if m and t not in titles:
                titles[t] = m.group(1)
    return names, titles


def main():
    roster, coverage = [], []
    for cn, en, seeds in SCHOOLS:
        fetched, pages, names_all, titles = 0, [], {}, {}
        queue = list(seeds)
        seen = set()
        home_ok = False
        while queue and fetched < 14:
            url = queue.pop(0)
            if url in seen:
                continue
            seen.add(url)
            r = get(url, timeout=25)
            if r is None:
                pages.append({"url": url, "status": "error"})
                continue
            if r.status_code != 200:
                pages.append({"url": url, "status": r.status_code})
                continue
            home_ok = True
            snapshot(url, r.text)
            fetched += 1
            names, ttl = extract_names(r.text, url)
            for u in discover_links(url, r.text):
                if u not in seen and len(queue) < 26:
                    queue.append(u)
            if len(names) >= 3:
                pages.append({"url": url, "status": 200, "names": len(names)})
                for n in names:
                    names_all.setdefault(n, url)
                    if n in ttl:
                        titles.setdefault(n, ttl[n])
        for n, u in names_all.items():
            roster.append({
                "name": n, "institution": cn, "institution_en": en, "unit": cn, "department": "",
                "title": titles.get(n, ""), "role": "faculty", "is_graduate_supervisor": "",
                "research_area": "", "source_url": u, "source_type": "official_university_site",
                "accessed_date": TODAY, "notes": "pilot：校级名录页自动抽取",
            })
        coverage.append({"school": cn, "home_ok": home_ok, "pages_fetched": fetched,
                         "list_pages": sum(1 for p in pages if p.get("names")),
                         "names": len(names_all), "detail": pages[:8]})

    os.makedirs(f"{ROOT}/roster", exist_ok=True)
    with open(f"{ROOT}/roster/roster.jsonl", "w", encoding="utf-8") as f:
        for r in roster:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    cols = ["name", "institution", "institution_en", "unit", "department", "title", "role",
            "is_graduate_supervisor", "research_area", "source_url", "source_type",
            "accessed_date", "notes"]
    with open(f"{ROOT}/roster/roster.csv", "w", encoding="utf-8-sig", newline="") as f:
        f.write(",".join(cols) + "\n")
        for r in roster:
            f.write(",".join(f'"{str(r[c]).replace(chr(34), chr(39))}"' for c in cols) + "\n")
    json.dump(coverage, open(f"{ROOT}/reports/pilot_coverage.json", "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    for c in coverage:
        print(f"{c['school']}\t首页{c['home_ok']}\t页面{c['pages_fetched']}\t名录页{c['list_pages']}\t姓名{c['names']}")
    print("合计", len(roster))


if __name__ == "__main__":
    main()
