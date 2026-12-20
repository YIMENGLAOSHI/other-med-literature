"""b10 专用名册采集：附属医院 API / 院系正文 / 导师表格 / docx 附件四类入口。

与 b08/b09 脚本的差别：
  * 统一 fetch()：先 requests，遇到旧式 TLS（unsafe legacy renegotiation / EOF）自动
    回退 urllib3 ProxyManager + OP_LEGACY_SERVER_CONNECT；中国医大、辽宁中医附院、
    锦医研究生学院三站都只在旧式 TLS 下可读。
  * 新增 api_surname：按姓氏枚举接口返回的医生/专家（附一 CMS 无科室维度，只能按姓名查）。

用法：python scripts/harvest_b10.py <学校名>
输出：roster/roster_<学校名>_deep.jsonl
"""
import json
import os
import re
import ssl
import sys
import zipfile

import requests
import urllib3
from bs4 import BeautifulSoup

urllib3.disable_warnings()

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"}
NAME = re.compile(r"^[\u4e00-\u9fa5]{2,4}$")
STOP = set("""首页 上页 下页 尾页 更多 详情 学院 学院概况 学院简介 现任领导 组织机构 师资队伍 导师简介
教学名师 本科教学 科学研究 学科建设 研究生教育 党建工会 学生工作 科室设置 科室介绍 专家名师 学院文化
当前位置 版权所有 友情链接 技术支持 医院概况 新闻中心 就诊指南 临床科室 医疗科室 医辅科室 重点专科
重点学科 名医工作室 名医荟萃 国医大师 全国名中医 国家级名老中医 省级名医 市级名医 出诊医生简介
科教之窗 护理园地 党建行风 医院文化 分院机构 名医查询 所有科室 专家门诊 其它 科室 姓名 职称 简介
导师队伍 博士研究生导师 硕士研究生导师 一级学科 学科 代码 导师 单位 聘任单位 基础医学 生物学
人体解剖学 组织胚胎学 免疫学 病原生物学 病理学 病理生物学 生理学 微生物学 神经生物学 发育生物学
细胞生物学 生物化学 分子生物学 生物技术 研究生学院 招生工作 教学培养 学位工作 学生管理 就业工作
基地管理 医师资格考试 住院医师规范化 党建园地 学位点建设 研究生管理系统 学院简介 机构设置
学院文化 联系我们 设为首页 加入收藏 站内搜索 年度 人选 获得者 津贴 称号 教学名师
优秀教师 招生类型 学博 学硕 专硕 姓名 序号 副教授 讲师 助教 研究员 副研究员
主任医师 副主任医师 主治医师 医师 护师 技师 药师 教授""".split())

_PM = None


def legacy_bytes(u, referer=None):
    """旧式 TLS（OP_LEGACY_SERVER_CONNECT）+ 代理，返回原始字节。"""
    global _PM
    if _PM is None:
        ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
        ctx.check_hostname = False
        ctx.verify_mode = ssl.CERT_NONE
        ctx.options |= ssl.OP_LEGACY_SERVER_CONNECT
        ctx.set_ciphers("DEFAULT@SECLEVEL=1")
        _PM = urllib3.ProxyManager(os.environ.get("https_proxy", "http://127.0.0.1:18080"),
                                   ssl_context=ctx, timeout=urllib3.Timeout(60))
    h = dict(UA)
    if referer:
        h["Referer"] = referer
    return _PM.request("GET", u, headers=h).data


def fetch(u, referer=None):
    try:
        r = requests.get(u, headers={**UA, **({"Referer": referer} if referer else {})},
                         timeout=30, verify=False)
        b = r.content
    except Exception:
        b = legacy_bytes(u, referer)
    for enc in ("utf-8", "gbk", "gb2312"):
        try:
            return b.decode(enc)
        except UnicodeDecodeError:
            continue
    return b.decode("utf-8", "ignore")


def clean_name(s):
    s = re.sub(r"\s+", "", s or "")
    return s if NAME.match(s) and s not in STOP else ""


# ---------------- 采集模式 ----------------

def mode_api_surname(p, school):
    """按姓氏枚举接口；cfg: api, surnames, title_keep, unit, source_type, role"""
    keep = re.compile(p["title_keep"]) if p.get("title_keep") else None
    s = requests.Session()
    s.headers.update({**UA, "Referer": p.get("referer", p["api"])})
    agg = {}
    for ch in p["surnames"]:
        page = 1
        while True:
            r = s.get(p["api"], params={"doctorName": ch, "current": page, "size": 100},
                      timeout=30, verify=False)
            data = r.json().get("data") or {}
            recs = data.get("records") or []
            for x in recs:
                name = clean_name(x.get("name"))
                title = (x.get("title") or "").strip()
                if not name:
                    continue
                if keep and not keep.search(title):
                    continue
                agg.setdefault(name, set()).add(title)
            total = data.get("total") or 0
            if not recs or page * 100 >= total:
                break
            page += 1
    rows = []
    for name, titles in agg.items():
        rows.append({"name": name, "institution": school, "unit": p["unit"], "department": "",
                     "title": " / ".join(sorted(t for t in titles if t)),
                     "role": p.get("role", ""), "is_graduate_supervisor": p.get("grad", ""),
                     "research_area": "", "source_url": p["api"], "detail_url": "",
                     "source_type": p.get("source_type", "hospital"),
                     "extract_mode": "api_surname", "accessed_date": "2026-12-20"})
    return rows


def mode_content_anchors(p, school):
    """院系正文页：容器内的姓名锚点与「整段只有一个姓名」的段落。

    cfg: url, page_template（第 2 页起，{i} 为页码）, pages_max, container_id/container_class,
         unit, dept
    同校页面写法不一：解剖学教研室把姓名写成纯段落，病理学教研室写成锚点，都要收。
    """
    rows = []
    urls = [p["url"]]
    if p.get("page_template"):
        urls += [p["page_template"].format(i=i) for i in range(1, p.get("pages_max", 2))]
    for u in urls:
        t = fetch(u, p.get("referer"))
        soup = BeautifulSoup(t, "html.parser")
        box = None
        if p.get("container_id"):
            box = soup.find(id=p["container_id"])
        if box is None and p.get("container_class"):
            box = soup.find(class_=p["container_class"])
        if box is None:
            continue
        seen_here = set()
        for a in box.find_all("a", href=True):
            name = clean_name(a.get_text(" ", strip=True))
            if not name or name in seen_here:
                continue
            seen_here.add(name)
            rows.append({"name": name, "institution": school, "unit": p["unit"],
                         "department": p.get("dept", ""), "title": "", "role": p.get("role", ""),
                         "is_graduate_supervisor": p.get("grad", ""), "research_area": "",
                         "source_url": u, "detail_url": a["href"],
                         "source_type": p.get("source_type", "school"),
                         "extract_mode": "content_anchors", "accessed_date": "2026-12-20"})
        for tag in box.find_all("p"):
            name = clean_name(tag.get_text(" ", strip=True))
            if not name or name in seen_here:
                continue
            seen_here.add(name)
            rows.append({"name": name, "institution": school, "unit": p["unit"],
                         "department": p.get("dept", ""), "title": "", "role": p.get("role", ""),
                         "is_graduate_supervisor": p.get("grad", ""), "research_area": "",
                         "source_url": u, "detail_url": "",
                         "source_type": p.get("source_type", "school"),
                         "extract_mode": "content_paras", "accessed_date": "2026-12-20"})
    return rows


def mode_tokens(p, school):
    """正文纯文本名单：cfg: url, container_class, unit, dept, stop_at(默认「共N条」)"""
    rows = []
    for u in p.get("urls") or [p["url"]]:
        t = fetch(u, p.get("referer"))
        soup = BeautifulSoup(t, "html.parser")
        box = soup.find(id=p["container_id"]) if p.get("container_id") else None
        if box is None and p.get("container_class"):
            box = soup.find(class_=p["container_class"])
        box = box or soup
        txt = re.sub(r"\s+", " ", box.get_text(" ", strip=True))
        m = re.search(r"共\s*\d+\s*条", txt)
        if m:
            txt = txt[:m.start()]
        for tok in txt.split(" "):
            name = clean_name(tok)
            if name:
                rows.append({"name": name, "institution": school, "unit": p["unit"],
                             "department": p.get("dept", ""), "title": "", "role": p.get("role", ""),
                             "is_graduate_supervisor": p.get("grad", ""), "research_area": "",
                             "source_url": u, "detail_url": "",
                             "source_type": p.get("source_type", "school"),
                             "extract_mode": "tokens", "accessed_date": "2026-12-20"})
    return rows


def mode_table(p, school):
    """表格名单：cfg: urls, headers(表头包含即可), name_col, title_col, dept_col, unit"""
    rows = []
    for u in p["urls"]:
        t = fetch(u, p.get("referer"))
        soup = BeautifulSoup(t, "html.parser")
        for tb in soup.find_all("table"):
            head = [re.sub(r"\s+", "", c.get_text(" ", strip=True))
                    for c in tb.find_all("tr")[0].find_all(["th", "td"])] if tb.find_all("tr") else []
            if not head or not all(any(h in x for x in head) for h in p["headers"]):
                continue
            idx = {}
            for key, want in (("name", p["name_col"]), ("title", p.get("title_col")),
                              ("dept", p.get("dept_col"))):
                if not want:
                    continue
                for i, x in enumerate(head):
                    if want in x:
                        idx[key] = i
                        break
            for tr in tb.find_all("tr")[1:]:
                cells = [c.get_text(" ", strip=True) for c in tr.find_all(["td", "th"])]
                if len(cells) <= idx.get("name", 0):
                    continue
                name = clean_name(cells[idx["name"]])
                if not name:
                    continue
                rows.append({"name": name, "institution": school, "unit": p["unit"],
                             "department": cells[idx["dept"]] if "dept" in idx and idx["dept"] < len(cells) else "",
                             "title": cells[idx["title"]] if "title" in idx and idx["title"] < len(cells) else "",
                             "role": p.get("role", ""), "is_graduate_supervisor": p.get("grad", ""),
                             "research_area": "", "source_url": u, "detail_url": "",
                             "source_type": p.get("source_type", "school"),
                             "extract_mode": "table", "accessed_date": "2026-12-20"})
    return rows


def mode_table_tail(p, school):
    """rowspan/colspan 表格：按行尾定位姓名、职称、科室（姓名恒在倒数第 3 列）。

    锦医博导表、辽中医附院出诊表都是首列合并单元格，普通按表头找列会错位。
    cfg: urls, unit, min_cells, title_offset, dept_offset
    """
    rows = []
    for u in p["urls"]:
        t = fetch(u, p.get("referer"))
        soup = BeautifulSoup(t, "html.parser")
        for tb in soup.find_all("table"):
            trs = tb.find_all("tr")
            if len(trs) < 2:
                continue
            carry = ""
            for tr in trs[1:]:
                cells = [re.sub(r"\s+", " ", c.get_text(" ", strip=True)) for c in tr.find_all(["td", "th"])]
                if len(cells) < p.get("min_cells", 3):
                    continue
                name = clean_name(cells[-3])
                if not name:
                    continue
                title = ""
                toff = p.get("title_offset", -2)
                if toff and abs(toff) <= len(cells):
                    title = cells[toff]
                dept = ""
                off = p.get("dept_offset")
                if off and abs(off) <= len(cells) and cells[off]:
                    dept = cells[off]
                elif p.get("carry_dept") and carry:
                    dept = carry
                if dept:
                    carry = dept
                rows.append({"name": name, "institution": school, "unit": p["unit"],
                             "department": re.sub(r"\s+", "", dept), "title": title,
                             "role": p.get("role", ""), "is_graduate_supervisor": p.get("grad", ""),
                             "research_area": "", "source_url": u, "detail_url": "",
                             "source_type": p.get("source_type", "school"),
                             "extract_mode": "table_tail", "accessed_date": "2026-12-20"})
    return rows


def mode_docx(p, school):
    """docx 附件名单：cfg: url, unit, col(姓名所在列序号), grade"""
    b = None
    try:
        b = requests.get(p["url"], headers=UA, timeout=60, verify=False).content
    except Exception:
        b = legacy_bytes(p["url"], p.get("referer"))
    rows = []
    with zipfile.ZipFile(_bytes_io(b)) as z:
        xml = z.read("word/document.xml").decode("utf-8", "ignore")
    # 每个 <w:p> 是一行；<w:t> 拼接为单元格文本，按 <w:tc> 切列
    for para in re.findall(r"<w:p[ >].*?</w:p>", xml, re.S):
        cells = [re.sub(r"<[^>]+>", "", c) for c in re.findall(r"<w:tc>.*?</w:tc>", para, re.S)]
        line = re.sub(r"<[^>]+>", "", para)
        if cells:
            cand = cells[p.get("col", 1)] if len(cells) > p.get("col", 1) else ""
        else:
            cand = line
        name = clean_name(cand)
        if not name:
            continue
        rows.append({"name": name, "institution": school, "unit": p["unit"], "department": "",
                     "title": "", "role": p.get("grade", ""), "is_graduate_supervisor": p.get("grad", ""),
                     "research_area": "", "source_url": p["url"], "detail_url": "",
                     "source_type": p.get("source_type", "gradschool"),
                     "extract_mode": "docx", "accessed_date": "2026-12-20"})
    return rows


def _bytes_io(b):
    import io
    return io.BytesIO(b)


MODES = {"api_surname": mode_api_surname, "content_anchors": mode_content_anchors,
         "tokens": mode_tokens, "table": mode_table, "table_tail": mode_table_tail,
         "docx": mode_docx}


def main():
    school = sys.argv[1]
    cfg = json.load(open(os.path.join(ROOT, ".work", "b10", school + ".json"), encoding="utf-8"))
    seen, rows, log = set(), [], []
    for p in cfg["pages"]:
        try:
            items = MODES[p["mode"]](p, school)
            log.append({"mode": p["mode"], "url": (p.get("url") or p.get("urls") or p.get("api")),
                        "hits": len(items)})
        except Exception as e:
            log.append({"mode": p["mode"], "url": (p.get("url") or p.get("urls") or p.get("api")),
                        "err": f"{type(e).__name__}: {str(e)[:80]}"})
            continue
        for it in items:
            key = (it["name"], it["unit"])
            if key in seen:
                continue
            seen.add(key)
            rows.append(it)
    out = os.path.join(ROOT, "roster", f"roster_{school}_deep.jsonl")
    with open(out, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"{school}: {len(rows)} 条 -> {out}")
    for l in log:
        print(" ", l)


if __name__ == "__main__":
    main()
