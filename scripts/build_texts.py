"""批判文本供给：papers/oa/<pid>.{xml,pdf} -> critiques/_texts/<pid>.txt。

统一 7 行元数据头；正文按来源分两条路：
  - xml：JATS 层级抽取（复用 build_texts_xml.convert），保留小节标题、表格行、图注、back
  - pdf：pdftotext 提取，保留分页符
入库前抹邮箱与手机号。PDF 提取不足 800 字符时写 SOURCE: pdf-extract-failed，正文留空。

用法：python scripts/build_texts.py 北医 --file critiques/_batches/北医_batch02.txt
"""
import argparse
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import build_texts_xml as bx  # noqa: E402

TXT = os.path.join(ROOT, "critiques", "_texts")
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
PHONE = re.compile(r"(?<!\d)1[3-9]\d{9}(?!\d)")
MIN_CHARS = 800


def header(p, year, src):
    unit = p.get("unit") or ""
    dept = p.get("department") or ""
    lines = [f"PID: {p['pid']}",
             f"TITLE: {p.get('title') or ''}",
             f"AUTHOR: {p.get('name') or ''}",
             f"UNIT: {unit}{' / ' + dept if dept else ''}",
             f"JOURNAL: {p.get('journal') or ''} ({year})",
             f"DOI: {p.get('doi') or ''}",
             f"SOURCE: {src}"]
    return "\n".join(lines) + "\n\n"


def pdf_text(fp):
    try:
        r = subprocess.run(["pdftotext", "-enc", "UTF-8", fp, "-"], capture_output=True, timeout=180)
    except Exception:
        return ""
    body = r.stdout.decode("utf-8", "ignore")
    body = re.sub(r"[ \t]+\n", "\n", body)
    return re.sub(r"\n{3,}", "\n\n", body).strip("\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("school")
    ap.add_argument("--file", required=True)
    ap.add_argument("--pids", default="")
    args = ap.parse_args()
    meta = {}
    for l in open(os.path.join(ROOT, "metadata", f"papers_{args.school}.jsonl"), encoding="utf-8"):
        if l.strip():
            d = json.loads(l)
            meta[str(d["pid"])] = d
    pids = [x.strip() for x in args.pids.split(",") if x.strip()] or \
           [x.strip() for x in open(args.file, encoding="utf-8") if x.strip() and not x.startswith("#")]
    rows = []
    for pid in pids:
        p = meta.get(pid)
        if not p:
            print(f"{pid} 缺元数据")
            rows.append({"pid": pid, "status": "no-metadata"})
            continue
        xf = os.path.join(ROOT, "papers", "oa", f"{pid}.xml")
        pf = os.path.join(ROOT, "papers", "oa", f"{pid}.pdf")
        if os.path.exists(xf):
            body, year = bx.convert(xf)
            src = "xml" if len(body) >= 3000 else "abstract（XML 无正文，仅摘要+元数据）"
        elif os.path.exists(pf):
            body, year = pdf_text(pf), ""
            src = "pdf" if len(body) >= MIN_CHARS else "pdf-extract-failed"
        else:
            print(f"{pid} 无全文")
            rows.append({"pid": pid, "status": "no-file"})
            continue
        body = PHONE.sub("[phone-redacted]", EMAIL.sub("[email-redacted]", body))
        fn = os.path.join(TXT, f"{pid}.txt")
        with open(fn, "w", encoding="utf-8") as f:
            f.write(header(p, year, src))
            f.write(body[:200000])
            f.write("\n")
        print(f"{pid} {len(body):7} {src:20} {p['attribution_level']:10} {p['journal'][:30]}")
        rows.append({"pid": pid, "status": "ok", "chars": len(body), "source": src,
                     "attribution_level": p["attribution_level"]})
    out = os.path.join(ROOT, "reports", "text_supply_pdf_batch02.json")
    json.dump({"n": len(rows), "items": rows}, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("清单 ->", os.path.relpath(out, ROOT))


if __name__ == "__main__":
    main()
