"""解析承德医学院研究生院三份导师简介 PDF（基础医学/生物学/护理），并入名册。

用法：python scripts/parse_cdmc_pdf.py
输入：.work/b06/cdmc/*.pdf（pdftotext -layout）
输出：追加到 roster/roster_承德医学院_deep.jsonl（按 name|unit 去重）
"""
import json
import os
import re
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, ".work", "b06", "cdmc")
OUT = os.path.join(ROOT, "roster", "roster_承德医学院_deep.jsonl")
NAME = re.compile(r"^[\u4e00-\u9fa5]{2,4}$")
BAD = {"姓名", "性别", "单位", "科室", "职称", "职务", "邮箱", "研究方向", "序号", "电话"}
TITLES = ("教授", "副教授", "研究员", "副研究员", "讲师", "主任医师", "副主任医师",
          "助理研究员", "正高级实验师", "高级实验师", "实验师", "主任药师", "副主任药师")


def pdf_lines(fp):
    return subprocess.run(["pdftotext", "-layout", fp, "-"], capture_output=True,
                          text=True).stdout.splitlines()


def unit_of(line):
    m = re.search(r"(承德医学院[\u4e00-\u9fa5]{0,10}(?:学院|处|中心|部|馆))", line)
    return m.group(1) if m else "承德医学院"


def parse(fp, discipline):
    rows, cur_title = [], ""
    for ln in pdf_lines(fp):
        if not ln.strip():
            continue
        # 先去掉行首序号（"1    李玉红 ..."），否则序号会被当成姓名
        body = re.sub(r"^\s*\d+[.、]?\s+", "", ln.strip())
        cells = [c.strip() for c in re.split(r"\s{2,}", body) if c.strip()]
        if not cells:
            continue
        head = re.sub(r"\s+", "", cells[0])
        if not NAME.match(head) or head in BAD:
            continue
        # 单位/职称碎片误当姓名：含这些词的直接丢
        if any(k in head for k in ("学院", "大学", "教研", "教授", "医师", "导师", "主任",
                                   "护理", "医学", "实验")):
            continue
        # 团组/科室标题行（"病理学与病理生理学硕士研究生导师简介"）不取
        if "导师简介" in ln or "招生专业" in ln:
            continue
        rest = " ".join(cells[1:])
        # 职称取本行独立单元格（护理表是「姓名 性别 单位 科室 职称 ...」），不跨行沿用
        title = next((c for c in cells[1:] if c in TITLES), "")
        if not title:
            title = next((t for t in TITLES if t in rest), "")
        rows.append({"name": head, "unit": unit_of(ln), "title": title,
                     "research_area": discipline, "raw": ln.strip()})
    return rows


def main():
    files = [("基础医学.pdf", "基础医学"), ("生物学.pdf", "生物学"), ("护理.pdf", "护理学")]
    new = []
    for fn, disc in files:
        fp = os.path.join(SRC, fn)
        if not os.path.exists(fp):
            print("缺文件", fn)
            continue
        rs = parse(fp, disc)
        print(fn, len(rs))
        new.extend(rs)
    existing = []
    if os.path.exists(OUT):
        existing = [json.loads(l) for l in open(OUT, encoding="utf-8") if l.strip()]
    seen = {(r["name"], r["unit"]) for r in existing}
    added = 0
    for r in new:
        key = (r["name"], r["unit"])
        if key in seen:
            continue
        seen.add(key)
        existing.append({"name": r["name"], "institution": "承德医学院", "unit": r["unit"],
                         "department": "", "title": r["title"], "role": "研究生导师",
                         "is_graduate_supervisor": "是", "research_area": r["research_area"],
                         "source_url": "https://yjs.cdmc.edu.cn/col/col148/index.html",
                         "source_type": "gradschool", "extract_mode": "pdf_table",
                         "accessed_date": "2026-12-20"})
        added += 1
    with open(OUT, "w", encoding="utf-8") as f:
        for r in existing:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"新增 {added} 条，总计 {len(existing)} 条 -> {OUT}")


if __name__ == "__main__":
    main()
