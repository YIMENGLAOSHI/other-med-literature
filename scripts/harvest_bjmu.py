"""北京大学医学部名册采集：基础医学院各系、药学院、护理学院、口腔医学院、临床学院。

只访问公开页面，不登录、不绕验证码。每个来源在 CATALOG 中登记抽取规则，
规则只用页面自身的列表/表格结构，不做跨页猜测。

规则类型
  cards       li 文本 = 姓名 + 职称（含“课题组/简介”等后缀）
  repeat      li 文本 = 姓名 姓名 ... 简介（姓名重复一次）
  sections    学科/科室小标题切块，块内 <a> 为姓名（药学院博导/硕导、口腔导师）
  names       纯姓名列表（无职称）
  table       静态表格，按列取姓名/职称/研究方向
  para        正文段落内“姓名 + 单位职称”句式（免疫学系）
输出：JSONL，字段与 roster/roster.csv 对齐。
"""
import json
import os
import re
import sys

from bs4 import BeautifulSoup

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import clean, get  # noqa: E402

NAME = re.compile(r"^([\u4e00-\u9fa5]{2,4})")
TITLE_KW = re.compile(
    r"教授|副教授|讲师|研究员|副研究员|主任医师|副主任医师|主任药师|副主任药师"
    r"|技师|主管技师|助理研究员|博导|硕导"
)
TITLE_START = re.compile(
    r"^(?:新体制|长聘|预聘|助理教授|副教授|教授|副研究员|研究员|高级讲师|讲师"
    r"|主任医师|副主任医师|主任药师|副主任药师|主管技师|技师|助理研究员|课题组|简介|PI)"
)
SUR = set(
    "王李张刘陈杨黄赵吴周徐孙马朱胡郭何高林罗郑梁谢宋唐许韩冯邓曹彭曾肖田董袁潘于蒋蔡余杜叶程苏魏吕丁任沈姚卢姜崔钟谭陆汪范金石廖贾夏韦付方白邹孟熊秦邱江尹薛闫段雷侯龙史陶黎贺顾毛郝龚邵万钱严覃武戴莫孔向汤常温康施文牛樊葛邢安齐易乔伍庞颜倪庄聂章鲁岳翟殷詹申欧耿关兰焦俞左柳甘祝包宁尚符舒阮柯纪梅童凌毕单季裴霍涂成苗谷盛曲翁冉骆蓝路游辛靳管柴蒙鲍华喻祁蒲房滕屈饶解牟艾尤阳时穆农司卓古吉缪简车项连芦麦褚娄窦戚岑景党宫费卜冷晏席卫米柏宗瞿桂全佟应臧闵苟邬边卞姬师和仇栾隋商刁沙荣巫寇桑郎甄丛仲虞敖巩明佘池查麻苑迟邝"
)
NAV = set(
    "首页 上一页 下一页 末页 更多 返回 学系信息 科学研究 教育教学 师资队伍 教师队伍 联系我们 "
    "学校主页 学系概况 人才培养 关于我们 课程设置 招聘信息 学术报告 现任领导 学院概况 学院介绍 "
    "现任领导 历任领导 大事记 机构设置 奖励荣誉 杰出人才 创新团队 博士生导师 硕士生导师 在职教师 "
    "退休教师 党建工作 团委工作 工会工作 国际合作 通知公告 规章制度 常用下载 常用链接 客座教授 "
    "教师名单 学院主页 系所中心 两院院士 人才计划 导师介绍 个人主页 双聘教授 中文 英文 首页 招生信息 "
    "科研动态 博士后 研究生培养 学系新闻 大师专栏 版权所有 友情链接 快速链接 实验室架构 人员构成 "
    "历史回顾 学系名师 社会服务 社会活动 教学成就 教学大纲 系史概况 历届系主任 行政架构 学系领导"
    .split()
)


def fetch(url):
    r = get(url)
    if not r:
        return None, None
    raw = r.content
    m = re.search(rb'charset=["\']?\s*([\w-]+)', raw[:3000], re.I)
    enc = m.group(1).decode("ascii", "ignore").lower() if m else None
    for cand in [enc, "utf-8", "gb18030"]:
        if not cand:
            continue
        try:
            return r, raw.decode(cand)
        except Exception:
            continue
    return r, raw.decode("gb18030", "replace")


def split_name(s):
    """从“姓名+职称…”里切出姓名；按 2/3/4 字依次尝试，余下部分须以职称词开头。"""
    s = s.strip()
    for L in (2, 3, 4):
        if len(s) <= L:
            break
        if s[0] not in SUR:
            continue
        if TITLE_START.match(s[L:].lstrip(" \u3000")):
            return s[:L], s[L:].strip(" 、,，")
    return None, None


def norm_title(rest):
    t = re.split(r"课题组|简介|团队|实验室|博士|\s{2,}", rest)[0]
    t = re.split(r"\s+(?=教授|副教授|研究员|副研究员|讲师|助理教授|技师)", t)[0]
    t = t.replace("新体制", "").replace("长聘", "").replace("预聘", "")
    return t.strip(" 、,，/")[:20]


DISCIPLINES = set(
    "药物化学 化学生物学 药剂学 药理学 生药学 药物分析学 临床药学 天然药物学 分子药剂学 药事管理".split()
)


def rule_cards(soup):
    rows = []
    for li in soup.find_all("li"):
        t = clean(li.get_text(" ", strip=True))
        if not t or len(t) > 80:
            continue
        t = re.sub(r"^\d{4}-\d{2}-\d{2}\s+", "", t)
        t = re.sub(r"^([\u4e00-\u9fa5])\s+([\u4e00-\u9fa5]{1,3})(?=\s*(?:教授|研究员|副教授|副研究员|讲师))", r"\1\2", t)
        nm, rest = split_name(t)
        if nm and nm not in NAV:
            rows.append((nm, norm_title(rest)))
    return rows


def rule_repeat(soup):
    rows = []
    for li in soup.find_all("li"):
        t = clean(li.get_text(" ", strip=True))
        m = re.match(r"^([\u4e00-\u9fa5]{2,4})\s+\1", t)
        if not m:
            continue
        tail = t[m.end():]
        mt = TITLE_KW.search(tail)
        rows.append((m.group(1), mt.group(0) if mt else ""))
    return rows


def rule_sections(soup):
    """药学院：div.dWrap_title02>h3 为学科，div.dList02 内 <a> 为姓名。"""
    rows = []
    sec = ""
    for el in soup.find_all(["h3", "a"]):
        t = clean(el.get_text(strip=True))
        if not t or len(t) > 24:
            continue
        if el.name == "h3":
            if t in DISCIPLINES:
                sec = t
            continue
        if el.find_parent(class_="dList02") is None:
            continue
        if 2 <= len(t) <= 4 and t[0] in SUR and t not in NAV:
            rows.append((t, sec))
    return rows


def rule_title_cls(soup):
    """gpArticleTitle 模板：名字在 .gpArticleTitle，职称在同链接文本的剩余部分。"""
    rows = []
    for el in soup.select(".gpArticleTitle"):
        nm = clean(el.get_text(" ", strip=True)).replace(" ", "")
        if not (2 <= len(nm) <= 4) or nm[0] not in SUR or nm in NAV:
            continue
        a = el.find_parent("a")
        rest = ""
        if a:
            rest = clean(a.get_text(" ", strip=True)).replace(nm, "", 1)
        rows.append((nm, norm_title(rest)))
    return rows


def rule_pi(soup):
    """药理系科研团队：li 文本形如“导师简介 - 强力&潘燕 ... PI：强力 教授”。"""
    rows = []
    for li in soup.find_all("li"):
        t = clean(li.get_text(" ", strip=True))
        m = re.search(r"导师简介\s*-\s*([\u4e00-\u9fa5&、,，\s]{2,20})", t)
        if not m:
            continue
        for nm in re.split(r"[&、,，\s]+", m.group(1)):
            if not (2 <= len(nm) <= 4):
                continue
            mt = re.search(nm + r"\s*[，,]?\s*(教授|副教授|研究员|副研究员|讲师)", t)
            rows.append((nm, mt.group(1) if mt else ""))
    return rows


def rule_dated(soup):
    """护理学院教师名单：li 文本为“日期 姓名”。"""
    rows = []
    for li in soup.find_all("li"):
        t = clean(li.get_text(" ", strip=True))
        m = re.match(r"^\d{4}-\d{2}-\d{2}\s+([\u4e00-\u9fa5]{2,4})$", t)
        if m:
            rows.append((m.group(1), ""))
    return rows


def rule_names(soup):
    rows = []
    for a in soup.find_all("a", href=True):
        t = clean(a.get_text(strip=True))
        if 2 <= len(t) <= 4 and t[0] in SUR and t not in NAV and re.fullmatch(r"[\u4e00-\u9fa5]+", t):
            rows.append((t, ""))
    return rows


def rule_table(soup):
    rows = []
    for tr in soup.find_all("tr"):
        cells = [clean(td.get_text()) for td in tr.find_all(["td", "th"])]
        cells = [c for c in cells if c]
        if len(cells) < 2:
            continue
        for i, c in enumerate(cells[:2]):
            if re.fullmatch(r"[\u4e00-\u9fa5]{2,4}", c) and c[0] in SUR and c not in NAV:
                rows.append((c, " | ".join(cells)))
                break
    return rows


def rule_para(soup, pat=r"([\u4e00-\u9fa5]{2,4})\s+北京大学基础医学院(教授|研究员|副教授|副研究员)"):
    txt = clean(soup.get_text(" ", strip=True))
    return [(m.group(1), m.group(2)) for m in re.finditer(pat, txt)]


RULES = {
    "cards": rule_cards,
    "repeat": rule_repeat,
    "sections": rule_sections,
    "names": rule_names,
    "table": rule_table,
    "para": rule_para,
    "dated": rule_dated,
    "pi": rule_pi,
    "title_cls": rule_title_cls,
}

# (unit, department, url, rule, title_hint, notes)
CATALOG = [
    # ---- 基础医学院 各系 ----
    ("北京大学基础医学院", "生理学与病理生理学系", "https://physiology.bjmu.edu.cn/kxyj/js/index.htm", "cards", "", "教授页"),
    ("北京大学基础医学院", "生理学与病理生理学系", "https://physiology.bjmu.edu.cn/kxyj/jsxx/index.htm", "cards", "", "副教授与讲师页"),
    ("北京大学基础医学院", "病原生物学系", "http://microbiology.bjmu.edu.cn/jsdw/index.htm", "cards", "", "教师队伍"),
    ("北京大学基础医学院", "中西医结合教研室", "http://zhongxiyi.bjmu.edu.cn/xxjs/jsdw/index.htm", "cards", "", "教师队伍"),
    ("北京大学基础医学院", "生物化学与分子生物学系", "https://bcbp.bjmu.edu.cn/kxyj/kyPI/index.htm", "cards", "", "科研团队(PI)"),
    ("北京大学基础医学院", "生物化学与分子生物学系", "https://bcbp.bjmu.edu.cn/kxyj/fjsyjs/index.htm", "cards", "", "副教授与讲师"),
    ("北京大学基础医学院", "神经生物学系", "https://nri.bjmu.edu.cn/jgydw/js/index.htm", "cards", "", "教授"),
    ("北京大学基础医学院", "人体解剖与组织胚胎学系", "http://histo.bjmu.edu.cn/kxyj/kyPI/index.htm", "cards", "", "科研PI；人员构成页为图片，标 render_required"),
    ("北京大学基础医学院", "细胞生物学系", "http://medicalcellbiology.bjmu.edu.cn/kxyj/kytd/index.htm", "cards", "", "科研PI"),
    ("北京大学基础医学院", "细胞生物学系", "http://medicalcellbiology.bjmu.edu.cn/jxgz/szdw/index.htm", "cards", "", "师资队伍"),
    ("北京大学基础医学院", "心血管研究所", "http://xxgs.bjmu.edu.cn/szll/PI/index.htm", "title_cls", "", "PI"),
    ("北京大学基础医学院", "心血管研究所", "http://xxgs.bjmu.edu.cn/szll/jsdw/index.htm", "repeat", "", "教师队伍"),
    ("北京大学基础医学院", "医学遗传学系", "http://medicalgenetics.bjmu.edu.cn/szdw/js/index.htm", "cards", "", "教授"),
    ("北京大学基础医学院", "医学遗传学系", "http://medicalgenetics.bjmu.edu.cn/szdw/fjs/index.htm", "cards", "", "副教授"),
    ("北京大学基础医学院", "免疫学系", "http://immunology.bjmu.edu.cn/szdw/yjsds/index.htm", "para", "", "研究生导师"),
    ("北京大学基础医学院", "病理学系", "https://pathology.bjmu.edu.cn/jxgz/szdw/index.htm", "cards", "", "师资队伍"),
    ("北京大学基础医学院", "医学生物信息学系", "https://biomedinfo.bjmu.edu.cn/jsdw/index.htm", "names", "", "教师队伍（仅姓名，无职称）"),
    ("北京大学基础医学院", "药理学系", "https://pharmacology.bjmu.edu.cn/kxyj/kytd/index.htm", "pi", "", "科研团队（导师简介）"),
    # ---- 药学院 ----
    ("北京大学药学院", "", "https://sps.bjmu.edu.cn/szdw/bssds/index.htm", "sections", "博士生导师", "按学科分组"),
    ("北京大学药学院", "", "https://sps.bjmu.edu.cn/szdw/sssds/index.htm", "sections", "硕士生导师", "按学科分组"),
    ("北京大学药学院", "", "https://sps.bjmu.edu.cn/szdw/zzjs/index.htm", "sections", "在职教师", "在职教师页（未按学科分组，学科留空）"),
    # ---- 护理学院 ----
    ("北京大学护理学院", "", "https://nursing.bjmu.edu.cn/szdw/jsmd/index.htm", "dated", "教师", "教师名单 第1页（页面未给职称）"),
    ("北京大学护理学院", "", "https://nursing.bjmu.edu.cn/szdw/jsmd/index1.htm", "dated", "教师", "教师名单 第2页（页面未给职称）"),
]


def main():
    out = []
    for unit, dept, url, rule, hint, notes in CATALOG:
        r, txt = fetch(url)
        if not r or not txt:
            print(f"[FAIL] {unit}/{dept} {url}")
            out.append({"unit": unit, "department": dept, "url": url, "rule": rule,
                        "error": "fetch_failed", "n": 0})
            continue
        soup = BeautifulSoup(txt, "lxml")
        rows = RULES[rule](soup) or []
        seen = set()
        uniq = []
        for nm, rest in rows:
            if nm in seen:
                continue
            seen.add(nm)
            uniq.append((nm, rest))
        print(f"{unit}/{dept or '-'} [{rule}] n={len(uniq)} {url}")
        print("    " + ", ".join(f"{n}({t})" if t else n for n, t in uniq[:12]))
        for nm, rest in uniq:
            # sections 规则里 rest 是学科名，落到 department；其余规则 rest 是职称
            dept_val = rest if rule == "sections" else dept
            title_val = hint if rule == "sections" else (rest or hint)
            out.append({
                "name": nm,
                "institution": "北京大学医学部",
                "institution_en": "Peking University Health Science Center",
                "unit": unit,
                "department": dept_val,
                "title": title_val,
                "role": "faculty",
                "is_graduate_supervisor": "true" if "导师" in hint else "",
                "research_area": "",
                "source_url": url,
                "source_type": "official_university_site",
                "accessed_date": "2026-12-19",
                "notes": notes,
            })
    path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), ".work", "bjmu_roster.jsonl")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        for o in out:
            f.write(json.dumps(o, ensure_ascii=False) + "\n")
    print(f"\nTOTAL {len(out)} -> {path}")


if __name__ == "__main__":
    main()
