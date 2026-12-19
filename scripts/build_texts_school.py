"""按校生成批判批次与文本：全文优先，无全文时用 PubMed 摘要。

口径：
  - 头部沿用 `build_texts_xml.py` 的 7 行（PID / TITLE / AUTHOR / UNIT / JOURNAL / DOI / SOURCE）；
  - 正文优先级：papers/oa/<pid>.xml（JATS）> papers/oa/<pid>.pdf（pdftotext）> PubMed 摘要；
  - 入库前 DOI 回验：XML 读 pub-id-type="doi"，PDF 读前两页，摘要读 efetch 的 ArticleId；
    与元数据 DOI 不符则不写文件，记 doi_mismatch；
  - 摘要来源在 SOURCE 里写明 `abstract（PubMed 摘要，无全文）`，批判侧据此判断证据强度。

用法：
  python scripts/build_texts_school.py 中山医 --size 30
  python scripts/build_texts_school.py 河北医科 --size 30 --batch 01
"""
import argparse
import json
import os
import re
import subprocess
import sys
import xml.etree.ElementTree as ET

import requests

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_texts_xml as bx

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TXT = os.path.join(ROOT, "critiques", "_texts")
BATCH = os.path.join(ROOT, "critiques", "_batches")
OA = os.path.join(ROOT, "papers", "oa")
DOI_RE = re.compile(r"10\.\d{4,9}/[^\s\"<>;,)]+", re.I)
EFETCH = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
ABS_SRC = "abstract（PubMed 摘要，无全文）｜非全文批判（仅摘要+元数据）"


def norm_doi(d):
    d = (d or "").strip().lower()
    d = re.sub(r"^(https?://)?(dx\.)?doi\.org/", "", d)
    return d.rstrip(".,;:)]}")


def load_school(school):
    rows, seen = [], set()
    for line in open(os.path.join(ROOT, "metadata", f"papers_{school}.jsonl"), encoding="utf-8"):
        if not line.strip():
            continue
        d = json.loads(line)
        pid = str(d.get("pid") or "")
        if not pid or pid in seen:
            continue
        seen.add(pid)
        rows.append(d)
    return rows


def fulltext_file(pid):
    for ext in ("xml", "pdf"):
        fp = os.path.join(OA, f"{pid}.{ext}")
        if os.path.exists(fp):
            return fp
    return ""


def file_doi(fp):
    if fp.endswith(".xml"):
        txt = open(fp, "rb").read().decode("utf-8", "ignore")[:200000]
        mo = re.search(r'pub-id-type="doi"[^>]*>\s*([^<\s]+)', txt)
        if mo:
            return norm_doi(mo.group(1))
        mo = DOI_RE.search(txt)
        return norm_doi(mo.group(0)) if mo else ""
    try:
        t = subprocess.run(["pdftotext", "-f", "1", "-l", "2", fp, "-"],
                           capture_output=True, timeout=60).stdout.decode("utf-8", "ignore")
    except Exception:
        return ""
    mo = DOI_RE.search(t)
    return norm_doi(mo.group(0)) if mo else ""


def clean(body):
    body = bx.EMAIL.sub("[email-redacted]", body)
    body = bx.PHONE.sub("[phone-redacted]", body)
    return re.sub(r"\n{3,}", "\n\n", body).strip("\n")


def xml_body(fp):
    body, year = bx.convert(fp)
    return clean(body), year


def pdf_body(fp):
    try:
        t = subprocess.run(["pdftotext", "-enc", "UTF-8", fp, "-"],
                           capture_output=True, timeout=180).stdout.decode("utf-8", "ignore")
    except Exception:
        return "", ""
    return clean(t)[:120000], ""


def efetch_abstracts(pids, chunk=50):
    """批量取摘要，返回 {pid: {"doi":..., "year":..., "text":...}}。"""
    out = {}
    for i in range(0, len(pids), chunk):
        part = pids[i:i + chunk]
        try:
            r = requests.get(EFETCH, params={"db": "pubmed", "id": ",".join(part),
                                             "retmode": "xml"}, timeout=90)
            r.raise_for_status()
        except Exception as e:
            print(f"  摘要批次 {i // chunk + 1} 失败：{e}")
            continue
        root = ET.fromstring(r.content)
        for art in root.iter("PubmedArticle"):
            pmid = art.findtext(".//PMID") or ""
            doi = ""
            for aid in art.iter("ArticleId"):
                if (aid.get("IdType") or "").lower() == "doi":
                    doi = norm_doi(aid.text)
                    break
            if not doi:
                for el in art.iter("ELocationID"):
                    if (el.get("EIdType") or "").lower() == "doi":
                        doi = norm_doi(el.text)
                        break
            year = (art.findtext(".//JournalIssue/PubDate/Year")
                    or art.findtext(".//JournalIssue/PubDate/MedlineDate") or "")
            cats = [c.text or "" for c in art.iter("PublicationType")]
            kw = [k.text or "" for k in art.iter("Keyword")]
            segs = []
            for ab in art.iter("AbstractText"):
                label = ab.get("Label") or ""
                s = re.sub(r"\s+", " ", "".join(ab.itertext())).strip()
                if s:
                    segs.append(f"{label}: {s}" if label else s)
            body = ["[ABSTRACT] 来源：PubMed PMID " + pmid]
            body += segs
            if cats:
                body.append("[PUBLICATION TYPES] " + "; ".join(c for c in cats if c))
            if kw:
                body.append("[KEYWORDS] " + "; ".join(k for k in kw if k))
            out[pmid] = {"doi": doi, "year": year, "text": "\n\n".join(body)}
        print(f"  摘要批次 {i // chunk + 1}：{len(part)} 个 PMID")
    return out


def pick(rows, size):
    def key(r):
        return (1 if fulltext_file(str(r["pid"])) else 0,
                1 if r.get("dept_level") else 0,
                1 if r.get("oa") else 0,
                r.get("cites") or 0)
    return sorted(rows, key=key, reverse=True)[:size]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("school")
    ap.add_argument("--size", type=int, default=30)
    ap.add_argument("--batch", default="")
    args = ap.parse_args()

    rows = load_school(args.school)
    chosen = pick(rows, args.size)
    no = args.batch
    if not no:
        existing = [f for f in os.listdir(BATCH) if f.startswith(args.school + "_batch")]
        no = f"{len(existing) + 1:02d}"
    os.makedirs(BATCH, exist_ok=True)
    os.makedirs(TXT, exist_ok=True)
    bfile = os.path.join(BATCH, f"{args.school}_batch{no}.txt")
    with open(bfile, "w", encoding="utf-8") as f:
        f.write("\n".join(str(r["pid"]) for r in chosen) + "\n")

    # 摘要一次批量取，全文逐篇抽取
    need_abs = [str(r["pid"]) for r in chosen if not fulltext_file(str(r["pid"]))]
    print(f"{args.school}：本批 {len(chosen)} 篇，其中全文 {len(chosen) - len(need_abs)}、摘要 {len(need_abs)}")
    absmap = efetch_abstracts(need_abs) if need_abs else {}

    manifest, bad = [], []
    for r in chosen:
        pid = str(r["pid"])
        want = norm_doi(r.get("doi"))
        fp = fulltext_file(pid)
        src, body, year, got = "", "", "", ""
        if fp:
            body, year = xml_body(fp) if fp.endswith(".xml") else pdf_body(fp)
            got = file_doi(fp)
            src = "xml" if fp.endswith(".xml") else "pdf"
        else:
            a = absmap.get(pid) or {}
            body, year, got = a.get("text", ""), a.get("year", ""), a.get("doi", "")
            src = ABS_SRC
        if not want or not got or got != want:
            bad.append({"pid": pid, "want": want, "got": got, "src": src})
            print(f"  {pid} DOI 回验不符（元数据 {want} / 文件 {got}），跳过")
            continue
        if len(body) < 200:
            bad.append({"pid": pid, "want": want, "got": got, "src": src, "reason": "正文过短"})
            print(f"  {pid} 正文过短（{len(body)}），跳过")
            continue
        fn = os.path.join(TXT, f"{pid}.txt")
        with open(fn, "w", encoding="utf-8") as f:
            f.write(bx.meta_header(r, year or "", src))
            f.write(body + "\n")
        print(f"  {pid} {len(body):7} chars {src}")
        manifest.append({"pid": pid, "source": src, "chars": len(body), "year": year,
                         "evidence_level": "fulltext" if src in ("xml", "pdf") else "abstract_only",
                         "name": r.get("name"), "unit": r.get("unit"),
                         "department": r.get("department"),
                         "attribution_level": r.get("attribution_level"),
                         "cites": r.get("cites"), "file": fp or None})

    rep = {"school": args.school, "batch": no, "n": len(manifest),
           "fulltext": sum(1 for m in manifest if m["source"] in ("xml", "pdf")),
           "abstract": sum(1 for m in manifest if m["source"].startswith("abstract")),
           "evidence_note": "摘要级文本仅支持『非全文批判（仅摘要+元数据）』，不得升级为全文批判",
           "rejected": bad, "items": manifest}
    out = os.path.join(ROOT, "reports", f"text_supply_{args.school}_batch{no}.json")
    json.dump(rep, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"\n{args.school} 批次 {no}：入库 {len(manifest)} 篇（全文 {rep['fulltext']}、摘要 {rep['abstract']}），"
          f"拒收 {len(bad)} 篇\n清单 -> {os.path.relpath(out, ROOT)}，批次 -> {os.path.relpath(bfile, ROOT)}")


if __name__ == "__main__":
    main()
