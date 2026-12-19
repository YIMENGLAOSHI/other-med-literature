"""中山大学中山医学院名册采集：补教研室/学系归属。

页面为 Drupal 服务端渲染，四个筛选标签各有一份卡片副本：
  .filterregion.filterxx  学系筛选（data-filter=filterNNN）
  .filterregion.filterjys 教研室筛选
卡片 class 里带对应的 filterNNN，可据此反查归属，无需执行 JS。
"""
import json
import os
import re
import sys

from bs4 import BeautifulSoup

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import clean, get  # noqa: E402

URL = "https://zssom.sysu.edu.cn/faculty"
TITLES = ["专职科研人员", "助理教授", "高级讲师", "副教授", "教授", "研究员", "副研究员", "讲师"]
EMAIL = re.compile(r"[\w.+-]+@[\w.-]+\.\w+")
AREA = re.compile(r"研究方向[:：]\s*(.+)$")


def fetch(url):
    r = get(url)
    if not r:
        return None
    raw = r.content
    m = re.search(rb'charset=["\']?\s*([\w-]+)', raw[:3000], re.I)
    enc = m.group(1).decode("ascii", "ignore").lower() if m else None
    for cand in [enc, "utf-8", "gb18030"]:
        if not cand:
            continue
        try:
            return raw.decode(cand)
        except Exception:
            continue
    return raw.decode("gb18030", "replace")


def mapping(region):
    d = {}
    for el in region.find_all("div"):
        f = el.get("data-filter")
        if f:
            d[f] = clean(el.get_text(" ", strip=True))
    return d


def parse_card(card):
    txt = clean(card.get_text(" ", strip=True))
    m = re.match(r"^([\u4e00-\u9fa5]{2,4})\s+", txt)
    if not m:
        return None
    name = m.group(1)
    rest = txt[m.end():]
    title = ""
    for t in TITLES:
        if rest.startswith(t):
            title = t
            rest = rest[len(t):].strip()
            break
    if not title:
        mt = re.match(r"^(教授|副教授|助理教授|高级讲师|讲师|研究员|副研究员|专职科研人员)", rest)
        title = mt.group(1) if mt else ""
    email = ""
    me = EMAIL.search(rest)
    if me:
        email = me.group(0)
    ma = AREA.search(rest)
    area = ma.group(1).strip() if ma else ""
    post = rest
    if email:
        post = post.replace(email, " ")
    post = re.split(r"Email|研究方向", post)[0]
    return {"name": name, "title": title, "email": email, "area": area,
            "post": clean(post)}


def main():
    txt = fetch(URL)
    if not txt:
        print("[FAIL] 无法获取", URL)
        return
    soup = BeautifulSoup(txt, "lxml")
    regs = soup.select(".filterregion")
    xx = mapping([r for r in regs if "filterxx" in (r.get("class") or [])][0])
    jys = mapping([r for r in regs if "filterjys" in (r.get("class") or [])][0])
    people = {}
    for card in soup.select(".filter"):
        cls = set(card.get("class") or [])
        info = parse_card(card)
        if not info:
            continue
        rec = people.setdefault(info["name"], {
            "name": info["name"], "title": "", "email": "", "area": "",
            "department": "", "faculty_group": "", "post": "",
        })
        if not rec["title"] and info["title"]:
            rec["title"] = info["title"]
        if not rec["email"] and info["email"]:
            rec["email"] = info["email"]
        if not rec["area"] and info["area"]:
            rec["area"] = info["area"]
        if not rec["post"] and info["post"]:
            rec["post"] = info["post"]
        for k, v in jys.items():
            if k in cls and not rec["department"]:
                rec["department"] = v
        for k, v in xx.items():
            if k in cls and not rec["faculty_group"]:
                rec["faculty_group"] = v
    rows = list(people.values())
    has_jys = sum(1 for r in rows if r["department"])
    has_xx = sum(1 for r in rows if r["faculty_group"])
    print(f"unique={len(rows)} 有教研室={has_jys} 有学系={has_xx} "
          f"有职称={sum(1 for r in rows if r['title'])}")
    out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                       ".work", "zssom_roster.jsonl")
    with open(out, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print("->", out)


if __name__ == "__main__":
    main()
