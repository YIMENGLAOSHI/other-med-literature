"""b08 专用名册采集：处理「导师风采按学科平铺姓名」「师资队伍用职务+姓名做标题」两类页面。

用法：python scripts/harvest_b08.py <学校名>
配置：.work/b08/<学校名>.json
  {"pages": [{"url": "...", "unit": "...", "mode": "tokens|titles|links",
              "source_type": "school|gradschool|hospital", "role": "...",
              "href_include": "可选正则", "next": "可选下一页绝对地址"}]}
输出：roster/roster_<学校名>_deep.jsonl（按 name|unit 去重）
"""
import json
import os
import re
import sys

import requests
from bs4 import BeautifulSoup

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120.0 Safari/537.36"}
STOP = set("""首页 上一页 下一页 尾页 更多 详情 学院 学院概况 学院简介 现任领导 机构设置 历任领导
新闻公告 新闻动态 通知公告 师资队伍 专任教师 管理人员 辅导员 实验教师 学科建设 学科简介 学科方向
学科队伍 社会服务 教育教学 本科生教育 研究生教育 教学成果 审核评估 科学研究 科研概况 科研平台
科研成果 学术交流 党工团学 党建工作 工会工作 团委工作 学生工作 下载专区 招生管理 导师风采 培养教育
学位管理 当前位置 版权所有 联系电话 邮箱 学院地址 校外导师 教授 副教授 讲师 主任医师 副主任医师
医学 护理 药学 公共卫生 基础 临床 口腔 检验 影像 康复 中医 招生 培养 学位 学籍 学生管理
学院首页 官网首页 网站首页 医学技术学院 上一页 下一页 到第 页 确定 快速链接 教务处 招生处
地址 招生电话 备案 公网安备 版权所有 首页 学院概况 教育教学 教学研究 教学工作 工作动态
党团建设 人才培养 师资队伍 口腔医学技术专业学科带头人 医学影像技术专业学科带头人
环境与健康 疾病预防控制 卫生政策与卫生事业管理 校外导师 专家导航 上页 下页 北疆就业网
联系我们 研究生学院 学院介绍 学位点建设 招生工作 招生简章 重要通知 同等学力 教改项目
培养工作 学位工作 导师管理 优秀论文 信息公开 规章制度 质量报告 下载专栏 教学培养
学校主页 学院新闻 公告通知 研究生平台 校园风景 校园风光 学校首页""".split())
NAME = re.compile(r"^[\u4e00-\u9fa5]{2,8}$")
TITLE_RX = re.compile(r"(?:院长|书记|主任|带头人|负责人|教师|教授|副教授|技师|讲师)([\u4e00-\u9fa5]{2,3})$")


def fetch(u):
    r = requests.get(u, headers=UA, timeout=30, verify=False)
    for enc in ("utf-8", "gbk"):
        try:
            return r.content.decode(enc)
        except Exception:
            continue
    return r.content.decode("utf-8", errors="ignore")


def extract(page):
    html = fetch(page["url"])
    soup = BeautifulSoup(html, "html.parser")
    out = []
    mode = page.get("mode", "tokens")
    if mode == "tokens":
        text = soup.get_text(" ", strip=True)
        # 只取正文：从最后一次出现栏目名之后开始，避开顶部导航
        for mark in ("导师风采", "师资队伍", "师资概况"):
            i = text.rfind(mark)
            if i > 0:
                text = text[i + len(mark):]
                break
        for tok in re.split(r"\s+", text):
            tok = tok.strip()
            if NAME.match(tok) and tok not in STOP:
                out.append((tok, page.get("dept", ""), page["url"]))
    elif mode == "titles":
        for a in soup.find_all("a", href=True):
            t = re.sub(r"\s+", "", a.get_text())
            m = TITLE_RX.search(t)
            if m and m.group(1) not in STOP:
                out.append((m.group(1), page.get("dept", ""), a["href"]))
    elif mode == "links":
        inc = re.compile(page["href_include"]) if page.get("href_include") else None
        for a in soup.find_all("a", href=True):
            t = re.sub(r"\s+", "", a.get_text())
            if inc and not inc.search(a["href"]):
                continue
            if NAME.match(t) and t not in STOP:
                out.append((t, page.get("dept", ""), a["href"]))
    elif mode == "doctorcard":
        inc = re.compile(page["href_include"]) if page.get("href_include") else None
        for a in soup.find_all("a", href=True):
            if inc and not inc.search(a["href"]):
                continue
            raw = a.get_text("\n", strip=True)
            lines = [x.strip() for x in raw.split("\n") if x.strip()]
            if not lines:
                continue
            name = lines[0]
            dept = next((x.split("：", 1)[1] for x in lines if x.startswith("科室：")), "")
            title = next((x.split("：", 1)[1] for x in lines if x.startswith("职称：")), "")
            if NAME.match(name) and name not in STOP:
                out.append((name, dept or page.get("dept", ""), a["href"], title))
    return out


def main():
    school = sys.argv[1]
    cfg = json.load(open(os.path.join(ROOT, ".work", "b08", school + ".json"), encoding="utf-8"))
    seen, rows, log = set(), [], []
    for page in cfg["pages"]:
        if page.get("page_template"):
            urls = [page["page_template"].format(i=i) for i in range(1, page.get("pages_max", 1) + 1)]
        else:
            urls = [page["url"]] + ([page["next"]] if page.get("next") else [])
        for u in urls:
            page2 = dict(page)
            page2["url"] = u
            try:
                items = extract(page2)
                log.append({"url": u, "hits": len(items)})
            except Exception as e:
                log.append({"url": u, "err": type(e).__name__})
                break
            if not items:
                break
            for it in items:
                name, dept, href = it[0], it[1], it[2]
                title = it[3] if len(it) > 3 else ""
                key = (name, page["unit"])
                if key in seen:
                    continue
                seen.add(key)
                rows.append({"name": name, "institution": school, "unit": page["unit"],
                             "department": dept, "title": title, "role": page.get("role", ""),
                             "is_graduate_supervisor": page.get("grad", ""), "research_area": "",
                             "source_url": u, "detail_url": href,
                             "source_type": page["source_type"], "extract_mode": page["mode"],
                             "accessed_date": "2026-12-20"})
    out = os.path.join(ROOT, "roster", f"roster_{school}_deep.jsonl")
    with open(out, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"{school}: {len(rows)} 条 -> {out}")
    for l in log:
        print(" ", l)


if __name__ == "__main__":
    main()
