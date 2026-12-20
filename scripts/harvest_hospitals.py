"""从各校医学部/医学院官网抓附属医院清单（直属/非直属分开记，附来源 URL）。

做法：取医学部首页 → 找「直属附属医院 / 附属医院 / 共建医院 / 教学医院」入口 →
逐页提取以「医院」结尾的名称 → 按入口类别归为 直属 / 非直属 / 未注明。
不使用任何伪造请求头，不绕反爬；页面不可达即记 fail，不猜。
"""
import csv
import os
import re
import subprocess
import sys
from urllib.parse import urljoin

from bs4 import BeautifulSoup

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = "Mozilla/5.0 (compatible; other-med-literature/1.0; research use)"
BLACK = {"附属医院", "医院", "直属附属医院", "非直属附属医院", "共建医院", "教学医院",
         "医院管理", "医院快讯", "医院发展研究院", "附属医院列表", "医院列表"}
ENTRY = ("直属附属医院", "非直属附属医院", "附属医院", "共建医院", "教学医院", "临床医院")


def get(url, timeout=20):
    try:
        p = subprocess.run(["curl", "-sL", "--max-time", str(timeout), "-A", UA, url],
                           capture_output=True, timeout=timeout + 10)
        return p.stdout.decode("utf-8", "ignore")
    except Exception:
        return ""


def relation_of(label):
    if "直属" in label and "非直属" not in label:
        return "直属"
    if any(k in label for k in ("非直属", "共建", "教学")):
        return "非直属"
    return "未注明"


def clean_name(t):
    t = t.strip()
    for sep in ("（", "(", " "):
        if sep in t:
            t = t.split(sep)[0]
    t = t.strip()
    if not (4 <= len(t) <= 25) or not t.endswith("医院"):
        return ""
    if t in BLACK:
        return ""
    if any(w in t for w in ("医疗服务", "直属附属", "非直属", "共建", "教学", "是", "为", "其",
                            "原名", "更名", "前身", "我国", "年", "的", "与", "及", "、", "，",
                            "。", "）", ")", "；")):
        return ""
    return t


def names_from(html):
    sp = BeautifulSoup(html, "html.parser")
    out = set()
    for el in sp.find_all(["a", "li", "h3", "h4", "p", "td", "span", "div"]):
        n = clean_name(el.get_text(" ", strip=True))
        if n:
            out.add(n)
    return out


def harvest(school, url):
    home = get(url)
    if not home:
        return [], "home_fail"
    sp = BeautifulSoup(home, "html.parser")
    entries = []
    for a in sp.find_all("a"):
        label = a.get_text(" ", strip=True)
        href = a.get("href") or ""
        if not href or not any(k in label for k in ENTRY):
            continue
        if len(label) > 12:
            continue
        entries.append((label, urljoin(url, href)))
    seen, rows = set(), []
    for label, u in entries:
        if u in seen:
            continue
        seen.add(u)
        html = get(u)
        if not html:
            continue
        for n in names_from(html):
            rows.append((school, n, relation_of(label), u))
    # 同一医院可能在多页出现，保留第一个（直属优先）
    order = {"直属": 0, "非直属": 1, "未注明": 2}
    best = {}
    for r in rows:
        k = r[1]
        if k not in best or order[r[2]] < order[best[k][2]]:
            best[k] = r
    return list(best.values()), ("ok" if best else "no_names")


def main():
    schools = list(csv.DictReader(open(os.path.join(ROOT, "roster", "schools.csv"), encoding="utf-8-sig")))
    targets = [r for r in schools if r.get("school_type") == "综合大学医学院"]
    if len(sys.argv) > 1:
        want = set(sys.argv[1].split(","))
        targets = [r for r in targets if r["school"] in want]
    rows, report = [], []
    for r in targets:
        got, status = harvest(r["school"], r["med_unit_url"])
        rows += [{"school": g[0], "hospital": g[1], "relation": g[2], "source": g[3],
                  "collected_date": "2026-12-20", "note": "医学部/医学院官网附属医院栏目"} for g in got]
        report.append((r["school"], status, len(got)))
        print(f"{r['school']:8} {status:10} {len(got)}")
    with open(os.path.join(ROOT, "roster", "hospitals_verify.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["school", "hospital", "relation", "source", "collected_date", "note"])
        w.writeheader()
        w.writerows(rows)
    print("医院行", len(rows), "校", len(report))


if __name__ == "__main__":
    main()
