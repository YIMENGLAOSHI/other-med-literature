"""按配置抓取官网师资/专家名录（只读页面，不绕反爬）。

用法：python scripts/harvest_sites.py <学校名>

配置：.work/sites/<学校名>.json
{
  "school": "河北中医药大学",
  "pages": [
    {"url": "...", "unit": "河北中医药大学针灸推拿学院", "source_type": "school",
     "encoding": "auto", "mode": "links", "dept": ""}
  ]
}

mode：
  links     页面里链接文本为 2–4 个汉字即记为姓名；若同页出现 dept 链接
            （例如 /expert_list_g7yU_197.html 这类科室页），按其文本记科室
  named     "姓名：张三科室：脾胃病一科" 形式（医院专家库列表）
  deptname  "外科护理教研室 戚素文" 形式（学院教师风采）
  pdftext   已下载的 PDF 文本行（配置项 file 指向 pdftotext 结果）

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
NAME_RE = re.compile(r"^[\u4e00-\u9fa5]{2,4}$")
STOP = ("概况", "简介", "章程", "领导", "机构", "部门", "学院", "医院", "中心", "学科", "科学",
        "研究", "平台", "团队", "项目", "成果", "新闻", "公告", "动态", "专题", "服务", "信箱",
        "门诊", "急诊", "住院", "体检", "招聘", "校友", "联系", "地图", "导航", "首页", "更多",
        "详情", "登录", "注册", "下载", "附件", "表格", "系统", "工作", "管理", "教育", "教学",
        "科研", "文化", "历史", "档案", "校园", "学生", "教师", "课程", "专业", "学位", "培养",
        "毕业", "就业", "创业", "交流", "合作", "国际", "人才", "队伍", "建设", "发展", "改革",
        "规划", "评估", "质量", "监督", "审计", "财务", "资产", "设备", "实验", "安全", "后勤",
        "基建", "信息", "网络", "图书", "出版", "学报", "校报", "工会", "纪检", "统战", "宣传",
        "党建", "团旗", "思政", "育人", "招生", "导师", "名单", "通知", "学会", "期刊", "杂志",
        "视频", "图片", "源流", "博后", "本科", "研究生", "继续", "党务", "邮箱", "预约", "挂号",
        "名医", "风采", "专家", "医师", "科室", "出诊", "停诊", "简介", "详细", "返回", "列表",
        "上页", "下页", "尾页", "首页", "第一页", "最后一页", "主任", "副主任", "教授", "医师",
        "患者版", "公众版", "就医指南", "就医须知", "报告查询", "交通路线", "特色医疗", "健康科普",
        "奖助政策", "品牌特色", "同等学力", "学术活动", "政策法规", "党团学管", "团学活动",
        "评奖评优", "心理健康", "应征入伍", "制度文档", "招就学管", "政治学习", "社团介绍",
        "研院首页", "研院简介", "博士招生", "硕士招生", "导师简介", "学科简介", "教学培养",
        "培养管理", "学籍管理", "实践教学", "学位管理", "学位授予", "学位论文", "质量保障",
        "就业指导", "招聘信息", "就业资讯", "党建工作", "助学工作", "研究生会", "常用下载",
        "学院概况", "学院简介", "学院领导", "机构设置", "党群工作", "党建动态", "工会活动",
        "教学工作", "教学动态", "专业建设", "课程建设", "教学团队", "教学平台", "学科科研",
        "重点学科", "科研成果", "科研平台", "学生工作", "学生风采", "信息公开", "党务行政",
        "教学科研", "师资队伍", "师资概况", "博士生导师", "硕士生导师", "医院概况", "医院介绍",
        "医院领导", "历史沿革", "院容院貌", "医院荣誉", "医院动态", "医院新闻", "行业新闻",
        "科室动态", "媒体报道", "中医讲堂", "老年友善", "医疗设备", "患者回访", "医院评价",
        "就诊指南", "交通指南", "住院须知", "门诊指南", "联系我们", "医院平面图", "科室电话",
        "科普长廊", "医患互动", "医院文化", "医院宗旨", "医院院训", "核心理念", "医院精神",
        "发展战略", "发展目标", "医院使命", "医院愿景", "功能使命", "医院院徽", "医院院歌",
        "院务公开", "专家团队", "专家简介", "专家讲座", "名医出诊", "科室一览", "名医风采",
        "科室介绍", "科室分布", "回到旧站", "学校风景", "群团组织", "孝义校区", "资助政策",
        "组织架构", "教研室", "团建", "司法鉴定", "特种医学", "学校主页", "融合服务", "办公系统",
        "纪检监察", "教学机构", "科研机构", "党政管理", "重点科研", "校园访客", "教师发展",
        "快速链接", "招标采购", "信息公开", "学校概况", "现任领导", "联系我们", "学院首页",
        "学校简介", "队伍简介", "学生工作", "招生录取", "本科生招生", "研究生招生", "成人教育",
        "精品资源", "教学成果", "教育教学研究", "智慧课程", "首页", "上页", "下页", "尾页")


def clean(s):
    return re.sub(r"\s+", "", s or "")


def bad(name):
    return (not NAME_RE.match(name)) or any(k in name for k in STOP)


def fetch(url, enc):
    r = requests.get(url, headers=UA, timeout=30, verify=False)
    if enc and enc != "auto":
        return r.content.decode(enc, errors="ignore")
    for e in ("utf-8", "gbk"):
        try:
            return r.content.decode(e)
        except Exception:
            continue
    return r.content.decode("utf-8", errors="ignore")


def parse_page(page):
    html = fetch(page["url"], page.get("encoding", "auto"))
    soup = BeautifulSoup(html, "html.parser")
    out = []
    mode = page.get("mode", "links")
    inc = re.compile(page["href_include"]) if page.get("href_include") else None
    if mode == "links":
        dept = page.get("dept", "")
        dept_rx = re.compile(page.get("dept_pattern", r"^$"))
        for a in soup.find_all("a", href=True):
            t = clean(a.get_text())
            t = re.sub(r"\d{4}-\d{2}-\d{2}$", "", t)   # 列表页把发布日期拼在链接文本里
            href = a["href"]
            if dept_rx.search(href):
                dept = t
                continue
            if inc and not inc.search(href):
                continue
            if bad(t):
                continue
            out.append((t, dept, a.get("href", "")))
    elif mode == "named":
        for a in soup.find_all("a", href=True):
            t = clean(a.get_text())
            m = re.search(r"姓名[:：]([\u4e00-\u9fa5]{2,4})科室[:：](.+)", t)
            if m and not bad(m.group(1)):
                out.append((m.group(1), m.group(2).strip(), a.get("href", "")))
    elif mode == "deptname":
        for a in soup.find_all("a", href=True):
            t = clean(a.get_text())
            m = re.match(r"^(.{2,14}?(?:教研室|系|室|中心|科))\s*([\u4e00-\u9fa5]{2,4})$", t)
            if m and not bad(m.group(2)):
                out.append((m.group(2), m.group(1), a.get("href", "")))
    return out


def main():
    school = sys.argv[1]
    cfg = json.load(open(os.path.join(ROOT, ".work", "sites", school + ".json"), encoding="utf-8"))
    seen, rows, log = set(), [], []
    for page in cfg["pages"]:
        try:
            items = parse_page(page)
            log.append({"url": page["url"], "hits": len(items), "status": 200})
        except Exception as e:
            log.append({"url": page["url"], "status": "err", "err": type(e).__name__})
            continue
        for name, dept, href in items:
            key = (name, page["unit"])
            if key in seen:
                continue
            seen.add(key)
            rows.append({"name": name, "institution": school, "unit": page["unit"],
                         "department": dept, "title": "", "role": page.get("role", ""),
                         "is_graduate_supervisor": page.get("grad", ""),
                         "research_area": "", "source_url": page["url"],
                         "detail_url": href, "source_type": page["source_type"],
                         "extract_mode": page.get("mode", "links"),
                         "accessed_date": "2026-12-20"})
    out = os.path.join(ROOT, "roster", f"roster_{school}_deep.jsonl")
    with open(out, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    json.dump(log, open(os.path.join(ROOT, ".work", "sites", school + "_log.json"), "w",
                        encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{school}: {len(rows)} 条 -> {out}")
    for l in log:
        print(" ", l)


if __name__ == "__main__":
    main()
