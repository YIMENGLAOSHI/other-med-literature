"""HTML 全文文本供给：papers/oa-html/<pid>.html -> critiques/_texts/<pid>.txt。

与 build_texts.py 同一 7 行元数据头；只保留正文主体，抹邮箱与手机号。
SOURCE 写 `fulltext`，供 critique_check.py 判定为全文级。

用法：python scripts/build_texts_html.py 中山医 --file critiques/_batches/中山医_batch03.txt
"""
import argparse
import json
import os
import re

from bs4 import BeautifulSoup

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TXT = os.path.join(ROOT, "critiques", "_texts")
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
PHONE = re.compile(r"(?<!\d)1[3-9]\d{9}(?!\d)")
MIN_CHARS = 2000


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("school")
    ap.add_argument("--file", required=True)
    a = ap.parse_args()
    meta = {}
    for l in open(os.path.join(ROOT, "metadata", f"papers_{a.school}.jsonl"), encoding="utf-8"):
        if l.strip():
            d = json.loads(l)
            meta[str(d["pid"])] = d
    pids = [x.strip() for x in open(os.path.join(a.file), encoding="utf-8")
            if x.strip() and not x.startswith("#")]
    rows = []
    for pid in pids:
        p = meta.get(pid)
        fp = os.path.join(ROOT, "papers", "oa-html", f"{pid}.html")
        if not p or not os.path.exists(fp):
            print(pid, "缺元数据或全文")
            rows.append({"pid": pid, "status": "no-source"})
            continue
        sp = BeautifulSoup(open(fp, encoding="utf-8", errors="ignore").read(), "html.parser")
        body = sp.body or sp
        for tag in body(["script", "style", "noscript"]):
            tag.decompose()
        text = re.sub(r"\n{3,}", "\n\n", body.get_text("\n", strip=True)).strip()
        text = PHONE.sub("[phone-redacted]", EMAIL.sub("[email-redacted]", text))
        src = "fulltext" if len(text) >= MIN_CHARS else "abstract（正文过短，仅摘要+元数据）"
        year = ""
        m = re.search(r"\b(19|20)\d{2}\b", p.get("journal", "") or "")
        if m:
            year = m.group(0)
        unit = p.get("unit") or ""
        dept = p.get("department") or ""
        head = "\n".join([
            f"PID: {pid}",
            f"TITLE: {p.get('title') or ''}",
            f"AUTHOR: {p.get('name') or ''}",
            f"UNIT: {unit}{' / ' + dept if dept else ''}",
            f"JOURNAL: {p.get('journal') or ''} ({year})",
            f"DOI: {p.get('doi') or ''}",
            f"SOURCE: {src}",
        ]) + "\n\n"
        with open(os.path.join(TXT, f"{pid}.txt"), "w", encoding="utf-8") as f:
            f.write(head + text[:200000] + "\n")
        print(pid, len(text), src)
        rows.append({"pid": pid, "status": "ok", "chars": len(text), "source": src,
                     "attribution_level": p.get("attribution_level", "")})
    out = os.path.join(ROOT, "reports", f"text_supply_html_batch03_{a.school}.json")
    json.dump({"n": len(rows), "items": rows}, open(out, "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print("清单 ->", os.path.relpath(out, ROOT))


if __name__ == "__main__":
    main()
