"""b11 专用名册采集：附院专家卡片 / 名医「姓名+科室」对 / 名医荟萃文本区 / 导师文章标题。

用法：python scripts/harvest_b11.py <学校名>
配置：.work/b11/<学校名>.json
"""
import json
import os
import re
import ssl
import sys

import requests
import urllib3
from bs4 import BeautifulSoup

urllib3.disable_warnings()

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"}
NAME = re.compile(r"^[\u4e00-\u9fa5]{2,4}$")
TITLE = re.compile(r"(主任医师|副主任医师|主治医师|医师|主任药师|副主任药师|主任技师|副主任技师|教授|副教授|研究员|副研究员)")
STOP = set("""专家介绍 名医荟萃 名医风采 名医大师 国医大师 全国名中医 长白山特聘教授 特聘教授 吉林省名中医
长春市名中医 全国名老中医药专家 国家岐黄学者 省名中医 龙江名医 省青年名中医 医疗骨干 博士风采 医院概况
医院介绍 医院文化 领导团队 院长致辞 历史沿革 联系我们 组织机构 医院新闻 通知公告 就医指南 就诊流程
挂号流程 专家介绍 预约挂号 下载中心 预算公开 决算公开 住培专栏 首页 名医荟萃 科室导航 临床科室 省中特色
院内制剂 科教工作 科研工作 伦理委员会 法规与指南 党建工作 党的建设 样板支部 党史百年 群团建设 不忘初心
医院简介 院长致辞 领导班子 医院环境 医院荣誉 医疗管理 护理工作 教育科研 党建平台 网站首页 住院部地址
研究生导师 博士 教授 副教授 师资队伍 上一页 下一页 尾页 首页 前往 页 上一 下一
确定 搜索 全部 分类 名医查询 人才培养 学科建设 科学研究 招生就业 合作交流 校园生活 信息公开""".split())


def fetch(u):
    r = requests.get(u, headers=UA, timeout=30, verify=False)
    b = r.content
    for enc in ("utf-8", "gbk", "gb2312"):
        try:
            return b.decode(enc)
        except UnicodeDecodeError:
            continue
    return b.decode("utf-8", "ignore")


def clean_name(s):
    s = re.sub(r"\s+", "", s or "")
    return s if NAME.match(s) and s not in STOP else ""


def row(school, name, unit, dept, title, p, u, mode, role=""):
    return {"name": name, "institution": school, "unit": unit, "department": dept or "",
            "title": title or "", "role": role or p.get("role", ""),
            "is_graduate_supervisor": p.get("grad", ""), "research_area": "",
            "source_url": u, "detail_url": p.get("detail", ""),
            "source_type": p.get("source_type", "hospital"), "extract_mode": mode,
            "accessed_date": "2026-12-20"}


def mode_cards(p, school, rows, log):
    """附院专家卡片：div.ksys_list 内 dd 文本「姓名 职务 职称 简介」。"""
    urls = [p["url"]]
    if p.get("page_template"):
        urls = [p["page_template"].format(i=i) for i in range(1, p.get("pages_max", 1) + 1)]
    for u in urls:
        t = fetch(u)
        soup = BeautifulSoup(t, "html.parser")
        cards = soup.select(p.get("selector", "div.ksys_list dl"))
        n0 = len(rows)
        for c in cards:
            txt = re.sub(r"\s+", " ", c.get_text(" ", strip=True))
            first = txt.split(" ")[0] if txt else ""
            name = clean_name(first)
            if not name:
                continue
            m = TITLE.search(txt)
            dept = ""
            for a in c.find_all("a", href=True):
                if re.search(r"(科室|dept)", a["href"]):
                    dept = re.sub(r"\s+", "", a.get_text())
                    break
            rows.append(row(school, name, p["unit"], dept, m.group(1) if m else "", p, u, "cards"))
        log.append({"url": u, "hits": len(rows) - n0})
        if p.get("page_template") and len(rows) == n0:
            break


def mode_pairs(p, school, rows, log):
    """名医列表：条目内锚点文本「姓名 科室」两段式；每个条目一个 cbox 块。"""
    for u in p["urls"]:
        t = fetch(u)
        soup = BeautifulSoup(t, "html.parser")
        items = soup.select(p.get("item_selector", "div.cbox-5-0"))
        if not items:
            items = [soup]
        n0 = len(rows)
        for it in items:
            a = it.find("a", href=True) or it
            parts = [x for x in re.split(r"\s+", a.get_text(" ", strip=True)) if x]
            if not parts:
                continue
            name = clean_name(parts[0])
            if not name:
                continue
            dept = re.sub(r"\s+", "", parts[1]) if len(parts) > 1 else ""
            rows.append(row(school, name, p["unit"], dept, "", p, u, "pairs"))
        log.append({"url": u, "hits": len(rows) - n0})


def mode_region(p, school, rows, log):
    """正文文本区名单：截取 start_marker 之后、end_marker 之前的纯姓名令牌。"""
    for u in p["urls"]:
        t = fetch(u)
        soup = BeautifulSoup(t, "html.parser")
        txt = re.sub(r"\s+", " ", soup.get_text(" ", strip=True))
        i = txt.rfind(p["start_marker"])
        if i < 0:
            log.append({"url": u, "hits": 0, "note": "start_marker 未命中"})
            continue
        seg = txt[i + len(p["start_marker"]):]
        for em in p.get("end_markers", []):
            j = seg.find(em)
            if j > 0:
                seg = seg[:j]
                break
        n0 = len(rows)
        for tok in seg.split(" "):
            name = clean_name(tok)
            if name:
                rows.append(row(school, name, p["unit"], p.get("dept", ""), "", p, u, "region"))
        log.append({"url": u, "hits": len(rows) - n0})


def mode_articles(p, school, rows, log):
    """CMS 文章列表：`<li><font>[研究生导师]</font><a title="李忠原 博士 教授">`。"""
    for u in p["urls"]:
        t = fetch(u)
        soup = BeautifulSoup(t, "html.parser")
        n0 = len(rows)
        for li in soup.find_all("li"):
            tt = re.sub(r"\s+", " ", li.get_text(" ", strip=True))
            if p.get("title_contains") and p["title_contains"] not in tt:
                continue
            a = li.find("a", href=True)
            if not a:
                continue
            body = a.get("title") or a.get_text(" ", strip=True)
            body = re.sub(r"\s+", " ", body).strip()
            parts = [x for x in body.split(" ") if x]
            name = clean_name(parts[0]) if parts else ""
            if not name:
                continue
            m = TITLE.search(body)
            rows.append(row(school, name, p["unit"], p.get("dept", ""), m.group(1) if m else "",
                            p, u, "articles"))
        log.append({"url": u, "hits": len(rows) - n0})


MODES = {"cards": mode_cards, "pairs": mode_pairs, "region": mode_region, "articles": mode_articles}


def main():
    school = sys.argv[1]
    cfg = json.load(open(os.path.join(ROOT, ".work", "b11", school + ".json"), encoding="utf-8"))
    rows, log, seen = [], [], set()
    for p in cfg["pages"]:
        try:
            MODES[p["mode"]](p, school, rows, log)
        except Exception as e:
            log.append({"mode": p["mode"], "err": f"{type(e).__name__}: {str(e)[:80]}"})
    out_rows = []
    for r in rows:
        k = (r["name"], r["unit"])
        if k in seen:
            continue
        seen.add(k)
        out_rows.append(r)
    out = os.path.join(ROOT, "roster", f"roster_{school}_deep.jsonl")
    with open(out, "w", encoding="utf-8") as f:
        for r in out_rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"{school}: {len(out_rows)} 条 -> {out}")
    for l in log:
        print(" ", l)


if __name__ == "__main__":
    main()
