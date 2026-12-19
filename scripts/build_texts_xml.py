"""JATS/XML 全文 -> critiques/_texts/<pid>.txt（批判用文本供给）。

与 `build_texts.py`（PDF 版）同一口径：7 行元数据头 + 正文；差别是正文取自
PMC/JATS XML 原件，按 <sec> 层级保留小节标题，表格按行展开，图注与
back（致谢/资助/利益冲突/数据可得性）一并保留——批判需要这些字段。

用法：python scripts/build_texts_xml.py 北医 [--pids a,b]
"""
import argparse
import json
import os
import re
import sys
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TXT = os.path.join(ROOT, "critiques", "_texts")
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
PHONE = re.compile(r"(?<!\d)1[3-9]\d{9}(?!\d)")


def txt(el):
    if el is None:
        return ""
    s = "".join(el.itertext())
    return re.sub(r"\s+", " ", s).strip()


def meta_header(p, year, src):
    unit = p.get("unit") or ""
    dept = p.get("department") or ""
    lines = [
        f"PID: {p['pid']}",
        f"TITLE: {p.get('title') or ''}",
        f"AUTHOR: {p.get('name') or ''}",
        f"UNIT: {unit}{' / ' + dept if dept else ''}",
        f"JOURNAL: {p.get('journal') or ''} ({year})",
        f"DOI: {p.get('doi') or ''}",
        f"SOURCE: {src}",
    ]
    return "\n".join(lines) + "\n\n"


def pub_year(root):
    for pd in root.iter("pub-date"):
        y = pd.findtext("year")
        if y:
            return y.strip()
    return ""


def walk_sec(sec, depth, out):
    t = txt(sec.find("title"))
    if t:
        out.append("\n" + ("#" * min(depth + 1, 5)) + " " + t)
    for ch in sec:
        tag = ch.tag
        if tag == "title":
            continue
        if tag == "p":
            s = txt(ch)
            if s:
                out.append(s)
        elif tag == "sec":
            walk_sec(ch, depth + 1, out)
        elif tag in ("table-wrap", "fig"):
            label = txt(ch.find("label"))
            cap = txt(ch.find("caption"))
            out.append(f"[{tag.upper()}] {label} {cap}".strip())
            if tag == "table-wrap":
                for tr in ch.iter("tr"):
                    cells = [txt(c) for c in tr]
                    cells = [c for c in cells if c]
                    if cells:
                        out.append(" | ".join(cells))
        elif tag == "list":
            for li in ch.findall("list-item"):
                s = txt(li)
                if s:
                    out.append("- " + s)
        elif tag in ("disp-formula", "disp-quote", "boxed-text"):
            s = txt(ch)
            if s:
                out.append(s)
        elif tag == "supplementary-material":
            out.append("[SUPPLEMENTARY] " + (txt(ch.find("caption")) or ""))


def back_matter(root, out):
    back = root.find(".//back")
    if back is None:
        return
    for name, label in (("ack", "ACKNOWLEDGEMENTS"), ("fn-group", "NOTES"),
                        ("funding-group", "FUNDING"), ("notes", "NOTES")):
        for el in back.findall(f".//{name}"):
            s = txt(el)
            if s and len(s) > 3:
                out.append(f"\n[{label}] {s}")


def convert(fp):
    raw = open(fp, encoding="utf-8", errors="ignore").read()
    raw = re.sub(r"<!DOCTYPE[^>]*>", "", raw[:3000]) + raw[3000:] if raw.lstrip().startswith("<!DOCTYPE") else raw
    root = ET.fromstring(raw.encode("utf-8"))
    out = []
    at = root.find(".//article-meta//title-group/article-title")
    if at is not None:
        out.append("TITLE: " + txt(at))
    for ab in root.iter("abstract"):
        out.append("\n## ABSTRACT" + (" " + (ab.get("abstract-type") or "") if ab.get("abstract-type") else ""))
        for p in ab.iter("p"):
            out.append(txt(p))
        for st in ab.iter("statement"):
            out.append(txt(st))
    body = root.find(".//body")
    if body is not None:
        for ch in body:
            if ch.tag == "sec":
                walk_sec(ch, 1, out)
            elif ch.tag == "p":
                s = txt(ch)
                if s:
                    out.append(s)
            elif ch.tag in ("table-wrap", "fig"):
                out.append(f"[{ch.tag.upper()}] {txt(ch.find('label'))} {txt(ch.find('caption'))}".strip())
    back_matter(root, out)
    body_text = "\n\n".join(x for x in out if x.strip())
    return body_text, pub_year(root)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("school")
    ap.add_argument("--pids", default="")
    args = ap.parse_args()
    meta = {}
    for l in open(os.path.join(ROOT, "metadata", f"papers_{args.school}.jsonl"), encoding="utf-8"):
        if l.strip():
            d = json.loads(l)
            meta[str(d["pid"])] = d
    if args.pids:
        pids = [x.strip() for x in args.pids.split(",") if x.strip()]
    else:
        pids = [x.strip() for x in open(os.path.join(ROOT, "critiques", "_batches",
                                                     f"{args.school}_batch01.txt"), encoding="utf-8")
                if x.strip() and not x.startswith("#")]
    rows = []
    for pid in pids:
        p = meta.get(pid)
        fp = os.path.join(ROOT, "papers", "oa", f"{pid}.xml")
        if not p or not os.path.exists(fp):
            print(f"{pid} 缺元数据或 XML")
            rows.append({"pid": pid, "status": "missing"})
            continue
        body, year = convert(fp)
        body = EMAIL.sub("[email-redacted]", body)
        body = PHONE.sub("[phone-redacted]", body)
        src = "xml" if len(body) >= 3000 else "abstract（XML 无正文，仅摘要+元数据）"
        fn = os.path.join(TXT, f"{pid}.txt")
        with open(fn, "w", encoding="utf-8") as f:
            f.write(meta_header(p, year, src))
            f.write(body)
            f.write("\n")
        n = len(re.findall(r"[A-Za-z]", body))
        print(f"{pid} {len(body):7} chars {src:6} -> {os.path.relpath(fn, ROOT)}")
        rows.append({"pid": pid, "status": "ok", "chars": len(body), "year": year, "source": src})
    with open(os.path.join(ROOT, "reports", f"text_supply_xml_{args.school}.json"), "w",
              encoding="utf-8") as f:
        json.dump({"school": args.school, "n": len(rows), "items": rows}, f, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
