"""三层画像：按 单位 → 科室 → 教师 聚合 455 篇批判结果。

所有数字均可由 critiques/<pid>/verdict.md + metadata/papers_*.jsonl 复算。
评级抽取、问题分类、样本不足阈值的规则见 profile/README.md（与本脚本一一对应）。

用法：python3 profile/build_profile.py
输出：profile/unit_summary.csv、department_summary.csv、teacher_summary.csv、
      paper_level.csv、profile_report.md
"""
import csv
import glob
import json
import os
import re
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "profile")
CRIT = os.path.join(ROOT, "critiques")
META = os.path.join(ROOT, "metadata")

# 评级词表：按长度降序匹配，避免「中偏低」被「中」抢先命中
RATING_TOKENS = ["中偏高", "中偏低", "中低", "可信", "有限", "高", "中", "低", "存疑"]
RATING_NORM = {
    "高": "高", "可信": "高",
    "中偏高": "中偏高",
    "中": "中", "有限": "中",
    "中偏低": "中偏低", "中低": "中偏低",
    "低": "低", "存疑": "低",
}
LEVELS = ["高", "中偏高", "中", "中偏低", "低", "未识别"]

# 评级声明行：行首（允许 #、-、>、* 等前缀）即为「评级」「可信度」「可信度评级」等，
# 用来排除「削弱了表格的可信度」这类正文里的普通提及。
RATING_LINE = re.compile(
    r"^[\s#>*-]*(可信度评级|可信度与判断|评级与判断|评级与证据|总体可信度|可信度|评级)")

# 问题类型：从 verdict 中「三条最要害的问题」的加粗小标题判定。
# 只对照小标题（而不是全文）做命中，避免通用词（模型/对照/数据）把每篇都归到同一类。
# 每篇取三个小标题的多数票；小标题命中为空时记「未分类」。
PROBLEM_RULES = [
    ("统计与推断", ["统计", "检验", "多重", "FDR", "假阳性", "置信", "样本量", "效能",
                  "功效", "P 值", "P值", "p 值", "显著性", "伪重复", "校正", "偏倚", "推断"]),
    ("结论边界", ["结论", "边界", "超出", "过满", "越界", "外推", "过度", "夸大",
                "滑动", "措辞", "强度", "层级", "不足以", "不能支撑"]),
    ("可复现与数据", ["复现", "代码", "原始数据", "参数", "版本", "质控", "批次", "公开",
                   "补充", "原图", "编号", "可得", "数据"]),
    ("写作与引用", ["引用", "图注", "术语", "拼写", "表述", "语病", "校样", "语法",
                "笔误", "写作", "图表", "摘要"]),
    ("伦理与利益", ["伦理", "利益", "知情", "批件", "审批", "福利"]),
    ("设计与因果", ["设计", "对照", "随机", "盲法", "回补", "混杂", "因果", "模型", "纳入",
                "分组", "剂量", "时点", "体内", "干预", "样本", "终点", "细胞系", "动物",
                "病例", "队列", "实验"]),
]
PROBLEM_ORDER = [p for p, _ in PROBLEM_RULES]
PROBLEM_TYPES = PROBLEM_ORDER + ["未分类"]

SAMPLE_THIN = 3   # n < 3 极薄
SAMPLE_WEAK = 5   # 3 <= n < 5 偏薄


def _first_token(seg):
    """在片段中按位置取最早的评级词；同位取更长者（避免「中偏低」被「中」截断）。"""
    best_tok, best_pos = "", None
    for tok in RATING_TOKENS:
        pos = seg.find(tok)
        if pos < 0:
            continue
        if best_pos is None or pos < best_pos or (pos == best_pos and len(tok) > len(best_tok)):
            best_tok, best_pos = tok, pos
    return best_tok


def _rating_segment(s):
    """截取评级关键词之后的片段，并把关键词本身剥掉。

    只做 s[idx:] 不够：「可信度」三字里含「可信」，片段起点若正好是「可信度评级：中偏低」，
    按位置取词会先命中「可信」而把每篇判成「高」。这里按关键词长度前移，剩下的才是评级值。
    """
    s = s.replace("*", "")
    idx = max(s.rfind("评级"), s.rfind("可信度"))
    if idx < 0:
        return ""
    rest = s[idx:]
    for k in ("可信度评级", "可信度", "评级"):
        if rest.startswith(k):
            return rest[len(k):]
    return rest


def parse_rating(text):
    """从 verdict 中抽评级。返回 (原始词, 归一档位)。

    规则：
    1. 逐行找含「评级」或「可信度」的行；
    2. 只保留该行**最后一次**出现「评级」/「可信度」之后的片段——评级词紧跟在这个词后面；
    3. 在该片段里按**出现位置**取最早的档位词（同位取更长者）。

    第 2、3 条是为避免两个已踩过的坑：
    - 「可信度」三字里含「可信」，若按词表顺序匹配会把每篇都判成「可信/高」；
    - 评级行后面常接「如需引用，只能这样写：……高脂喂养……」这类长引文，
      若在整个行尾文本里按词表顺序找，会把引文里的「高脂」「高糖」误当评级。
    行内取不到时，回退到下一非空行（应对「**可信度评级与判断**」标题单独成行、
    评级值在下一行的情况）。
    """
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if not RATING_LINE.match(line):
            continue
        seg = _rating_segment(line)
        if seg:
            tok = _first_token(seg)
            if tok:
                return tok, RATING_NORM[tok]
        for nxt in lines[i + 1:i + 3]:
            if not nxt.strip():
                continue
            # 评级值单独成行时也要先剥掉「可信度评级：」这类前缀，否则「可信」会被判成「高」
            seg = _rating_segment(nxt) or nxt.replace("*", "")
            tok = _first_token(seg)
            if tok:
                return tok, RATING_NORM[tok]
            break
    return "", "未识别"


def parse_problems(text):
    """从「三条最要害的问题」的加粗小标题判定主问题类型。

    返回 (主类型, 各类票数, 小标题列表)。小标题用 `1. **标题**` 形式匹配；
    每条标题按关键词命中数取最高类别，并列时按 PROBLEM_ORDER 定序。
    无小标题或全部未命中时，主类型记为「未分类」。
    """
    titles = re.findall(r"^\s*\d+[\.、]\s*\*\*(.{2,60}?)\*\*", text, re.M)
    votes = Counter()
    for ti in titles:
        score = {name: sum(ti.count(k) for k in kws) for name, kws in PROBLEM_RULES}
        m = max(score.values())
        if m == 0:
            continue
        for name in PROBLEM_ORDER:
            if score[name] == m:
                votes[name] += 1
                break
    main = votes.most_common(1)[0][0] if votes else "未分类"
    return main, votes, titles


def count_unverifiable(text):
    """数「无法核实」小节下的条目数（以 - 或 * 开头的行）。"""
    m = re.search(r"##\s*无法核实(.*?)(?:\n##|\Z)", text, re.S)
    if not m:
        return 0
    return len(re.findall(r"^\s*[-*]\s+", m.group(1), re.M))


def dept_kind(dept):
    if not dept:
        return "未标注"
    if re.fullmatch(r"\d{4,6}[A-Z]?\d?", dept):
        return "学科代码"
    return "名称"


def load_meta():
    meta = {}
    for fp in sorted(glob.glob(os.path.join(META, "papers_*.jsonl"))):
        for line in open(fp, encoding="utf-8"):
            if not line.strip():
                continue
            d = json.loads(line)
            meta[str(d["pid"])] = d
    return meta


def source_of(pid):
    """证据充分度：fulltext / abstract。取批判时保存的正文头部标记。"""
    tf = os.path.join(CRIT, "_texts", f"{pid}.txt")
    if not os.path.exists(tf):
        return "unknown"
    head = open(tf, encoding="utf-8").read(400)
    return "abstract" if re.search(r"SOURCE:\s*abstract", head) else "fulltext"


def sample_flag(n):
    if n < SAMPLE_THIN:
        return "极薄（仅计数，不作倾向判断）"
    if n < SAMPLE_WEAK:
        return "偏薄（仅计数，不比较排序）"
    return ""


def agg(rows):
    n = len(rows)
    dist = Counter(r["rating"] for r in rows)
    ft = sum(1 for r in rows if r["source"] == "fulltext")
    dept_attr = sum(1 for r in rows if r["attribution"] == "department")
    prob = Counter(r["problem"] for r in rows)
    top = prob.most_common(2)
    d = {
        "篇数": n,
        "全文级篇数": ft,
        "全文级占比": f"{ft / n * 100:.1f}%" if n else "",
        "科室级可归属篇数": dept_attr,
        "仅院系/医院级篇数": n - dept_attr,
        "可信度核实条数均值": f"{sum(r['unverifiable'] for r in rows) / n:.1f}" if n else "",
    }
    for lv in LEVELS:
        d[lv] = dist.get(lv, 0)
    for name in PROBLEM_TYPES:
        c = prob.get(name, 0)
        d[f"问题·{name}"] = c
        d[f"问题·{name}·占比"] = f"{c / n * 100:.1f}%" if n else ""
    d["主要问题1"] = top[0][0] if top else ""
    d["主要问题1占比"] = f"{top[0][1] / n * 100:.1f}%" if top and n else ""
    d["主要问题2"] = top[1][0] if len(top) > 1 else ""
    d["主要问题2占比"] = f"{top[1][1] / n * 100:.1f}%" if len(top) > 1 and n else ""
    d["样本标记"] = sample_flag(n)
    return d


def write_csv(path, fields, rows):
    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in fields})


def main():
    os.makedirs(OUT, exist_ok=True)
    meta = load_meta()
    pids = sorted(d for d in os.listdir(CRIT)
                  if os.path.isdir(os.path.join(CRIT, d)) and not d.startswith("_"))
    rows, raw_rating = [], Counter()
    for pid in pids:
        p = meta.get(pid, {})
        text = open(os.path.join(CRIT, pid, "verdict.md"), encoding="utf-8").read()
        rawword, rating = parse_rating(text)
        raw_rating[rawword or "（无评级行）"] += 1
        cats, votes, titles = parse_problems(text)
        main = cats
        rows.append({
            "pid": pid,
            "单位": p.get("institution", ""),
            "科室": p.get("department", ""),
            "科室标注类型": dept_kind(p.get("department", "")),
            "教师": p.get("name", ""),
            "评级原始词": rawword,
            "rating": rating,
            "source": source_of(pid),
            "attribution": p.get("attribution_level", ""),
            "problem": main,
            "问题类型": "、".join(f"{k}{v}" for k, v in votes.most_common()),
            "问题小标题": " ｜ ".join(titles[:3]),
            "unverifiable": count_unverifiable(text),
            "title": p.get("title", ""),
            "journal": p.get("journal", ""),
            "cites": p.get("cites", ""),
            "doi": p.get("doi", ""),
        })

    # 篇级明细
    paper_fields = ["pid", "单位", "科室", "科室标注类型", "教师", "评级原始词", "rating",
                    "source", "attribution", "problem", "问题类型", "问题小标题", "unverifiable",
                    "journal", "cites", "doi", "title"]
    write_csv(os.path.join(OUT, "paper_level.csv"), paper_fields, rows)

    base = ["篇数", "全文级篇数", "全文级占比", "科室级可归属篇数", "仅院系/医院级篇数",
            "高", "中偏高", "中", "中偏低", "低", "未识别"]
    for name in PROBLEM_TYPES:
        base += [f"问题·{name}", f"问题·{name}·占比"]
    base += ["主要问题1", "主要问题1占比", "主要问题2", "主要问题2占比",
             "可信度核实条数均值", "样本标记"]

    # 一级：单位
    units = defaultdict(list)
    for r in rows:
        units[r["单位"]].append(r)
    unit_rows = []
    for u, rs in sorted(units.items(), key=lambda kv: -len(kv[1])):
        d = agg(rs)
        d["单位"] = u
        d["科室数"] = len({x["科室"] for x in rs})
        d["教师数"] = len({x["教师"] for x in rs})
        unit_rows.append(d)
    write_csv(os.path.join(OUT, "unit_summary.csv"),
              ["单位", "科室数", "教师数"] + base, unit_rows)

    # 二级：科室
    depts = defaultdict(list)
    for r in rows:
        depts[(r["单位"], r["科室"])].append(r)
    dept_rows = []
    for (u, dp), rs in sorted(depts.items(), key=lambda kv: (kv[0][0], -len(kv[1]), kv[0][1])):
        d = agg(rs)
        d["单位"] = u
        d["科室"] = dp if dp else "（未标注）"
        d["科室标注类型"] = rs[0]["科室标注类型"]
        d["教师数"] = len({x["教师"] for x in rs})
        dept_rows.append(d)
    write_csv(os.path.join(OUT, "department_summary.csv"),
              ["单位", "科室", "科室标注类型", "教师数"] + base, dept_rows)

    # 三级：教师
    teachers = defaultdict(list)
    for r in rows:
        teachers[(r["单位"], r["科室"], r["教师"])].append(r)
    t_rows = []
    for (u, dp, t), rs in sorted(teachers.items(),
                                 key=lambda kv: (kv[0][0], kv[0][1], -len(kv[1]), kv[0][2])):
        d = agg(rs)
        d.update({"单位": u, "科室": dp if dp else "（未标注）", "教师": t})
        t_rows.append(d)
    write_csv(os.path.join(OUT, "teacher_summary.csv"),
              ["单位", "科室", "教师"] + base, t_rows)

    # 汇总报告
    total = len(rows)
    overall = agg(rows)
    thin = [d for d in dept_rows if d["样本标记"]]
    thin_t = [d for d in t_rows if d["样本标记"]]
    lines = []
    A = lines.append
    A("# 三层画像：单位 → 科室 → 教师（基于 455 篇批判结果）")
    A("")
    A("口径与判定规则见 [README.md](README.md)。本文件由 `build_profile.py` 生成，数字可直接复算。")
    A("")
    A("## 一、总量")
    A("")
    A(f"- 纳入画像的批判篇目：**{total}**（北医、中山医、河北医科三校已批判全集）")
    A(f"- 单位：**{len(unit_rows)}**；科室（含未标注）：**{len(dept_rows)}**；教师（署名统计）：**{len(t_rows)}**")
    A(f"- 全文级批判：{overall['全文级篇数']} 篇（{overall['全文级占比']}）")
    A(f"- 科室级可归属 {overall['科室级可归属篇数']} 篇，仅能到院系/医院级 {overall['仅院系/医院级篇数']} 篇")
    A("")
    A("评级分布（原始词 → 归一档位）：")
    A("")
    A("| 归一档位 | 篇数 |")
    A("|---|---|")
    for lv in LEVELS:
        A(f"| {lv} | {overall[lv]} |")
    A("")
    A("原始评级词计数：" + "，".join(f"{k} {v}" for k, v in raw_rating.most_common()))
    A("")
    A("主问题类型分布（取「三条最要害的问题」三个小标题的多数票；未命中记「未分类」）：")
    A("")
    A("| 主问题类型 | 篇数 | 占比 |")
    A("|---|---|---|")
    for name in PROBLEM_TYPES:
        A(f"| {name} | {overall[f'问题·{name}']} | {overall[f'问题·{name}·占比']} |")
    A("")
    A("## 二、单位层")
    A("")
    A("| 单位 | 篇数 | 科室数 | 教师数 | 高 | 中偏高 | 中 | 中偏低 | 低 | 未识别 | 全文级占比 | 仅院系/医院级 | 主要问题1 | 主要问题2 |")
    A("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for d in unit_rows:
        A(f"| {d['单位']} | {d['篇数']} | {d['科室数']} | {d['教师数']} | {d['高']} | {d['中偏高']} | "
          f"{d['中']} | {d['中偏低']} | {d['低']} | {d['未识别']} | {d['全文级占比']} | "
          f"{d['仅院系/医院级篇数']} | {d['主要问题1']}({d['主要问题1占比']}) | {d['主要问题2']}({d['主要问题2占比']}) |")
    A("")
    A("## 三、科室层")
    A("")
    A("| 单位 | 科室 | 标注类型 | 篇数 | 教师数 | 高 | 中偏高 | 中 | 中偏低 | 低 | 未识别 | 全文级占比 | 仅院系/医院级 | 主要问题1 | 样本标记 |")
    A("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for d in dept_rows:
        A(f"| {d['单位']} | {d['科室']} | {d['科室标注类型']} | {d['篇数']} | {d['教师数']} | {d['高']} | "
          f"{d['中偏高']} | {d['中']} | {d['中偏低']} | {d['低']} | {d['未识别']} | {d['全文级占比']} | "
          f"{d['仅院系/医院级篇数']} | {d['主要问题1']}({d['主要问题1占比']}) | {d['样本标记']} |")
    A("")
    A("## 四、教师层（署名文本产出统计，不作个人学术水平评价）")
    A("")
    A("| 单位 | 科室 | 教师 | 篇数 | 高 | 中偏高 | 中 | 中偏低 | 低 | 未识别 | 全文级占比 | 主要问题1 | 样本标记 |")
    A("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for d in t_rows:
        A(f"| {d['单位']} | {d['科室']} | {d['教师']} | {d['篇数']} | {d['高']} | {d['中偏高']} | {d['中']} | "
          f"{d['中偏低']} | {d['低']} | {d['未识别']} | {d['全文级占比']} | {d['主要问题1']}({d['主要问题1占比']}) | {d['样本标记']} |")
    A("")
    A("> 教师层只统计「该署名下被批判的篇目数量与这些篇目的批判结果」，不构成对任何个人研究能力、学术水平或品格的评价。同一篇论文有多位作者时，此处仅按元数据记录的署名教师计一次，未做贡献度拆分。")
    A("")
    A("## 五、样本偏薄的科室（n < 5）")
    A("")
    A(f"科室层 n<5 共 **{len(thin)}** 个（其中 n<3 极薄 {sum(1 for d in thin if d['篇数'] < SAMPLE_THIN)} 个）；"
      f"教师层 n<5 共 **{len(thin_t)}** 个（其中 n<3 极薄 {sum(1 for d in thin_t if d['篇数'] < SAMPLE_THIN)} 个）。")
    A("")
    A("| 单位 | 科室 | 篇数 | 标记 |")
    A("|---|---|---|---|")
    for d in thin:
        A(f"| {d['单位']} | {d['科室']} | {d['篇数']} | {d['样本标记']} |")
    A("")
    A("## 六、按单位看科室覆盖")
    A("")
    for u, rs in sorted(units.items(), key=lambda kv: -len(kv[1])):
        ds = [d for d in dept_rows if d["单位"] == u]
        named = [d for d in ds if d["科室标注类型"] == "名称"]
        coded = [d for d in ds if d["科室标注类型"] == "学科代码"]
        blank = [d for d in ds if d["科室标注类型"] == "未标注"]
        A(f"- **{u}**：{len(rs)} 篇，科室键 {len(ds)} 个（真实名称 {len(named)}、学科代码 {len(coded)}、未标注 {len(blank)}）；"
          f"科室级可归属 {sum(d['科室级可归属篇数'] for d in ds)} 篇。")
    A("")
    with open(os.path.join(OUT, "profile_report.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    print(json.dumps({
        "papers": total,
        "units": len(unit_rows),
        "departments": len(dept_rows),
        "teachers": len(t_rows),
        "rating": {lv: overall[lv] for lv in LEVELS},
        "raw_rating": dict(raw_rating),
        "thin_departments": len(thin),
        "thin_teachers": len(thin_t),
    }, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
