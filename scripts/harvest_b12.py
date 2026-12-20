"""b12 名册采集：按「可枚举规模」排序后的四校，逐页记录抓取状态用于 WAF 截断量化。

用法：python scripts/harvest_b12.py <校名>
支持校名：山东中医药大学 / 湖南中医药大学 / 江西中医药大学 / 陕西中医药大学

每页记录 {page,url,status,rows,error}，落盘 .work/b12/harvest_log_<校>.json。
输出 roster/roster_<校>_deep.jsonl
"""
import json
import os
import re
import sys
import time

import requests
import urllib3
from bs4 import BeautifulSoup

urllib3.disable_warnings()
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"}
NAME = re.compile(r"^[\u4e00-\u9fa5]{2,4}$")
# 名录页里混进的非人名（专病门诊条目、NG 片段）
STOP_NAME = {"肺结节", "急诊号", "网上预约", "查看更多", "专家介绍", "名医荟萃"}
TITLE = re.compile(r"(主任医师|副主任医师|主治医师|主任药师|副主任药师|主任技师|副主任技师|教授|副教授|研究员|副研究员|主任中医师|副主任中医师)")
DATE = "2026-12-20"
# 名医馆简介文本噪声大，科室只认白名单，宁可留空也不写错
DEPT_WHITE = set("""中医内科 中医外科 中医妇科 中医儿科 中医骨伤科 骨伤科 针灸科 推拿科 康复科 脑病科
心病科 脾胃病科 肺病科 肾病科 肝病科 内分泌科 风湿病科 血液病科 肿瘤科 老年病科 急诊科 重症医学科
皮肤科 眼科 耳鼻咽喉科 口腔科 肛肠科 泌尿外科 神经外科 普外科 心内科 呼吸科 消化科 妇科 儿科
生殖中心男科 男科 治未病科 麻醉科 疼痛科 感染科 介入科 放疗科 中西医结合内科 中西医结合妇产科""".split())


def fetch(u, tries=2):
    last = None
    for _ in range(tries):
        try:
            s = requests.Session()
            s.cookies.set("visited", "1")
            r = s.get(u, headers=UA, timeout=30, verify=False)
            for enc in ("utf-8", "gbk", "gb2312"):
                try:
                    return r.status_code, r.content.decode(enc), ""
                except UnicodeDecodeError:
                    continue
            return r.status_code, r.content.decode("utf-8", "ignore"), ""
        except Exception as e:
            last = f"{type(e).__name__}: {str(e)[:60]}"
            time.sleep(1.2)
    return 0, "", last or "unknown"


def row(school, name, unit, dept, title, p, u, mode):
    return {"name": name, "institution": school, "unit": unit, "department": dept or "",
            "title": title or "", "role": "", "is_graduate_supervisor": "",
            "research_area": "", "source_url": u, "detail_url": p.get("detail", ""),
            "source_type": "hospital", "extract_mode": mode, "accessed_date": DATE}


def clean(s):
    return re.sub(r"\s+", "", s or "")


def harvest_sd(school, cfg, rows, log):
    """山东中医药大学附属医院：doc_intro?page=N，li 内含 doc_intro/<id>.html。"""
    unit = cfg["unit"]
    for i in range(1, cfg["pages"] + 1):
        u = cfg["page_template"].format(i=i)
        st, h, err = fetch(u)
        n0 = len(rows)
        if st == 200 and h:
            soup = BeautifulSoup(h, "html.parser")
            box = soup.select_one(cfg["selector"]) or soup
            for li in box.find_all("li"):
                a = li.find("a", href=re.compile(r"doc_intro/\d+\.html"))
                if not a:
                    continue
                txt = re.sub(r"\s+", " ", li.get_text(" ", strip=True))
                m = re.match(r"^([\u4e00-\u9fa5]{2,4})\s*医师职称：\s*(\S+?)(?:\s*科室：\s*(\S+))?\s*(?:擅长领域|$)", txt)
                if not m:
                    continue
                name, title, dept = m.group(1), m.group(2), clean(m.group(3) or "")
                if not NAME.match(name) or name in STOP_NAME:
                    continue
                p = {"detail": "https://www.sdzydfy.com/" + a["href"]}
                rows.append(row(school, name, unit, dept, title, p, u, "sd_doc_intro"))
        log.append({"page": i, "url": u, "status": st, "rows": len(rows) - n0, "error": err})


def harvest_hn(school, cfg, rows, log):
    """湖南中医药大学第一附属医院：/expert/N/，div.detail「姓名科室：X职称：Y」。"""
    unit = cfg["unit"]
    for i in range(1, cfg["pages"] + 1):
        u = cfg["page_template"].format(i=i)
        st, h, err = fetch(u)
        n0 = len(rows)
        if st == 200 and h:
            soup = BeautifulSoup(h, "html.parser")
            for d in soup.select(cfg["selector"]):
                txt = clean(d.get_text())
                m = re.match(r"^([\u4e00-\u9fa5]{2,4})科室：(.*?)职称：(.*)$", txt)
                if not m:
                    continue
                name, dept, title = m.group(1), m.group(2), m.group(3)
                mt = TITLE.search(title)
                rows.append(row(school, name, unit, dept, mt.group(1) if mt else title[:12],
                                {"detail": u}, u, "hn_expert"))
        log.append({"page": i, "url": u, "status": st, "rows": len(rows) - n0, "error": err})


def harvest_jx(school, cfg, rows, log):
    """江西中医药大学附属医院：/channel/74.html，ul.home-expert li > a[href=/doctor/]。"""
    unit = cfg["unit"]
    u = cfg["url"]
    st, h, err = fetch(u)
    n0 = len(rows)
    if st == 200 and h:
        soup = BeautifulSoup(h, "html.parser")
        for li in soup.select(cfg["selector"]):
            a = li.find("a", href=re.compile(r"/doctor/\d+\.html"))
            if not a:
                continue
            name = clean(a.get("title") or a.get_text())
            if not NAME.match(name) or name in STOP_NAME:
                continue
            info = li.select_one(".expert-info")
            body = clean(info.get_text()) if info else ""
            m = re.match(rf"^{re.escape(name)}科室：(.*?)职称：(.*)$", body)
            dept = m.group(1) if m else ""
            raw_title = m.group(2) if m else ""
            mt = TITLE.search(raw_title)
            p = {"detail": "https://www.jxszyy.com" + a["href"]}
            rows.append(row(school, name, unit, dept, mt.group(1) if mt else raw_title[:12],
                            p, u, "jx_home_expert"))
    log.append({"page": 1, "url": u, "status": st, "rows": len(rows) - n0, "error": err})


def harvest_sx(school, cfg, rows, log):
    """陕西中医药大学附属医院：名医馆单页列名单，逐人抓详情页补科室。"""
    unit = cfg["unit"]
    u = cfg["url"]
    st, h, err = fetch(u)
    n0 = len(rows)
    people = []
    if st == 200 and h:
        soup = BeautifulSoup(h, "html.parser")
        seen = set()
        for a in soup.find_all("a", href=re.compile(r"/famous_doctors/(single|studio|medical_master)/")):
            name = clean(a.get_text())
            if not NAME.match(name) or name in seen or name in ("网上预约", "查看更多"):
                continue
            seen.add(name)
            people.append((name, "https://www.szfy120.com" + a["href"]))
        log.append({"page": 1, "url": u, "status": st, "rows": len(people), "error": err})
    else:
        log.append({"page": 1, "url": u, "status": st, "rows": 0, "error": err})
    for name, du in people:
        st2, h2, err2 = fetch(du)
        dept, title = "", ""
        if st2 == 200 and h2:
            tx = re.sub(r"\s+", " ", BeautifulSoup(h2, "html.parser").get_text(" ", strip=True))
            cands = []
            for c in re.findall(r"([\u4e00-\u9fa5]{2,10}科)", tx):
                c = re.split(r"(?:医院|学院|大学)", c)[-1]
                if not (2 <= len(c) <= 8):
                    continue
                if re.search(r"[省市县区级]|项目|基金|自然|参与|主持|获得|其中|重点|学科|科学|杂志", c):
                    continue
                if c not in DEPT_WHITE:
                    continue
                cands.append(c)
            if cands:
                dept = cands[0]
            mt = TITLE.search(tx)
            if mt:
                title = mt.group(1)
        rows.append(row(school, name, unit, dept, title, {"detail": du}, u, "sx_famous"))
        log.append({"page": "detail", "url": du, "status": st2, "rows": 1, "error": err2})


HANDLERS = {"山东中医药大学": harvest_sd, "湖南中医药大学": harvest_hn,
            "江西中医药大学": harvest_jx, "陕西中医药大学": harvest_sx}


def main():
    school = sys.argv[1]
    cfg = json.load(open(os.path.join(ROOT, ".work", "b12", school + ".json"), encoding="utf-8"))
    rows, log = [], []
    HANDLERS[school](school, cfg, rows, log)
    seen, out = set(), []
    for r in rows:
        k = (r["name"], r["department"])
        if k in seen:
            continue
        seen.add(k)
        out.append(r)
    dst = os.path.join(ROOT, "roster", f"roster_{school}_deep.jsonl")
    with open(dst, "w", encoding="utf-8") as f:
        for r in out:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    ok = sum(1 for l in log if l["status"] == 200)
    bad = [l for l in log if l["status"] != 200]
    json.dump({"school": school, "pages": len(log), "ok_pages": ok, "bad_pages": len(bad),
               "rows_kept": len(out), "log": log},
              open(os.path.join(ROOT, ".work", "b12", f"harvest_log_{school}.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print(f"{school}: 原始 {len(rows)} 去重后 {len(out)}；页 {len(log)}（成功 {ok}，失败 {len(bad)}）")
    for b in bad[:10]:
        print("  BAD", b)


if __name__ == "__main__":
    main()
