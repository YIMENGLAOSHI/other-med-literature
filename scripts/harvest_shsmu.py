"""上海交通大学研究生导师库：走页面自身的「查询」XHR 取数。

数据来源为渲染页 /dsxxgl/dsfc/index 内 iframe 调用的公开接口
POST /dsxxgl/dsfc/dsfc_yxfy_listpageBs（页面「查询」按钮触发的同一请求），
不构造未公开参数、不伪造凭据。
"""
import json
import os
import time

import requests

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "roster", "roster_b03_上交.jsonl")
BASE = "https://daoshi.shsmu.edu.cn"
API = BASE + "/dsxxgl/dsfc/dsfc_yxfy_listpageBs"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0 Safari/537.36"
PAGE = 100


def make_session():
    s = requests.Session()
    s.headers.update({"User-Agent": UA, "X-Requested-With": "XMLHttpRequest",
                      "Referer": BASE + "/dsxxgl/dsfc/index"})
    s.get(BASE + "/dsxxgl/dsfc/index", timeout=30)
    return s


def query(s, page, zydm="", dsxm="", xsbh=""):
    data = {"xsbh": xsbh, "zydm": zydm, "dsxm": dsxm, "py": "",
            "pageIndex": page, "pageSize": PAGE}
    for attempt in range(3):
        try:
            r = s.post(API, data=data, timeout=60)
            if r.status_code == 200:
                return r.json()
        except Exception as e:
            print("  retry", page, e)
        time.sleep(2)
    return {}


def main():
    s = make_session()
    first = query(s, 1)
    total = first.get("total") or 0
    print("total =", total)
    seen, rows = {}, []
    page = 1
    while True:
        d = first if page == 1 else query(s, page)
        part = d.get("rows") or []
        if not part:
            break
        for it in part:
            key = it.get("JSBH") or it.get("ID")
            if not key or key in seen:
                continue
            seen[key] = 1
            rows.append(it)
        print("  page", page, "got", len(part), "cum", len(rows))
        if page * PAGE >= total:
            break
        page += 1
        time.sleep(0.6)

    out = []
    for it in rows:
        name = (it.get("JSXM") or "").strip()
        if not name:
            continue
        unit = (it.get("XSMC") or "").strip()
        rec = {
            "name": name,
            "institution": "上海交通大学",
            "institution_en": "Shanghai Jiao Tong University",
            "unit": unit or "上海交通大学",
            "department": "",
            "title": "",
            "role": (it.get("DSLB") or "").strip(),
            "is_graduate_supervisor": True,
            "research_area": "",
            "source_url": "%s/dsxxgl/dsfc/grxx?newid=%s&zsyx=%s" % (BASE, it.get("ID"), it.get("ZSYX")),
            "source_type": "gradschool",
            "accessed_date": "2026-12-20",
            "match_confidence": "high",
            "evidence": "daoshi.shsmu.edu.cn 导师库查询接口 dsfc_yxfy_listpageBs（页面「查询」按钮所触发）",
            "notes": "工号 %s；招生院系代码 %s；自动抽取，待人工复核" % (it.get("JSBH"), it.get("ZSYX")),
        }
        out.append(rec)

    with open(OUT, "w", encoding="utf-8") as f:
        for r in out:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    units = {}
    for r in out:
        units[r["unit"]] = units.get(r["unit"], 0) + 1
    print("WROTE", OUT, len(out), "人 /", len(units), "单位")
    for u, c in sorted(units.items(), key=lambda x: -x[1])[:15]:
        print("   %-22s %d" % (u, c))


if __name__ == "__main__":
    main()
