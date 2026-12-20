"""少而深：单校名单挖掘（院系分页 + 研究生院导师页 + 附属医院专家页）。

用法：
    python scripts/harvest_deep.py <学校名> [--depth 2] [--maxpages 400]

种子写在 .work/deep/<学校名>.json：
    {"seeds": [{"url": "...", "source_type": "school|gradschool|hospital|department",
                "unit": "复旦附属中山医院"}], "allow": ["shmc.fudan.edu.cn", ...]}

抓取规则（只读页面，不绕反爬）：
  1. 只走 allow 里的域名，BFS 深度默认 2；
  2. 名称抽取两种模式：
     a) 链接文本为 2–4 个汉字，且所在页面出现「医师/专家/导师/教授/师资」之一；
     b) 表格行首列为 2–4 个汉字，同行含「主任医师/副主任医师/教授/副教授/研究员」；
  3. 单位归属取 seed 的 unit，医院与院系分开标注（source_type 区分）；
  4. 每条带 page URL 与提取模式，供人工复核。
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
DEEP = os.path.join(ROOT, ".work", "deep")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120.0 Safari/537.36"}
CTX = ("医师", "专家", "导师", "教授", "师资", "名医", "教研室")
TITLES = ("主任医师", "副主任医师", "教授", "副教授", "研究员", "副研究员", "主治医师")
NAME_RE = re.compile(r"^[\u4e00-\u9fa5]{2,3}$")
FOUR_RE = re.compile(r"^[\u4e00-\u9fa5]{4}$")
STOP = ("概况","简介","章程","领导","标识","机构","部门","学院","医院","中心","学科","科学","研究","平台",
        "团队","项目","成果","新闻","公告","动态","专题","服务","信箱","门诊","急诊","住院","体检","招聘",
        "校友","联系","地图","导航","首页","更多","详情","登录","注册","下载","附件","表格","系统","工作",
        "管理","教育","教学","科研","文化","历史","档案","校园","学生","教师","课程","专业","学位","培养",
        "毕业","就业","创业","交流","合作","国际","人才","队伍","建设","发展","改革","规划","评估","质量",
        "监督","审计","财务","资产","设备","实验","安全","后勤","基建","信息","网络","图书","出版","学报",
        "校报","工会","纪检","统战","宣传","党建","团旗","思政","育人","招生","导师","名单","通知","学会",
        "期刊","杂志","视频","图片","源流","博后","本科","研究生","继续","党务","医院","邮箱","预约","挂号")


def clean(s):
    return re.sub(r"\s+", "", s or "")


def fetch(url):
    r = requests.get(url, headers=UA, timeout=15, verify=False)
    r.encoding = r.apparent_encoding
    return r


def extract(url, html, seed):
    soup = BeautifulSoup(html, "html.parser")
    text = soup.get_text(" ", strip=True)
    ctx = any(k in text for k in CTX)
    out = []
    if ctx:
        for a in soup.find_all("a", href=True):
            name = clean(a.get_text())
            if not (NAME_RE.match(name) or FOUR_RE.match(name)) or any(k in name for k in STOP):
                continue
            # 链接附近出现职称词，或链接指向详情页时才收
            parent = clean(a.parent.get_text(" ", strip=True))[:120] if a.parent else ""
            title = next((t for t in TITLES if t in parent), "")
            if title or (NAME_RE.match(name) and re.search(r"(/|_)(\d{3,})", a["href"])):
                out.append((name, title, urljoin(url, a["href"]), "link"))
    for tr in soup.find_all("tr"):
        cells = [clean(td.get_text()) for td in tr.find_all(["td", "th"])]
        if len(cells) < 2 or not NAME_RE.match(cells[0]):
            continue
        row = " ".join(cells)
        if any(t in row for t in TITLES):
            title = next((t for t in TITLES if t in row), "")
            out.append((cells[0], title, url, "table"))
    return out, ctx


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return
    school = sys.argv[1]
    depth = int(sys.argv[sys.argv.index("--depth") + 1]) if "--depth" in sys.argv else 2
    maxpages = int(sys.argv[sys.argv.index("--maxpages") + 1]) if "--maxpages" in sys.argv else 400
    cfg = json.load(open(os.path.join(DEEP, school + ".json"), encoding="utf-8"))
    allow = set(cfg["allow"])
    seen_page, seen_person = set(), set()
    people, log = [], []
    queue = [(s["url"], s, 0) for s in cfg["seeds"]]
    n = 0
    while queue and n < maxpages:
        url, seed, d = queue.pop(0)
        if url in seen_page:
            continue
        seen_page.add(url)
        n += 1
        try:
            r = fetch(url)
        except Exception as e:
            log.append({"url": url, "status": "err", "err": type(e).__name__})
            continue
        if r.status_code != 200:
            log.append({"url": url, "status": r.status_code})
            continue
        rows, ctx = extract(url, r.text, seed)
        log.append({"url": url, "status": 200, "bytes": len(r.text), "ctx": ctx, "hits": len(rows)})
        for name, title, src, mode in rows:
            key = (name, seed["unit"])
            if key in seen_person:
                continue
            seen_person.add(key)
            people.append({"name": name, "institution": school, "unit": seed["unit"],
                           "department": seed.get("department", ""), "title": title,
                           "source_url": src, "source_type": seed["source_type"],
                           "extract_mode": mode, "accessed_date": "2026-12-20"})
        if d < depth:
            soup = BeautifulSoup(r.text, "html.parser")
            for a in soup.find_all("a", href=True):
                t = clean(a.get_text())
                if not (any(k in t for k in ("专家", "医师", "导师", "师资", "名医", "科室", "教研室", "下页", "下一页")) or re.search(r"list|szdw|dsmd", a["href"])):
                    continue
                nxt = urljoin(url, a["href"])
                if urlparse(nxt).netloc not in allow:
                    continue
                queue.append((nxt, seed, d + 1))
    out = {"school": school, "status": "ok" if people else "no_static_list",
           "people": people, "pages": log, "fetched": n}
    os.makedirs(os.path.join(DEEP, "out"), exist_ok=True)
    json.dump(out, open(os.path.join(DEEP, "out", school + ".json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    by_src = {}
    for p in people:
        by_src[p["source_type"]] = by_src.get(p["source_type"], 0) + 1
    print(f"{school} 合计 {len(people)} 人，页面 {n}，来源分布 {by_src}")


if __name__ == "__main__":
    main()
