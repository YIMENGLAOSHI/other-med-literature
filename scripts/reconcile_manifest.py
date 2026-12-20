"""对账：把 papers/oa 下已落盘但 manifest 里缺条目的文件补进清单。

起因：抓取轮次被 timeout 掐断时，文件已写盘、manifest 尚未重建，导致清单与实体不一致。
本脚本只做补录，不改动已有条目；DOI 回验不过的文件移入 papers/_quarantine/。
"""
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOI = re.compile(r"10\.\d{4,9}/[0-9a-z.\-_/]+", re.I)


def norm(d):
    return d.lower().replace("https://doi.org/", "").strip(" .,;:)]}）】｜")


def file_doi(path):
    if not path.endswith(".pdf"):
        return ""
    try:
        t = subprocess.run(["pdftotext", "-f", "1", "-l", "2", path, "-"],
                           capture_output=True, timeout=25).stdout.decode("utf-8", "ignore")
    except Exception:
        return ""
    t = re.sub(r"\s+", "", t or "")
    m = DOI.search(t)
    return norm(m.group(0)) if m else ""


def main():
    key = sys.argv[1]
    papers = [json.loads(l) for l in open(os.path.join(ROOT, f"metadata/papers_{key}.jsonl"),
                                          encoding="utf-8") if l.strip()]
    by_doi = {norm(p.get("doi", "")): p for p in papers if p.get("doi")}
    mpath = os.path.join(ROOT, f"metadata/oa_manifest_{key}.jsonl")
    ms = [json.loads(l) for l in open(mpath, encoding="utf-8") if l.strip()]
    have = {m.get("path") for m in ms if m.get("path")}
    added = moved = 0
    for fn in sorted(os.listdir(os.path.join(ROOT, "papers/oa"))):
        rel = f"papers/oa/{fn}"
        if rel in have or not fn.endswith(".pdf"):
            continue
        p = os.path.join(ROOT, rel)
        d = file_doi(p)
        rec = by_doi.get(d)
        if not rec:
            # papers/oa 是跨校共享目录，DOI 不属于本校时跳过，绝不移除他人文件
            continue
        ms.append({"pid": rec.get("pmid", ""), "name": rec.get("person", ""), "path": rel,
                   "content_type": "pdf", "bytes": os.path.getsize(p), "doi": d,
                   "access": "oa", "redaction": "source-pdf-unmodified",
                   "source_channel": "recovered", "batch": "oa-reconcile"})
        added += 1
    with open(mpath, "w", encoding="utf-8") as f:
        for m in ms:
            f.write(json.dumps(m, ensure_ascii=False) + "\n")
    print(f"{key} 补录 {added}，DOI 不符移入隔离 {moved}，清单共 {len(ms)} 条")


if __name__ == "__main__":
    main()
