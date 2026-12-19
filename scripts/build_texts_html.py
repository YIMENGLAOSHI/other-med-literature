"""HTML 全文文本供给：papers/oa-html/<pid>.html -> critiques/_texts/<pid>.txt。

正文抽取口径：
  - 拆掉 script/style/noscript/nav/header/footer/aside/form/iframe；
  - 优先取 <article>，其次 [id*=content] / [class*=article-body] / <main>，最后退到 <body>；
  - 保留 h1–h4 为 `## ` 小节标题，figure/figcaption 图注、table 行、li 条目；
  - 抹邮箱与手机号。
7 行元数据头与 PDF 路线完全一致；年份取自 Europe PMC 缓存（metadata 无 year 字段）。

用法：
  python scripts/build_texts_html.py 中山医 --file critiques/_batches/xxx.txt
  python scripts/build_texts_html.py 中山医 --pids a,b,c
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
MIN_CHARS = 800
DROP = ("script", "style", "noscript", "nav", "header", "footer", "aside",
        "form", "iframe", "svg", "button", "input", "select")
MAIN_SEL = ("article", "[id*=content]", "[class*=article-body]", "[class*=fulltext]",
            "[class*=full-text]", "main")


def pick_container(sp):
    for sel in MAIN_SEL:
        try:
            node = sp.select_one(sel)
        except Exception:
            node = None
        if node and len(node.get_text(strip=True)) >= MIN_CHARS:
            return node
    return sp.body or sp


def html_text(fp):
    sp = BeautifulSoup(open(fp, encoding="utf-8", errors="ignore").read(), "html.parser")
    for tag in sp(DROP):
        tag.decompose()
    node = pick_container(sp)
    out = []
    for el in node.find_all(True):
        name = el.name
        if name in ("h1", "h2", "h3", "h4"):
            t = el.get_text(" ", strip=True)
            if t:
                out.append("\n" + "#" * 2 + " " + t)
        elif name == "figcaption":
            t = el.get_text(" ", strip=True)
            if t:
                out.append("[图注] " + t)
        elif name == "tr":
            cells = [c.get_text(" ", strip=True) for c in el.find_all(["td", "th"])]
            cells = [c for c in cells if c]
            if cells:
                out.append(" | ".join(cells))
        elif name in ("p", "li", "blockquote", "dd", "dt", "pre"):
            t = el.get_text(" ", strip=True)
            if t and not any(p.name in ("p", "li") for p in el.parents):
                out.append(t)
    if not out:
        out = node.get_text("\n", strip=True).split("\n")
    text = "\n".join(out)
    text = re.sub(r"\n{3,}", "\n\n", text)
    text = re.sub(r"[ \t]{2,}", " ", text).strip()
    return PHONE.sub("[手机号已隐去]", EMAIL.sub("[邮箱已隐去]", text))


def load_meta(school):
    meta = {}
    fp = os.path.join(ROOT, "metadata", f"papers_{school}.jsonl")
    for line in open(fp, encoding="utf-8"):
        if line.strip():
            d = json.loads(line)
            meta[str(d.get("pid") or d.get("pmid"))] = d
    return meta


def load_year():
    """Europe PMC 年份缓存，多个文件名兼容。"""
    out = {}
    for name in ("year_lookup_all.json", "year_lookup_中山医_河北医科.json"):
        fp = os.path.join(ROOT, "reports", name)
        if not os.path.exists(fp):
            continue
        d = json.load(open(fp, encoding="utf-8"))
        for pid, v in d.items():
            y = v.get("year") if isinstance(v, dict) else v
            if y:
                out[str(pid)] = y
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("school")
    ap.add_argument("--file", default="")
    ap.add_argument("--pids", default="")
    a = ap.parse_args()
    if a.pids:
        pids = [x.strip() for x in a.pids.split(",") if x.strip()]
    elif a.file:
        fp = a.file if os.path.isabs(a.file) else os.path.join(ROOT, a.file)
        pids = [x.strip() for x in open(fp, encoding="utf-8")
                if x.strip() and not x.startswith("#")]
    else:
        raise SystemExit("需要 --pids 或 --file")

    meta, years = load_meta(a.school), load_year()
    os.makedirs(TXT, exist_ok=True)
    rows = []
    for pid in pids:
        p = meta.get(pid)
        fp = os.path.join(ROOT, "papers", "oa-html", f"{pid}.html")
        if not p or not os.path.exists(fp):
            print(pid, "缺元数据或全文")
            rows.append({"pid": pid, "status": "no-source"})
            continue
        body = html_text(fp)
        src = "fulltext" if len(body) >= MIN_CHARS else "abstract（正文过短，仅摘要+元数据）"
        year = years.get(pid, "")
        unit, dept = p.get("unit") or "", p.get("department") or ""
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
            f.write(head + body[:200000] + "\n")
        print(f"{pid} {len(body)} {src} year={year}")
        rows.append({"pid": pid, "status": "ok", "chars": len(body), "source": src,
                     "year": year, "school": a.school,
                     "attribution_level": p.get("attribution_level", "")})
    out = os.path.join(ROOT, "reports", f"text_supply_html_{a.school}_{len(pids)}.json")
    json.dump({"n": len(rows), "items": rows}, open(out, "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    short = [r for r in rows if r.get("status") == "ok" and r["source"] != "fulltext"]
    print(f"完成 {len(rows)}；全文 {sum(1 for r in rows if r.get('source') == 'fulltext')}；"
          f"短文本降级 {len(short)} -> {[r['pid'] for r in short]}")
    print("清单 ->", os.path.relpath(out, ROOT))


if __name__ == "__main__":
    main()
