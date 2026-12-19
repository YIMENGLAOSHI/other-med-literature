"""b02 批次院校师资抓取：校级总站 → 院系子站 → 导师名单，静态表直抓，纯导航/JS 壳标 render_required。

用法：python scripts/harvest_b02.py [--limit-pages 12]
输出：.work/b02/<school>.json（逐页记录）+ roster/roster_b02.csv/jsonl（追加）
遇 502/403/超时：status=blocked，记 http_status 与原因，不长时间重试（最多 2 次，间隔 0.8s）。
"""
import csv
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

WORK = os.path.join(ROOT, ".work", "b02")
LIMIT = 12

SCHOOLS = [
    ("河北中医药大学", "河北", ["https://www.hebcm.edu.cn/"]),
    ("河北医科大学", "河北", ["https://www.hebmu.edu.cn/"]),
    ("河北医科大学临床学院", "河北", ["https://lcyxy.hebmu.edu.cn/", "https://www.hebmu.edu.cn/"]),
    ("邢台医学院", "河北", ["https://www.xtmc.edu.cn/"]),
    ("山西中医药大学", "山西", ["https://www.sxutcm.edu.cn/"]),
    ("山西医科大学", "山西", ["https://www.sxmu.edu.cn/"]),
    ("山西医药学院", "山西", ["https://www.sxyyxy.edu.cn/", "https://www.sxmhxy.edu.cn/"]),
    ("晋中健康学院", "山西", ["https://www.jzjkxy.edu.cn/", "https://www.jzjk.edu.cn/"]),
    ("长治医学院", "山西", ["https://www.czmc.edu.cn/"]),
    ("内蒙古医科大学", "内蒙古", ["https://www.immu.edu.cn/"]),
]

TITLE = r"(教授|副教授|讲师|研究员|副研究员|助理教授|高级讲师|主任医师|副主任医师|主治医师)"
NAME_RE = re.compile(r"([\u4e00-\u9fa5]{2,4})\s*" + TITLE)
TITLE_RE = re.compile(TITLE)
BAD_NAMES = {"学院", "大学", "学校", "研究", "中心", "办公", "教务", "科研", "研究", "生院", "师资",
             "队伍", "导师", "名单", "简介", "概况", "联系", "电话", "邮箱", "地址", "首页", "上一页",
             "下一页", "尾页", "更多", "详情", "返回", "导航", "招生", "就业", "党建", "学生"}

KEY_TEXT = ("师资", "教师", "导师", "人才", "教授", "队伍", "博导", "硕导")
KEY_HREF = ("szdw", "jsdw", "teacher", "faculty", "dsml", "shizi", "szll", "daoshi", "rencai")


def sess():
    s = requests.Session()
    s.headers.update({"User-Agent": UA})
    return s


def get(s, url):
    for i in range(2):
        try:
            r = s.get(url, timeout=15, allow_redirects=True)
        except requests.exceptions.SSLError:
            try:
                r = s.get(url, timeout=15, allow_redirects=True, verify=False)
            except Exception as e:
                if i == 1:
                    return None, 0, f"error:{type(e).__name__}"
                time.sleep(0.8)
                continue
        except Exception as e:
            if i == 1:
                return None, 0, f"error:{type(e).__name__}"
            time.sleep(0.8)
            continue
        if r.status_code in (403, 502, 503, 504, 429):
            return None, r.status_code, f"blocked:{r.status_code}"
        if r.status_code != 200:
            return None, r.status_code, f"http:{r.status_code}"
        r.encoding = r.apparent_encoding or r.encoding
        return r, 200, ""
    return None, 0, "error"


def is_shell(html):
    low = html.lower()
    return ("window.location" in low and len(html) < 800) or \
           ("<app-root" in low or 'id="app"' in low and len(html) < 3000)


def extract(html):
    soup = BeautifulSoup(html, "lxml")
    for t in soup(["script", "style", "nav", "footer"]):
        t.decompose()
    people = {}
    # 1) 静态表格
    for tr in soup.find_all("tr"):
        tds = [td.get_text(" ", strip=True) for td in tr.find_all("td")]
        if len(tds) < 2:
            continue
        name = tds[0].strip()
        if not re.fullmatch(r"[\u4e00-\u9fa5]{2,4}", name) or name in BAD_NAMES:
            continue
        row = " ".join(tds)
        m = TITLE_RE.search(row)
        people[name] = {"name": name, "title": m.group(1) if m else "", "row": row[:120], "src": "table"}
    # 2) 正文“姓名+职称”模式
    text = soup.get_text(" ", strip=True)
    for m in NAME_RE.finditer(text):
        n = m.group(1)
        if n in BAD_NAMES:
            continue
        people.setdefault(n, {"name": n, "title": m.group(2), "row": text[max(0, m.start() - 20):m.end() + 40],
                              "src": "text"})
    return list(people.values()), text


def links(html, base):
    soup = BeautifulSoup(html, "lxml")
    out = []
    host = urlparse(base).netloc
    for a in soup.find_all("a", href=True):
        href = a["href"].strip()
        if href.startswith(("javascript:", "#", "mailto:")):
            continue
        u = urljoin(base, href)
        if urlparse(u).netloc != host:
            continue
        if u.lower().endswith((".pdf", ".doc", ".docx", ".xls", ".xlsx", ".zip", ".jpg", ".png")):
            continue
        txt = a.get_text(" ", strip=True)
        if any(k in txt for k in KEY_TEXT) or any(k in href.lower() for k in KEY_HREF):
            out.append(u)
    return list(dict.fromkeys(out))


def run_one(s, school, province, base_urls):
    rec = {"school": school, "province": province, "base": "", "pages": [], "people": [],
           "status": "", "level": "", "reason": ""}
    home = None
    for b in base_urls:
        r, code, why = get(s, b)
        if r is None:
            rec["pages"].append({"url": b, "status": why})
            continue
        if school[:4] not in r.text and school not in r.text:
            rec["pages"].append({"url": b, "status": "name_not_on_page"})
            continue
        home, rec["base"] = (r, b)
        break
    if home is None:
        rec["status"] = "blocked"
        rec["reason"] = "官网不可达或域名不符：" + "; ".join(p["status"] for p in rec["pages"])[:120]
        return rec
    seen, queue = set(), [home.url]
    found = {}
    while queue and len(seen) < LIMIT:
        u = queue.pop(0)
        if u in seen:
            continue
        seen.add(u)
        r = home if u == home.url else None
        if r is None:
            r, code, why = get(s, u)
            if r is None:
                rec["pages"].append({"url": u, "status": why})
                continue
            time.sleep(0.4)
        if is_shell(r.text):
            rec["pages"].append({"url": u, "status": "render_required", "chars": len(r.text)})
            continue
        ppl, text = extract(r.text)
        rec["pages"].append({"url": u, "status": "ok", "chars": len(text), "people": len(ppl)})
        for p in ppl:
            found.setdefault(p["name"], dict(p, page=u))
        for l in links(r.text, r.url)[:LIMIT]:
            if l not in seen and len(seen) + len(queue) < LIMIT:
                queue.append(l)
    rec["people"] = list(found.values())
    n = len(rec["people"])
    if n == 0:
        rec["status"] = "blocked" if any(p["status"].startswith("blocked") for p in rec["pages"]) else "no_static_list"
        rec["reason"] = "未取得静态名单；页面多为导航或需渲染"
    else:
        rec["status"] = "ok"
        rec["level"] = "全校" if any(p.get("people", 0) > 20 for p in rec["pages"]) else "院系"
    return rec


def main():
    os.makedirs(WORK, exist_ok=True)
    s = sess()
    allrows = []
    for school, province, urls in SCHOOLS:
        fp = os.path.join(WORK, school + ".json")
        if os.path.exists(fp):
            rec = json.load(open(fp, encoding="utf-8"))
        else:
            rec = run_one(s, school, province, urls)
            json.dump(rec, open(fp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(f'{school:14} {rec["status"]:14} {len(rec["people"]):4} {rec["level"]:4} '
              f'{rec["reason"][:50]}')
        for p in rec["people"]:
            allrows.append({"name": p["name"], "institution": school, "institution_en": "",
                            "unit": "", "department": "", "title": p.get("title", ""), "role": "教师",
                            "is_graduate_supervisor": "unknown", "research_area": "",
                            "source_url": p.get("page") or rec.get("base") or "",
                            "source_type": p.get("src", ""), "accessed_date": "2026-12-19",
                            "notes": f'b02; page_chars={next((x.get("chars",0) for x in rec["pages"] if x["url"]==p.get("page")),0)}',
                            "match_confidence": "", "evidence": ""})
    out = os.path.join(ROOT, "roster")
    p = os.path.join(out, "roster_b02.csv")
    with open(p, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(allrows[0].keys()) if allrows else ["name"])
        w.writeheader()
        w.writerows(allrows)
    with open(os.path.join(out, "roster_b02.jsonl"), "w", encoding="utf-8") as f:
        for r in allrows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print("b02 合计", len(allrows))


if __name__ == "__main__":
    main()
