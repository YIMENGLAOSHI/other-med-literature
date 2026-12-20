"""把 audit.md 转成 audit.docx（无 pandoc 依赖）。

只处理本稿实际用到的语法：一到三级标题、段落、无序与有序列表、管道表格、代码块，
行内 **加粗** 渲染为加粗 run。转换结果用于投稿附件，样式取 python-docx 默认。
"""
import os
import re
import sys

from docx import Document
from docx.shared import Pt


def add_runs(p, text):
    for i, seg in enumerate(re.split(r"\*\*(.+?)\*\*", text)):
        if not seg:
            continue
        r = p.add_run(seg)
        if i % 2 == 1:
            r.bold = True


def flush_table(doc, rows):
    if not rows:
        return
    cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]
    cells = [c for c in cells if not all(re.fullmatch(r":?-{2,}:?", x or "-") for x in c)]
    if not cells:
        return
    width = max(len(r) for r in cells)
    t = doc.add_table(rows=0, cols=width)
    t.style = "Table Grid"
    for r in cells:
        cs = t.add_row().cells
        for i, v in enumerate(r[:width]):
            cs[i].text = ""
            add_runs(cs[i].paragraphs[0], v)
            for run in cs[i].paragraphs[0].runs:
                run.font.size = Pt(9)


def build(md_path, docx_path):
    lines = open(md_path, encoding="utf-8").read().split("\n")
    doc = Document()
    style = doc.styles["Normal"]
    style.font.name = "Times New Roman"
    style.font.size = Pt(10.5)
    buf, table = [], []

    def flush():
        nonlocal buf
        if buf:
            p = doc.add_paragraph()
            add_runs(p, " ".join(buf))
            buf = []

    in_code = False
    for ln in lines:
        if ln.startswith("```"):
            flush()
            flush_table(doc, table)
            table = []
            in_code = not in_code
            continue
        if in_code:
            p = doc.add_paragraph(ln)
            p.style = doc.styles["Normal"]
            for r in p.runs:
                r.font.name = "Consolas"
                r.font.size = Pt(9)
            continue
        if ln.startswith("|"):
            flush()
            table.append(ln)
            continue
        if table:
            flush_table(doc, table)
            table = []
        if not ln.strip():
            flush()
            continue
        m = re.match(r"^(#{1,4})\s+(.*)$", ln)
        if m:
            flush()
            doc.add_heading(m.group(2).strip(), level=min(len(m.group(1)), 4))
            continue
        m = re.match(r"^(\s*)[-*]\s+(.*)$", ln)
        if m:
            flush()
            add_runs(doc.add_paragraph(style="List Bullet"), m.group(2))
            continue
        m = re.match(r"^(\s*)(\d+)\.\s+(.*)$", ln)
        if m:
            flush()
            add_runs(doc.add_paragraph(style="List Number"), m.group(3))
            continue
        buf.append(ln.strip())
    flush()
    flush_table(doc, table)
    doc.save(docx_path)


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    build(os.path.join(here, "audit.md"), os.path.join(here, "audit.docx"))
    print("ok")
