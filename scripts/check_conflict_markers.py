#!/usr/bin/env python3
"""推送前门禁：拦截未解决的 Git 冲突标记。

判定（只认行首，避免误伤正文里的反引号示例）：
- `<<<<<<<` 开头（可带分支名）
- `=======` 恰好七个等号（可带行尾空白）
- `>>>>>>>` 开头（可带分支名）

注意：Markdown setext 一级标题用 `=======` 作下划线时会被判为冲突；
本项目统一用 `#` 标题，确有需要请改写。

用法：
  python3 scripts/check_conflict_markers.py                 # 默认：origin/main...HEAD + 暂存区 + 工作树
  python3 scripts/check_conflict_markers.py --base main      # 指定基线
  python3 scripts/check_conflict_markers.py --all            # 扫描全部已跟踪文本文件
  python3 scripts/check_conflict_markers.py reports/foo.md   # 只扫指定文件

退出码：0 = 无冲突标记；1 = 发现冲突标记（逐条打印 `文件:行号: 标记`）。

作为 pre-push 钩子：
  git config core.hooksPath scripts/git-hooks
  # 之后每次 git push 自动执行 scripts/git-hooks/pre-push
"""
import argparse
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# 只扫这些扩展名；二进制与语料快照不在门禁范围
TEXT_EXT = {
    ".md", ".markdown", ".csv", ".tsv", ".json", ".jsonl", ".txt",
    ".py", ".sh", ".js", ".ts", ".yml", ".yaml", ".toml", ".ini", ".cfg",
    ".html", ".htm", ".css", ".xml",
}


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True,
                          text=True).stdout


def changed_files(base):
    """返回本轮变更的文本文件（已提交 + 暂存 + 未暂存），去掉删除项。"""
    names = set()
    if base:
        names.update(git("diff", "--name-only", f"{base}...HEAD").splitlines())
    names.update(git("diff", "--name-only", "--cached").splitlines())
    names.update(git("diff", "--name-only").splitlines())
    return sorted(n for n in names if n and os.path.isfile(os.path.join(ROOT, n)))


def tracked_files():
    out = git("ls-files", "-z")
    return sorted(n for n in out.split("\0") if n)


def is_text(path):
    ext = os.path.splitext(path)[1].lower()
    if ext in TEXT_EXT:
        return True
    # 无扩展名的 Git 钩子脚本
    return not ext and os.path.basename(path) in {"pre-push", "pre-commit", "commit-msg"}


def scan(path):
    hits = []
    full = os.path.join(ROOT, path)
    try:
        with open(full, "rb") as f:
            data = f.read()
    except OSError as e:
        print(f"{path}: 无法读取（{e}）", file=sys.stderr)
        return hits
    for i, raw in enumerate(data.split(b"\n"), 1):
        line = raw.decode("utf-8", "replace").rstrip("\r")
        if line.startswith("<<<<<<<") or line.startswith(">>>>>>>"):
            hits.append((i, line.strip()[:60]))
        elif line.rstrip() == "=======":
            hits.append((i, "======="))
    return hits


def main():
    ap = argparse.ArgumentParser(description="拦截未解决的 Git 冲突标记")
    ap.add_argument("--base", default="origin/main",
                    help="对比基线（默认 origin/main；不存在时只查暂存区与工作树）")
    ap.add_argument("--all", action="store_true", help="扫描全部已跟踪文本文件")
    ap.add_argument("paths", nargs="*", help="只扫描指定文件")
    args = ap.parse_args()

    base = args.base
    if base and subprocess.run(["git", "rev-parse", "--verify", "-q", base],
                               cwd=ROOT, capture_output=True).returncode != 0:
        print(f"[warn] 基线 {base} 不存在，仅检查暂存区与工作树", file=sys.stderr)
        base = ""

    if args.paths:
        files = [p for p in args.paths if is_text(p)]
    elif args.all:
        files = [p for p in tracked_files() if is_text(p)]
    else:
        files = [p for p in changed_files(base) if is_text(p)]

    total = 0
    for path in files:
        hits = scan(path)
        for lineno, marker in hits:
            print(f"{path}:{lineno}: {marker}")
        total += len(hits)

    print(f"[conflict-marker] 扫描 {len(files)} 个文件，命中 {total} 处", file=sys.stderr)
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())
