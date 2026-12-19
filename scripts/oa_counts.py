"""OA 全文计数口径：一律以 os.path.exists 为准，不用 `access=oa` 标记数当文件数。

用法：python scripts/oa_counts.py [--write]
--write 时输出 reports/oa_counts.md，供其他会话引用。
"""
import glob
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCHOOLS = ("北医", "中山医", "河北医科")


def load(school):
    p = os.path.join(ROOT, "metadata", f"papers_{school}.jsonl")
    if not os.path.exists(p):
        return []
    return [json.loads(l) for l in open(p, encoding="utf-8") if l.strip()]


def exists_kind(pid):
    for ext, d in (("pdf", "papers/oa"), ("xml", "papers/oa"), ("html", "papers/oa-html")):
        if os.path.exists(os.path.join(ROOT, d, f"{pid}.{ext}")):
            return ext
    return ""


def main():
    rows_out = []
    for s in SCHOOLS:
        rows = load(s)
        pids = {str(r["pid"]) for r in rows}
        oa_flag = {str(r["pid"]) for r in rows if r.get("access") == "oa" or r.get("oa") is True}
        kinds = {}
        for pid in pids:
            k = exists_kind(pid)
            if k:
                kinds[k] = kinds.get(k, 0) + 1
        have = sum(kinds.values())
        rows_out.append({"school": s, "papers": len(pids), "oa_flag": len(oa_flag),
                         "files": have, "pdf": kinds.get("pdf", 0), "xml": kinds.get("xml", 0),
                         "html": kinds.get("html", 0), "missing": len(oa_flag) - have})
    hdr = "| 校 | 论文 | `access=oa` 标记 | 实际文件（os.path.exists） | PDF | XML | HTML | 缺口 |"
    lines = [hdr, "|---|---:|---:|---:|---:|---:|---:|---:|"]
    for r in rows_out:
        lines.append(f"| {r['school']} | {r['papers']} | {r['oa_flag']} | {r['files']} | "
                     f"{r['pdf']} | {r['xml']} | {r['html']} | {r['missing']} |")
    md = "\n".join(lines)
    print(md)
    if "--write" in sys.argv:
        p = os.path.join(ROOT, "reports", "oa_counts.md")
        with open(p, "w", encoding="utf-8") as f:
            f.write("# OA 全文计数（口径：os.path.exists）\n\n" + md +
                    "\n\n口径说明：`access=oa` 只是元数据标记，不等于仓内已有全文；"
                    "缺口 = 标记数 − 实际文件数，需继续抓取或等待 EBI 恢复。\n\nDeepSeek\n")
        print(f"\n-> {os.path.relpath(p, ROOT)}")


if __name__ == "__main__":
    main()
