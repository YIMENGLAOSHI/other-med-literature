"""复旦大学附属中山医院：按科室逐页取专家（科室页为服务端渲染，无需 JS）。

来源：https://www.zs-hospital.sh.cn/zhuanye/keshi/index.html 的科室链接，
逐个 /zhuanye/keshi/content/<id>.html 解析「专家学者」区块。
"""
import json
import os
import re
import time

import requests
from bs4 import BeautifulSoup

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "roster", "roster_b03_复旦中山.jsonl")
BASE = "https://www.zs-hospital.sh.cn"
INDEX = BASE + "/zhuanye/keshi/index.html"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0 Safari/537.36"


def get(url, s):
    for _ in range(3):
        try:
            r = s.get(url, timeout=45)
            r.encoding = "utf-8"
            if r.status_code == 200:
                return r.text
        except Exception as e:
            print("  retry", url, e)
        time.sleep(2)
    return ""


def main():
    s = requests.Session()
    s.headers.update({"User-Agent": UA})
    idx = get(INDEX, s)
    ids = sorted(set(re.findall(r"/zhuanye/keshi/content/(\d+)\.html", idx)), key=int)
    print("科室数 =", len(ids))

    rows, pages = [], []
    for i, cid in enumerate(ids, 1):
        url = "%s/zhuanye/keshi/content/%s.html" % (BASE, cid)
        html = get(url, s)
        if not html:
            print("  [%d] %s FAIL" % (i, cid))
            continue
        soup = BeautifulSoup(html, "lxml")
        title = (soup.title.get_text(strip=True) if soup.title else "").split("-")[0].strip()
        got = 0
        for slide in soup.select(".swiper-slide"):
            h2 = slide.find("h2")
            if not h2:
                continue
            name = h2.get_text(strip=True)
            if not (2 <= len(name) <= 4) or not re.fullmatch(r"[\u4e00-\u9fa5·]{2,4}", name):
                continue
            title_txt = ""
            for p in slide.find_all("p"):
                t = p.get_text(" ", strip=True)
                if t.startswith("职称："):
                    title_txt = t.replace("职称：", "").strip()
                    break
            rows.append({
                "name": name,
                "institution": "复旦大学",
                "institution_en": "Fudan University",
                "unit": "复旦大学附属中山医院",
                "department": title,
                "title": title_txt,
                "role": "",
                "is_graduate_supervisor": None,
                "research_area": "",
                "source_url": url,
                "source_type": "hospital",
                "accessed_date": "2026-12-20",
                "match_confidence": "high",
                "evidence": "中山医院官网 学科及专家 / 科室页 专家学者区块",
                "notes": "自动抽取，待人工复核",
            })
            got += 1
        pages.append({"cid": cid, "department": title, "n": got, "url": url})
        print("  [%d] %s %s -> %d" % (i, cid, title, got))
        time.sleep(0.5)

    # 同科室内按姓名去重
    seen, out = set(), []
    for r in rows:
        k = (r["name"], r["department"])
        if k in seen:
            continue
        seen.add(k)
        out.append(r)

    with open(OUT, "w", encoding="utf-8") as f:
        for r in out:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    print("WROTE", OUT, len(out), "条 /", len({r['name'] for r in out}), "人 /", len(pages), "科室")
    empty = [p["department"] or p["cid"] for p in pages if p["n"] == 0]
    if empty:
        print("零专家科室:", "、".join(empty))


if __name__ == "__main__":
    main()
