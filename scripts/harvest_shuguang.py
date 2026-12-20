"""上海中医药大学附属曙光医院：名医风采逐页取名医，再补详情页。

入口：https://www.sgyy.cn/jyzn/myfc1/myfc.htm（含国医大师/全国名中医/上海市名中医分类页），
详情页：/info/<栏目>/<id>.htm。
"""
import json
import os
import re
import time
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "roster", "roster_b03_上中医曙光.jsonl")
BASE = "https://www.sgyy.cn"
ROOT_PAGE = BASE + "/jyzn/myfc1/myfc.htm"
CATS = ["myfc/gyds.htm", "myfc/qgmzy.htm", "myfc/shsmzy.htm"]
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0 Safari/537.36"


def get(url, s):
    for _ in range(3):
        try:
            r = s.get(url, timeout=45)
            r.encoding = "utf-8"
            if r.status_code == 200:
                return r.text
            if r.status_code == 404:
                return ""
        except Exception as e:
            print("  retry", url, e)
        time.sleep(2)
    return ""


def people_from(html):
    soup = BeautifulSoup(html, "lxml")
    out = []
    for a in soup.find_all("a", href=True):
        t = a.get_text(" ", strip=True)
        href = a["href"]
        if re.fullmatch(r"[\u4e00-\u9fa5·]{2,4}", t) and "/info/" in href:
            out.append((t, href))
    return out


TITLE_TOKENS = ("主任医师", "副主任医师", "教授", "副教授", "研究员", "副研究员",
                "博士生导师", "硕士生导师")


def parse_detail(html):
    """详情页无「职称：」字段，从正文（「点击数」之后）抽职称/导师身份词与科室。"""
    soup = BeautifulSoup(html, "lxml")
    txt = soup.get_text("\n", strip=True)
    i = txt.find("点击数")
    head = txt[i:i + 900] if i > 0 else txt[:900]
    titles = []
    for t in TITLE_TOKENS:
        if t in head and t not in titles:
            titles.append(t)
    m = re.search(r"曙光医院([\u4e00-\u9fa5]{2,10}科)", head)
    dept = m.group(1) if m else ""
    body = [x for x in head.split("\n") if len(x) > 40]
    return "、".join(titles), dept, (body[0] if body else "")


CAT_OF = (("gyds", "国医大师"), ("qgmzy", "全国名中医"), ("shsmzy", "上海市名中医"))


def main():
    s = requests.Session()
    s.headers.update({"User-Agent": UA})
    found, pages = {}, []

    # 列表页：首页 + 分页 + 三个分类页
    queue = [ROOT_PAGE] + [BASE + "/jyzn/myfc1/" + c for c in CATS]
    for n in range(1, 12):
        queue.append(BASE + "/jyzn/myfc1/myfc/%d.htm" % n)
    for n in range(1, 6):
        for c in CATS:
            queue.append(BASE + "/jyzn/myfc1/" + c.replace(".htm", "/%d.htm" % n))

    for url in queue:
        html = get(url, s)
        if not html:
            continue
        got = people_from(html)
        pages.append({"url": url, "n": len(got)})
        for name, href in got:
            rec = found.setdefault(name, {"url": urljoin(url, href), "cats": set()})
            for key, label in CAT_OF:
                if "/myfc/%s" % key in url:
                    rec["cats"].add(label)
        time.sleep(0.4)

    print("列表页", len(pages), "；名医", len(found))

    rows = []
    for i, (name, info) in enumerate(sorted(found.items()), 1):
        url = info["url"]
        html = get(url, s)
        title = dept = intro = ""
        if html:
            title, dept, intro = parse_detail(html)
            time.sleep(0.3)
        rows.append({
            "name": name,
            "institution": "上海中医药大学",
            "institution_en": "Shanghai University of Traditional Chinese Medicine",
            "unit": "上海中医药大学附属曙光医院",
            "department": dept,
            "title": title,
            "role": "、".join(sorted(info["cats"])) or "名医风采",
            "is_graduate_supervisor": None,
            "research_area": "",
            "source_url": url,
            "source_type": "hospital",
            "accessed_date": "2026-12-20",
            "match_confidence": "high",
            "evidence": "曙光医院官网 就诊指南/名医风采（含国医大师、全国名中医、上海市名中医分类）",
            "notes": (intro.replace("\n", " ")[:120] + "…") if intro else "自动抽取，待人工复核",
        })
        print("  [%d] %s %s | %s" % (i, name, dept, title))

    with open(OUT, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print("WROTE", OUT, len(rows), "人")
    withdetail = sum(1 for r in rows if r["title"] or r["department"])
    print("补到详情页字段:", withdetail, "/", len(rows))


if __name__ == "__main__":
    main()
