"""生成 PROVENANCE.csv：逐文件登记 sha256、字节数、来源、许可、access、脱敏状态与批次。"""
import csv, hashlib, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP = {".git", ".work", "__pycache__"}
FIELDS = ["path", "source_url", "source_repo", "license", "access", "redaction",
          "added_date", "kind", "sha256", "bytes", "peer_reviewed", "redistributable", "batch"]


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def main():
    papers = {}
    mp = os.path.join(ROOT, "metadata", "papers.jsonl")
    if os.path.isfile(mp):
        for l in open(mp, encoding="utf-8"):
            r = json.loads(l)
            if r.get("pdf_path"):
                papers[os.path.normpath(r["pdf_path"])] = r
    rows = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in SKIP]
        for fn in sorted(filenames):
            full = os.path.join(dirpath, fn)
            rel = os.path.relpath(full, ROOT)
            if rel in ("PROVENANCE.csv", ".gitattributes", ".gitignore"):
                continue
            kind = ("pdf" if fn.endswith(".pdf") else "csv" if fn.endswith(".csv") else
                    "jsonl" if fn.endswith(".jsonl") else "json" if fn.endswith(".json") else
                    "md" if fn.endswith(".md") else "py" if fn.endswith(".py") else "other")
            p = papers.get(os.path.normpath(rel), {})
            body = ""
            if kind in ("md", "jsonl", "csv", "json"):
                body = open(full, encoding="utf-8", errors="ignore").read()
            rows.append({
                "path": rel,
                "source_url": p.get("source_url", "") if p else "",
                "source_repo": "",
                "license": p.get("license") or "",
                "access": p.get("access", "") if p else ("n/a" if kind != "pdf" else ""),
                "redaction": "source-pdf-unmodified" if kind == "pdf" else
                              ("masked" if ("[email-redacted]" in body or "[phone-redacted]" in body) else "none"),
                "added_date": "2026-12-19",
                "kind": kind,
                "sha256": sha256(full) if kind == "pdf" else "",
                "bytes": os.path.getsize(full),
                "peer_reviewed": p.get("peer_reviewed", "") if p else "",
                "redistributable": p.get("redistributable", "") if p else "",
                "batch": "" if kind != "pdf" else "pdf-01",
            })
    with open(os.path.join(ROOT, "PROVENANCE.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)
    print(f"登记 {len(rows)} 文件，其中 PDF {sum(1 for r in rows if r['kind']=='pdf')} 个")


if __name__ == "__main__":
    main()
