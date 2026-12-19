"""隔离自检：确认本仓不引用其他仓库、不使用 LFS、PROVENANCE 覆盖齐全、remote 唯一。"""
import csv, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REQUIRED = {"path", "source_url", "license", "access", "redaction", "added_date"}
ok = True


def fail(msg):
    global ok
    ok = False
    print("FAIL", msg)


# 1. 唯一 remote 且不是对方仓
out = subprocess.run(["git", "-C", ROOT, "remote"], capture_output=True, text=True).stdout.split()
if out != ["origin"]:
    fail(f"remote 应仅有 origin，实际 {out}")
url = subprocess.run(["git", "-C", ROOT, "remote", "get-url", "origin"], capture_output=True, text=True).stdout.strip()
if "njmu-literature" in url and "other-med" not in url:
    fail("origin 指向了对方仓")

# 2. 无 submodule
if os.path.isfile(os.path.join(ROOT, ".gitmodules")):
    fail("存在 .gitmodules")

# 3. 不使用 LFS
ga = open(os.path.join(ROOT, ".gitattributes"), encoding="utf-8").read() if os.path.isfile(
    os.path.join(ROOT, ".gitattributes")) else ""
if "filter=lfs" in ga:
    fail(".gitattributes 仍启用 LFS")

# 4. PROVENANCE 覆盖
pp = os.path.join(ROOT, "PROVENANCE.csv")
if not os.path.isfile(pp):
    fail("缺少 PROVENANCE.csv")
else:
    rows = list(csv.DictReader(open(pp, encoding="utf-8")))
    if not REQUIRED <= set(rows[0].keys() if rows else []):
        fail(f"PROVENANCE 缺少列 {REQUIRED - set(rows[0].keys() if rows else [])}")
    # PROVENANCE.csv 统一用 POSIX 分隔符；Windows 下 os.path.relpath 用反斜杠，先归一
    recorded = {r["path"].replace("\\", "/") for r in rows}
    for d in ("roster", "metadata", "papers"):
        base = os.path.join(ROOT, d)
        for dirpath, _, filenames in os.walk(base):
            for fn in filenames:
                if fn == ".gitkeep":
                    continue
                rel = os.path.relpath(os.path.join(dirpath, fn), ROOT).replace("\\", "/")
                if rel not in recorded:
                    fail(f"PROVENANCE 未覆盖 {rel}")

print("PASS" if ok else "CHECK FAILED")
sys.exit(0 if ok else 1)
