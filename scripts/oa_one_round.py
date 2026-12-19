"""跑一轮 OA 抓取并立即重建/提交/写日志。用法：python scripts/oa_one_round.py 北医"""
import json, os, subprocess, sys, time, hashlib
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOKEN = os.environ.get("GH_TOKEN", "")
REMOTE = f"https://x-access-token:{TOKEN}@github.com/YIMENGLAOSHI/other-med-literature.git"
key = sys.argv[1]

def rebuild():
    P = {str(x["pid"]): x for x in (json.loads(l) for l in open(f"{ROOT}/metadata/papers_{key}.jsonl", encoding="utf-8"))}
    mf = f"{ROOT}/metadata/oa_manifest_{key}.jsonl"
    old = {x["pid"]: x for x in (json.loads(l) for l in open(mf, encoding="utf-8"))} if os.path.exists(mf) else {}
    rows = []
    for f in sorted(os.listdir(f"{ROOT}/papers/oa")):
        if not f.endswith((".pdf", ".xml")):
            continue
        pid = f.split(".")[0]
        if pid not in P:
            continue
        fp = f"papers/oa/{f}"
        data = open(f"{ROOT}/{fp}", "rb").read()
        rows.append({"pid": pid, "name": P[pid]["name"], "institution": P[pid].get("institution", ""), "path": fp,
                     "content_type": f.split(".")[-1], "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest(),
                     "access": "oa", "source_channel": (old.get(pid) or {}).get("source_channel", "unknown"),
                     "redaction": "source-pdf-unmodified" if f.endswith(".pdf") else "source-unmodified",
                     "redistributable": "unknown", "batch": "oa", "accessed_date": "2026-12-19"})
    open(mf, "w", encoding="utf-8").write("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))
    pids = [r["pid"] for r in rows]
    for i in range(0, len(pids), 30):
        open(f"{ROOT}/critiques/_batches/{key}_batch{i//30+1:02d}.txt", "w", encoding="utf-8").write("\n".join(pids[i:i+30]) + "\n")
    return len(rows), pids

before, _ = rebuild()
t0 = time.time()
p = subprocess.run([sys.executable, f"{ROOT}/scripts/fetch_oa2.py", key], cwd=ROOT, capture_output=True, text=True)
el = time.time() - t0
after, pids = rebuild()
tail = [x for x in (p.stdout or "").splitlines() if x.startswith("CHANNELS")]
line = f"{key} round {before}->{after} {el:.0f}s {tail[0] if tail else 'no-stats'}"
open(f"{ROOT}/reports/oa_rounds.log", "a", encoding="utf-8").write(line + "\n")
print(line)
subprocess.run(["git", "-C", ROOT, "add", "-A"], check=False)
subprocess.run(["git", "-C", ROOT, "commit", "-q", "-m", f"feat(oa): {key} 一轮，累计 {after} 篇（{el:.0f}s）"], check=False)
subprocess.run(["git", "-C", ROOT, "fetch", "-q", REMOTE, "main"], check=False)
subprocess.run(["git", "-C", ROOT, "rebase", "-q", "FETCH_HEAD"], check=False)
subprocess.run(["git", "-C", ROOT, "push", "-q", REMOTE, "HEAD:main"], check=False)
