"""逐校下钻：首页 → 院系/系所 → 该院系师资页 → 分页，静态表格与“姓名+职称”并列抽取。

用法：python scripts/drill_school.py 河北医科大学 [最多院系数]
输出：.work/drill/<school>.json（pages/people/单位归属），并汇总到 roster/roster_b02_deep.jsonl
"""
import json
import os
import re
import sys
import time
from urllib.parse import urljoin, urlparse

import requests
from bs4 import BeautifulSoup

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from common import UA  # noqa: E402

OUT = os.path.join(ROOT, ".work", "drill")
TITLE = r"(教授|副教授|讲师|研究员|副研究员|助理教授|高级讲师|主任医师|副主任医师|主治医师|主任药师|副主任药师)"
TITLE_RE = re.compile(TITLE)
NAME_RE = re.compile(r"([\u4e00-\u9fa5]{2,4})\s*" + TITLE)
BAD = {"学院", "大学", "学校", "研究", "中心", "办公", "教务", "科研", "师资", "队伍", "导师",
       "名单", "简介", "概况", "联系", "首页", "上一页", "下一页", "尾页", "更多", "详情",
       "返回", "导航", "招生", "就业", "党建", "学生", "新闻", "公告", "下载", "登录", " English"}
DEPT_KW = ("学院", "系", "部", "研究所", "中心", "教研室", "医院")
SZ_KW = ("师资", "教师", "导师", "队伍", "教授", "人才", "博导", "硕导")
SKIP_KW = ("新闻", "公告", "通知", "招生", "就业", "党建", "团学", "下载", "登录", "校友", "图书馆")


def sess():
    s = requests.Session()
    s.headers.update({"User-Agent": UA})
    return s


def get(s, url):
    for i in range(2):
        try:
            r = s.get(url, timeout=12, allow_redirects=True, verify=False)
        except Exception as e:
            if i == 1:
                return None, f"error:{type(e).__name__}"
            time.sleep(0.6)
            continue
        if r.status_code != 200:
            return None, f"http:{r.status_code}"
        r.encoding = r.apparent_encoding or r.encoding
        return r, ""
    return None, "error"


def soup_of(html):
    sp = BeautifulSoup(html, "lxml")
    for t in sp(["script", "style"]):
        t.decompose()
    return sp


def links(sp, base, kws, limit=40):
    host = urlparse(base).netloc
    out = []
    for a in sp.find_all("a", href=True):
        h = a["href"].strip()
        if h.startswith(("javascript:", "#", "mailto:", "tel:")):
            continue
        u = urljoin(base, h)
        if urlparse(u).netloc != host:
            continue
        if re.search(r"\.(pdf|docx?|xlsx?|zip|jpe?g|png|gif|rar)$", u, re.I):
            continue
        t = a.get_text(" ", strip=True)
        if any(k in t for k in kws):
            out.append((u, t[:30]))
        if len(out) >= limit:
            break
    return list(dict.fromkeys(out))


def extract(html):
    sp = soup_of(html)
    title = (sp.title.get_text(strip=True) if sp.title else "")[:40]
    people = {}
    for tr in sp.find_all("tr"):
        tds = [td.get_text(" ", strip=True) for td in tr.find_all("td")]
        if len(tds) < 2 or len(tds) > 8:
            continue
        n = tds[0].strip()
        if not re.fullmatch(r"[\u4e00-\u9fa5]{2,4}", n) or n in BAD:
            continue
        row = " ".join(tds)
        m = TITLE_RE.search(row)
        if not m:
            continue
        people[n] = {"name": n, "title": m.group(1), "src": "table", "row": row[:100]}
    text = sp.get_text(" ", strip=True)
    for m in NAME_RE.finditer(text):
        n = m.group(1)
        if n in BAD:
            continue
        people.setdefault(n, {"name": n, "title": m.group(2), "src": "text",
                              "row": text[max(0, m.start() - 15):m.end() + 30]})
    return title, list(people.values()), len(text)


def drill(school, base, max_dept=18, per_dept=3):
    s = sess()
    rec = {"school": school, "base": base, "depts": [], "people": [], "pages": []}
    r, why = get(s, base)
    if r is None:
        rec["status"] = "blocked"
        rec["reason"] = why
        return rec
    BADN = ("我校", "举办", "要闻", "会议", "讲座", "培训", "通知", "公示", "招标", "采购")
    dep = [x for x in links(soup_of(r.text), r.url, DEPT_KW, 80)
           if re.search(r"(学院|学系|系|部|中心|研究所|教研室|医院)$", x[1])
           and 3 <= len(x[1]) <= 14
           and not any(k in x[1] for k in SKIP_KW + BADN)]
    # 首页没有直接列出院系时，先跳“院系设置/机构设置”类聚合页再收院系链接
    if len(dep) < 6:
        HOP = ("院系设置", "院系", "机构设置", "教学单位", "直属单位", "院部", "组织机构")
        for hu, hn in links(soup_of(r.text), r.url, HOP, 12)[:4]:
            rh, _ = get(s, hu)
            if rh is None:
                continue
            time.sleep(0.3)
            more = [x for x in links(soup_of(rh.text), rh.url, DEPT_KW, 80)
                    if re.search(r"(学院|学系|系|部|中心|研究所|教研室|医院)$", x[1])
                    and 3 <= len(x[1]) <= 14
                    and not any(k in x[1] for k in SKIP_KW + BADN)]
            dep += more
        dep = list(dict.fromkeys(dep))
    dep = dep[:max_dept]
    found = {}
    for u, name in dep:
        rd, why = get(s, u)
        if rd is None:
            rec["pages"].append({"url": u, "status": why})
            continue
        time.sleep(0.3)
        sp = soup_of(rd.text)
        cand = [(u, name)] + links(sp, rd.url, SZ_KW, 8)
        n0 = 0
        seen_p = set()
        for pu, pn in cand[: per_dept + 1]:
            if pu in seen_p:
                continue
            seen_p.add(pu)
            rp = rd if pu == u else get(s, pu)[0]
            if rp is None:
                continue
            if pu != u:
                time.sleep(0.3)
            tt, ppl, chars = extract(rp.text)
            rec["pages"].append({"url": pu, "status": "ok", "chars": chars, "people": len(ppl),
                                 "title": tt})
            for p in ppl:
                key = (p["name"], name)
                if key not in found:
                    found[key] = dict(p, unit=name, page=pu)
                    n0 += 1
        rec["depts"].append({"unit": name, "url": u, "people": n0})
        print(f'  {name[:16]:16} {n0:3}')
    rec["people"] = [{"name": v["name"], "unit": v["unit"], "title": v["title"],
                      "src": v["src"], "page": v["page"], "row": v["row"]}
                     for v in found.values()]
    rec["status"] = "ok" if rec["people"] else "no_static_list"
    return rec


def main():
    school = sys.argv[1]
    cap = int(sys.argv[2]) if len(sys.argv) > 2 else 18
    bases = json.load(open(os.path.join(ROOT, ".work", "b02", "bases.json"), encoding="utf-8"))
    os.makedirs(OUT, exist_ok=True)
    rec = drill(school, bases[school], cap)
    json.dump(rec, open(os.path.join(OUT, school + ".json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print(f'{school} 合计 {len(rec["people"])} 人，院系 {len(rec["depts"])} 个，状态 {rec["status"]}')


if __name__ == "__main__":
    main()
