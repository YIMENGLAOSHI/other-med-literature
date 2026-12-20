"""批判批次自检：文件齐全、三遍不重复（3-gram 相似度）、末尾 DeepSeek、仅摘要必标注。

在北医批次上追加三项本批合同检查：
  - `peer_reviewed` 非 true 的篇目，pass3 必须含「版本与同行评审状态」小节；
  - `attribution_level` 非 department 的篇目，verdict 必须写明「归属仅到院系/医院级」；
  - 每篇必须含「无法核实」清单。

用法：python scripts/critique_check.py [--pids a,b,c]
"""
import argparse
import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CRIT = os.path.join(ROOT, "critiques")
TXT = os.path.join(CRIT, "_texts")
META_DIR = os.path.join(ROOT, "metadata")
FILES = ("pass1.md", "pass2.md", "pass3.md", "verdict.md")


def grams(t, n=3):
    t = re.sub(r"[\s\W]+", "", t)
    return {t[i:i + n] for i in range(max(0, len(t) - n + 1))}


def sim(a, b):
    A, B = grams(a), grams(b)
    if not A or not B:
        return 0.0
    return len(A & B) / len(A | B)


def load_meta():
    out = {}
    # 跨三校 metadata 文件合并，pid 为键，每篇保留 school 字段
    for fp in sorted(glob.glob(os.path.join(META_DIR, "papers_*.jsonl"))):
        school = os.path.basename(fp).replace("papers_", "").replace(".jsonl", "")
        for l in open(fp, encoding="utf-8"):
            if not l.strip():
                continue
            try:
                d = json.loads(l)
            except json.JSONDecodeError:
                continue
            pid = str(d.get("pid") or d.get("pmid") or "")
            if pid.isdigit():
                d["school"] = school
                out[pid] = d
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pids", default="")
    ap.add_argument("--sim-threshold", type=float, default=0.32)
    args = ap.parse_args()

    if args.pids:
        pids = [x.strip() for x in args.pids.split(",") if x.strip()]
    else:
        pids = [d for d in sorted(os.listdir(CRIT))
                if os.path.isdir(os.path.join(CRIT, d)) and not d.startswith("_")]

    meta = load_meta()
    problems, rows = [], []
    for pid in pids:
        d = os.path.join(CRIT, pid)
        miss = [f for f in FILES if not os.path.exists(os.path.join(d, f))]
        if miss:
            problems.append(f"{pid}: 缺文件 {miss}")
            continue
        txt = {f: open(os.path.join(d, f), encoding="utf-8").read() for f in FILES}
        empty = [f for f, t in txt.items() if len(re.sub(r"\s", "", t)) < 200]
        if empty:
            problems.append(f"{pid}: 内容过短 {empty}")
        bad_tail = [f for f, t in txt.items() if not t.rstrip().endswith("DeepSeek")]
        if bad_tail:
            problems.append(f"{pid}: 末尾缺 DeepSeek {bad_tail}")
        # 提示词泄漏检测：正文若含任务模板文字，说明模型未真正作答，须重写
        leaked = [f for f, t in txt.items()
                  if re.search(r"请直接输出中文批判正文|不要复述摘要|任务：(汇总|总结)与结论", t)]
        if leaked:
            problems.append(f"{pid}: 检出提示词泄漏，需重写 {leaked}")
        # 仅摘要标注
        src = "unknown"
        tf = os.path.join(TXT, f"{pid}.txt")
        if os.path.exists(tf):
            head = open(tf, encoding="utf-8").read(400)
            src = "abstract" if re.search(r"SOURCE:\s*abstract", head) else "fulltext"
        if src == "abstract":
            unmarked = [f for f in FILES if "非全文批判" not in txt[f]]
            if unmarked:
                problems.append(f"{pid}: 仅摘要但未标注非全文批判 {unmarked}")
        elif os.path.exists(tf):
            # 文本头写 fulltext 但正文实际只有摘要（付费墙页只剩摘要+参考文献题名）时，
            # 抽取脚本按长度判据仍会标 fulltext，这里按「参考文献前正文规模」再兜一层。
            body = open(tf, encoding="utf-8").read().split("\n\n", 1)[-1]
            cut = re.search(r"\n#{0,3}\s*(References|REFERENCES|参考文献)\s*\n", body)
            core = len(re.sub(r"\s", "", body[:cut.start()] if cut else body))
            if core < 1500:
                not_flagged = [f for f in FILES if "非全文批判" not in txt[f]]
                if not_flagged:
                    problems.append(f"{pid}: 参考文献前正文仅 {core} 字（疑似只有摘要），"
                                    f"未标注非全文批判 {not_flagged}")
        # 本批合同：同行评审状态小节
        p = meta.get(pid) or {}
        if p.get("peer_reviewed") is not True and "版本与同行评审状态" not in txt["pass3.md"]:
            problems.append(f"{pid}: peer_reviewed 非 true，pass3 缺「版本与同行评审状态」")
        # 本批合同：归属级别
        if p and p.get("attribution_level") != "department" and "归属仅到院系/医院级" not in txt["verdict.md"]:
            problems.append(f"{pid}: 归属非 department，verdict 缺「归属仅到院系/医院级」")
        if "无法核实" not in txt["verdict.md"]:
            problems.append(f"{pid}: verdict 缺「无法核实」清单")
        # 三遍重复度
        s12 = sim(txt["pass1.md"], txt["pass2.md"])
        s13 = sim(txt["pass1.md"], txt["pass3.md"])
        s23 = sim(txt["pass2.md"], txt["pass3.md"])
        dup = max(s12, s13, s23)
        if dup > args.sim_threshold:
            problems.append(f"{pid}: 三遍相似度过高 {dup:.2f}")
        chars = {f: len(re.findall(r"[\u4e00-\u9fff]", t)) for f, t in txt.items()}
        rows.append({"pid": pid, "source": src, "chars": chars,
                     "sim": [round(s12, 3), round(s13, 3), round(s23, 3)],
                     "max_sim": round(dup, 3)})

    print(json.dumps({"checked": len(rows), "problems": problems}, ensure_ascii=False, indent=1))
    avg = sum(sum(r["chars"].values()) for r in rows) / max(1, len(rows))
    print(f"平均字数 {avg:.0f}；最高相似度 {max([r['max_sim'] for r in rows] or [0]):.2f}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
