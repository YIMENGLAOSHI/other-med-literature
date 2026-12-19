"""按轮驱动 OA 抓取：每轮 60 篇，跑完重建 manifest/批次并提交推送。

用法：python scripts/oa_rounds.py 北医:3 中山医:2 河北医科:1
"""
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOKEN = os.environ.get("GH_TOKEN", "")
REMOTE = f"https://x-access-token:{TOKEN}@github.com/YIMENGLAOSHI/other-med-literature.git"


def rebuild(key):
    import hashlib
    P = {str(x["pid"]): x for x in (json.loads(l) for l in open(
        os.path.join(ROOT, f"metadata/papers_{key}.jsonl"), encoding="utf-8"))}
    old = {}
    mf = os.path.join(ROOT, f"metadata/oa_manifest_{key}.jsonl")
    if os.path.exists(mf):
        old = {x["pid"]: x for x in (json.loads(l) for l in open(mf, encoding="utf-8"))}
    rows = []
    for f in sorted(os.listdir(os.path.join(ROOT, "papers", "oa"))):
        pid = f.split(".")[0]
        if pid not in P:
            continue
        fp = os.path.join("papers/oa", f)
        data = open(os.path.join(ROOT, fp), "rb").read()
        rows.append({"pid": pid, "name": P[pid]["name"], "path": fp, "content_type": f.split(".")[-1],
                     "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest(), "access": "oa",
                     "source_channel": (old.get(pid) or {}).get("source_channel", "unknown"),
                     "redaction": "source-pdf-unmodified" if f.endswith(".pdf") else "source-unmodified",
                     "redistributable": "unknown", "batch": "oa-batch01", "accessed_date": "2026-12-19"})
    open(mf, "w", encoding="utf-8").write("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))
    pids = [r["pid"] for r in rows]
    for i in range(0, len(pids), 28):
        open(os.path.join(ROOT, f"critiques/_batches/{key}_batch{i//28+1:02d}.txt"), "w",
             encoding="utf-8").write("\n".join(pids[i:i + 28]) + "\n")
    return len(rows)


def git(msg):
    subprocess.run(["git", "-C", ROOT, "add", "-A"], check=False)
    subprocess.run(["git", "-C", ROOT, "commit", "-q", "-m", msg], check=False)
    subprocess.run(["git", "-C", ROOT, "fetch", "-q", REMOTE, "main"], check=False)
    subprocess.run(["git", "-C", ROOT, "rebase", "-q", "FETCH_HEAD"], check=False)
    subprocess.run(["git", "-C", ROOT, "push", "-q", REMOTE, "HEAD:main"], check=False)


def main():
    plan = []
    for a in sys.argv[1:]:
        k, n = a.split(":")
        plan.append((k, int(n)))
    log = os.path.join(ROOT, "reports", "oa_rounds.log")
    with open(log, "a", encoding="utf-8") as lf:
        for key, n in plan:
            for r in range(1, n + 1):
                before = rebuild(key)
                p = subprocess.run([sys.executable, os.path.join(ROOT, "scripts/fetch_oa2.py"), key],
                                   cwd=ROOT, capture_output=True, text=True)
                after = rebuild(key)
                tail = (p.stdout or "").strip().splitlines()
                ch = next((x for x in tail if x.startswith("CHANNELS")), "")
                ebi = "ebi_skipped_cooldown" if "COOL yes" in ch else "ebi_tried"
                line = (f"{key} round{r} {ebi}: {ch or 'no-channel-stats'} | 累计 {before}→{after}")
                lf.write(line + "\n")
                lf.flush()
                print(line, flush=True)
                git(f"feat(oa): {key} 第{r}轮，累计 {after} 篇")


if __name__ == "__main__":
    main()
