"""方法学审计：编码表构建、校验、统计与论文表格生成。

本脚本是 papers/audit_report_quality/audit.md 的唯一数字来源。所有表与统计量均可由
下列命令复现（在仓库根目录执行）：

  python3 scripts/audit_report_quality.py packets            # 生成编码包 .work/audit_packets/
  python3 scripts/audit_report_quality.py validate           # 校验 coding.csv 的逐字引用与覆盖率
  python3 scripts/audit_report_quality.py stats --json papers/audit_report_quality/stats.json
  python3 scripts/audit_report_quality.py tables             # 生成 audit.md 用的 markdown 表
  python3 scripts/audit_report_quality.py docx               # 生成 audit.docx

口径说明：
- 总体 = 仓库中存在 critiques/<pid>/verdict.md 的全部篇目（快照见 population.csv 的 n）；
- 编码 = 每篇「三条最要害的问题」各一条，编码表见 codebook.md；
- 统计检验只在期望频数 ≥5 时做卡方，否则记「样本不足，未检验」，不硬报 p 值；
- 多重比较用 Benjamini-Hochberg 控制 FDR，结果标注为探索性。
"""
import argparse
import csv
import json
import os
import re
import sys
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "papers", "audit_report_quality")
CRIT = os.path.join(ROOT, "critiques")
TXT = os.path.join(CRIT, "_texts")
PACKETS = os.path.join(ROOT, ".work", "audit_packets")

CODES = {
    "C1": "样本量与效能、分析单位",
    "C2": "对照与比较条件缺失",
    "C3": "统计方法与推断误用",
    "C4": "因果与推广表述越界",
    "C5": "图表、数值与正文不符",
    "C6": "终点、切点与分组定义",
    "C7": "可复现性细节缺失",
    "C8": "报告规范、伦理与引用",
    "C0": "其他/未归类",
}
RATING_ORDER = {"低": 0, "中偏低": 1, "中": 2, "中偏高": 3, "高": 4}

# 审计快照：正文数字冻结在 v1（643 篇）。后续批次会让分母变大，那属于第二版，
# 不在本版悄悄改数。任何一次重跑都会把「当前 HEAD」与「冻结基线」一并写进结果文件头。
FROZEN = {"version": "v1", "n_papers": 643, "baseline_commit": "a1c99a1"}


def git_head():
    import subprocess
    try:
        return subprocess.check_output(["git", "rev-parse", "--short", "HEAD"],
                                       cwd=ROOT, text=True).strip()
    except Exception:
        return "unknown"


def snapshot_block(n_papers, n_codings):
    """结果文件头：这一版对应多少篇、多少条编码、基线 commit 与当前 commit。"""
    return {"audit_version": FROZEN["version"],
            "n_papers": n_papers,
            "n_codings": n_codings,
            "baseline_commit": FROZEN["baseline_commit"],
            "current_head": git_head(),
            "matches_frozen": n_papers == FROZEN["n_papers"],
            "note": ("数字冻结于 v1 快照；篇数不等于 %d 说明批判语料已增长，"
                     "须出第二版而非沿用本版比例" % FROZEN["n_papers"])}


def load_population():
    fp = os.path.join(OUT, "population.csv")
    return list(csv.DictReader(open(fp, encoding="utf-8-sig")))


def cmd_merge(args):
    """把 coding_XX.csv 按包序合并为 coding.csv（不含 coding_overlap.csv）。"""
    import glob
    files = sorted(f for f in glob.glob(os.path.join(OUT, "coding_[0-9][0-9].csv")))
    rows = []
    for fp in files:
        rows += [r for r in csv.DictReader(open(fp, encoding="utf-8-sig")) if r.get("pid")]
    rows.sort(key=lambda r: (r["pid"], r["code"]))
    fp = os.path.join(OUT, "coding.csv")
    w = csv.DictWriter(open(fp, "w", encoding="utf-8-sig", newline=""),
                       fieldnames=["pid", "code", "locator", "quote"])
    w.writeheader()
    w.writerows(rows)
    print(f"合并 {len(files)} 个分片，{len(rows)} 行 → {os.path.relpath(fp, ROOT)}")


def cmd_kappa(args):
    """独立第二编码的一致性。

    口径：按「篇 × 编码」的二分判断对齐（该篇是否出现该编码），而不是按篇内第 i 条
    对齐——两名编码者对三条问题的排序并不相同，按序号对齐会把顺序差异误记为分类分歧。
    """
    a = list(csv.DictReader(open(os.path.join(OUT, "coding.csv"), encoding="utf-8-sig")))
    b = list(csv.DictReader(open(os.path.join(OUT, "coding_overlap.csv"), encoding="utf-8-sig")))
    set_a, set_b = defaultdict(list), defaultdict(list)
    for r in a:
        set_a[r["pid"]].append(r["code"])
    for r in b:
        set_b[r["pid"]].append(r["code"])
    codes = [c for c in CODES if c != "C0"]
    pairs = []
    for pid in set_b:
        ca, cb = Counter(set_a[pid]), Counter(set_b[pid])
        for c in codes:
            pairs.append((ca[c] > 0, cb[c] > 0))
    n = len(pairs)
    po = sum(1 for x, y in pairs if x == y) / n
    pa = sum(1 for x, _ in pairs if x) / n
    pb = sum(1 for _, y in pairs if y) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    kappa = (po - pe) / (1 - pe)
    jac = []
    for pid in set_b:
        A, B = Counter(set_a[pid]), Counter(set_b[pid])
        jac.append(sum((A & B).values()) / max(1, sum((A | B).values())))
    out = {"snapshot": snapshot_block(len(set_a), len(a)),
           "n_papers": len(set_b), "n_judgements": n,
           "agreement": round(po, 3), "kappa": round(kappa, 3),
           "multiset_jaccard_mean": round(sum(jac) / len(jac), 3),
           "papers_with_any_overlap": round(
               sum(1 for p in set_b if set(set_a[p]) & set(set_b[p])) / len(set_b), 3)}
    json.dump(out, open(os.path.join(OUT, "kappa.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print(json.dumps(out, ensure_ascii=False))


def cmd_population(args):
    """重建审计总体：已批判篇目 × 学校/科室/年份/期刊/来源/评级。"""
    import glob
    import importlib.util
    spec = importlib.util.spec_from_file_location(
        "bp", os.path.join(ROOT, "profile", "build_profile.py"))
    bp = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(bp)
    meta = {}
    for fp in glob.glob(os.path.join(ROOT, "metadata", "papers_*.jsonl")):
        for line in open(fp, encoding="utf-8"):
            if not line.strip():
                continue
            d = json.loads(line)
            pid = str(d.get("pid") or "")
            if pid:
                meta.setdefault(pid, d)
    rows = []
    for pid in sorted(os.listdir(CRIT)):
        d = os.path.join(CRIT, pid)
        if not os.path.isdir(d) or pid.startswith("_"):
            continue
        if not os.path.exists(os.path.join(d, "verdict.md")):
            continue
        m = meta.get(pid, {})
        tf = os.path.join(TXT, pid + ".txt")
        year, source = "", "fulltext"
        if os.path.exists(tf):
            head = open(tf, encoding="utf-8").read(500)
            mm = re.search(r"JOURNAL:.*?\((\d{4})\)", head)
            if mm:
                year = int(mm.group(1))
            if re.search(r"SOURCE:\s*abstract", head):
                source = "abstract"
        _, rating = bp.parse_rating(open(os.path.join(d, "verdict.md"), encoding="utf-8").read())
        rows.append({"pid": pid,
                     "school": (m.get("institution") or m.get("unit") or "").strip(),
                     "dept": (m.get("department") or "").strip(),
                     "year": year, "journal": (m.get("journal") or "").strip(),
                     "attribution": (m.get("attribution_level") or "").strip(),
                     "source": source, "rating": rating})
    fp = os.path.join(OUT, "population.csv")
    w = csv.DictWriter(open(fp, "w", encoding="utf-8-sig", newline=""),
                       fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)
    print(f"总体 {len(rows)} 篇 → {os.path.relpath(fp, ROOT)}")
    print("按学校：", Counter(r["school"] for r in rows).most_common())
    print("按评级：", Counter(r["rating"] for r in rows).most_common())


def verdict_text(pid):
    return open(os.path.join(CRIT, pid, "verdict.md"), encoding="utf-8").read()


def key_problems(pid):
    """取「结论汇总」小节里编号 1./2./3. 的三条问题原句。

    各批次批判的小节标题并不统一（三条最要害的问题 / 三条核心问题 / 三条要害 /
    裸编号等），因此不锚标题文字，只在「## 结论汇总」到下一个二级标题之间取编号条目。
    """
    t = verdict_text(pid)
    m = re.search(r"##\s*结论汇总(.*?)(?=\n##\s)", t, re.S)
    seg = m.group(1) if m else t
    head = r"^\s*\d\s*[.、]?\s*(?:（第[一二三]遍）|\(第[一二三]遍\))?\s*"
    items = re.findall(head + r"(.+?)(?=" + head + r"|\Z)", seg, re.S | re.M)
    return [re.sub(r"\s+", " ", x).strip() for x in items][:3]


def cmd_packets(args):
    rows = load_population()
    os.makedirs(PACKETS, exist_ok=True)
    per = args.per or 54
    groups = [rows[i:i + per] for i in range(0, len(rows), per)]
    for gi, g in enumerate(groups, 1):
        lines = []
        for r in g:
            ks = key_problems(r["pid"])
            lines.append(f"### pid={r['pid']} | school={r['school']} | year={r['year']} | "
                         f"rating={r.get('rating', '')}")
            for i, k in enumerate(ks, 1):
                lines.append(f"{i}. {k[:420]}")
            lines.append("")
        fp = os.path.join(PACKETS, f"packet_{gi:02d}.txt")
        open(fp, "w", encoding="utf-8").write("\n".join(lines))
        print(f"{os.path.relpath(fp, ROOT)}  {len(g)} 篇")
    print(f"共 {len(groups)} 包，{len(rows)} 篇")


def norm(s):
    return re.sub(r"\s+", "", s)


def cmd_validate(args):
    rows = {r["pid"]: r for r in load_population()}
    fp = os.path.join(OUT, "coding.csv")
    if not os.path.exists(fp):
        print("缺 coding.csv")
        return 1
    data = list(csv.DictReader(open(fp, encoding="utf-8-sig")))
    bad = []
    per_pid = Counter()
    for i, r in enumerate(data, 2):
        pid = (r.get("pid") or "").strip()
        if pid not in rows:
            bad.append(f"第 {i} 行：pid {pid} 不在总体内")
            continue
        code = (r.get("code") or "").strip()
        if code not in CODES:
            bad.append(f"第 {i} 行：未知编码 {code!r}")
        q = (r.get("quote") or "").strip()
        if len(q) < 8:
            bad.append(f"第 {i} 行：引用过短 {q!r}")
        elif norm(q) not in norm(verdict_text(pid)):
            bad.append(f"第 {i} 行：引用在 verdict.md 中找不到 {pid} :: {q[:50]!r}")
        if not (r.get("locator") or "").strip():
            bad.append(f"第 {i} 行：缺 locator")
        per_pid[pid] += 1
    miss = [p for p in rows if per_pid[p] == 0]
    over = [p for p, n in per_pid.items() if n > 3]
    if miss:
        bad.append(f"{len(miss)} 篇无编码：{miss[:10]}")
    if over:
        bad.append(f"{len(over)} 篇超过 3 条：{over[:10]}")
    print(json.dumps({"rows": len(data), "papers": len(per_pid), "population": len(rows),
                      "problems": len(bad)}, ensure_ascii=False))
    for b in bad[:40]:
        print("  ✗", b)
    return 1 if bad else 0


def year_band(y):
    try:
        y = int(y)
    except (TypeError, ValueError):
        return "未知"
    if y <= 2020:
        return "≤2020"
    if y <= 2022:
        return "2021–2022"
    if y <= 2024:
        return "2023–2024"
    return "2025–2026"


def bh(pvals):
    """Benjamini-Hochberg q 值。"""
    idx = sorted(range(len(pvals)), key=lambda i: pvals[i])
    m = len(pvals)
    q = [0.0] * m
    prev = 1.0
    for rank, i in enumerate(reversed(idx), 1):
        k = m - rank + 1
        val = min(prev, pvals[i] * m / k)
        q[i] = val
        prev = val
    return q


def cmh_by_packet(data, rows, code, target="同济大学"):
    """按编码包分层的 Mantel–Haenszel 合并 OR 与 CMH 检验。

    目的：论文按 pid 排序切包，包即编码者；学校与包部分共线，故学校间粗率差不能直接
    归因于学校。分层后仍保留的关联才是「同一编码者内部」的差异。
    """
    import glob
    pk = {}
    for fp in sorted(glob.glob(os.path.join(PACKETS, "packet_*.txt"))):
        for pid in re.findall(r"### pid=(\d+)", open(fp, encoding="utf-8").read()):
            pk[pid] = os.path.basename(fp)
    hit = {r["pid"] for r in data if r["code"] == code}
    strata = defaultdict(lambda: [0, 0, 0, 0])
    for pid, name in pk.items():
        if pid not in rows:
            continue
        i = 0 if rows[pid]["school"] == target else 1
        strata[name][i * 2 + (0 if pid in hit else 1)] += 1
    num = den = 0.0
    exp = var = 0.0
    used = 0
    for a, b, c, d in strata.values():
        n = a + b + c + d
        if n == 0 or a + b == 0 or c + d == 0:
            continue
        used += 1
        num += a * d / n
        den += b * c / n
        exp += (a + b) * (a + c) / n
        var += (a + b) * (c + d) * (a + c) * (b + d) / (n * n * (n - 1)) if n > 1 else 0
    if den == 0 or var == 0:
        return {"or": None, "p": None, "strata": used}
    obs = sum(a for a, b, c, d in strata.values())
    chi2 = (abs(obs - exp) - 0.5) ** 2 / var
    from scipy.stats import chi2 as chi2dist
    return {"or": round(num / den, 2), "p": round(float(chi2dist.sf(chi2, 1)), 6),
            "strata": used, "cmh_chi2": round(float(chi2), 2)}


def packet_range(data, rows):
    """按编码包（= 编码者）分组的各类比例区间，用于判断「学校差异」能否与「编码者差异」分离。"""
    import glob
    pk = {}
    for fp in sorted(glob.glob(os.path.join(PACKETS, "packet_*.txt"))):
        for pid in re.findall(r"### pid=(\d+)", open(fp, encoding="utf-8").read()):
            pk[pid] = os.path.basename(fp)
    if not pk:
        return {}
    out = {}
    for c in [c for c in CODES if c != "C0"]:
        rates = []
        for name in sorted(set(pk.values())):
            pids = [p for p, n in pk.items() if n == name and p in rows]
            if len(pids) < 10:
                continue
            hit = len({r["pid"] for r in data if r["code"] == c and r["pid"] in pids})
            rates.append(round(100 * hit / len(pids), 1))
        if rates:
            out[c] = {"min": min(rates), "max": max(rates), "n_units": len(rates)}
    return out


def cmd_stats(args):
    from scipy.stats import chi2_contingency
    rows = {r["pid"]: r for r in load_population()}
    data = list(csv.DictReader(open(os.path.join(OUT, "coding.csv"), encoding="utf-8-sig")))
    by_school = defaultdict(set)
    by_year = defaultdict(set)
    by_rating = defaultdict(set)
    code_count = Counter()
    for r in data:
        pid, code = r["pid"], r["code"]
        if pid not in rows:
            continue
        code_count[code] += 1
        by_school[(rows[pid]["school"], code)].add(pid)
        by_year[(year_band(rows[pid]["year"]), code)].add(pid)
        by_rating[(rows[pid].get("rating", ""), code)].add(pid)

    schools = [s for s, n in Counter(r["school"] for r in rows.values()).most_common() if n >= 50]
    n_school = Counter(r["school"] for r in rows.values())
    n_year = Counter(year_band(r["year"]) for r in rows.values())
    n_rating = Counter(r.get("rating", "") for r in rows.values())

    tests = []
    for code in [c for c in CODES if c != "C0"]:
        tab = [[len(by_school[(s, code)]), n_school[s] - len(by_school[(s, code)])] for s in schools]
        # 期望频数
        total = sum(sum(x) for x in tab)
        rowsum = [sum(x) for x in tab]
        colsum = [sum(x[j] for x in tab) for j in range(2)]
        exp = [[rowsum[i] * colsum[j] / total for j in range(2)] for i in range(len(tab))]
        min_exp = min(min(e) for e in exp)
        rec = {"code": code, "schools": schools, "table": tab, "min_expected": round(min_exp, 2)}
        if min_exp >= 5:
            chi2, p, dof, _ = chi2_contingency(tab)
            rec.update({"test": "chi2", "stat": round(float(chi2), 3), "dof": int(dof),
                        "p": round(float(p), 6)})
        else:
            rec.update({"test": "not_tested", "reason": "期望频数<5"})
        tests.append(rec)
    ps = [t["p"] for t in tests if "p" in t]
    qs = bh(ps) if ps else []
    k = 0
    for t in tests:
        if "p" in t:
            t["q"] = round(qs[k], 6)
            k += 1

    out = {
        "snapshot": snapshot_block(len(rows), len(data)),
        "n_papers": len(rows),
        "n_codings": len(data),
        "n_by_school": dict(n_school),
        "n_by_year_band": dict(n_year),
        "n_by_rating": dict(n_rating),
        "code_counts": {c: code_count[c] for c in CODES},
        "code_papers": {c: len({r["pid"] for r in data if r["code"] == c}) for c in CODES},
        "code_pct": {c: round(100 * len({r["pid"] for r in data if r["code"] == c}) / len(rows), 1)
                     for c in CODES},
        "multi_label_mean": round(len(data) / len(rows), 2),
        "school_tests": tests,
        "cmh_tongji": {c: cmh_by_packet(data, rows, c) for c in CODES if c != "C0"},
        "packet_rate_range": packet_range(data, rows),
        "abstract_only": sum(1 for r in rows.values() if r.get("source") == "abstract"),
        "dept_known": sum(1 for r in rows.values() if r["dept"]),
    }
    fp = args.json or os.path.join(OUT, "stats.json")
    json.dump(out, open(fp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(out["snapshot"],
              open(os.path.join(OUT, "snapshot.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    if not out["snapshot"]["matches_frozen"]:
        print(f"注意：当前语料 {len(rows)} 篇 ≠ 冻结快照 {FROZEN['n_papers']} 篇；"
              f"这些数字属第二版口径，不能与 v1 混用。")
    print(json.dumps({k: out[k] for k in ("n_papers", "n_codings", "code_counts",
                                         "multi_label_mean", "abstract_only")},
                     ensure_ascii=False, indent=1))
    for t in tests:
        if t["test"] == "chi2":
            print(f"  {t['code']} 学校间 χ²={t['stat']} dof={t['dof']} p={t['p']} q={t.get('q')}")
        else:
            print(f"  {t['code']} 学校间 未检验（{t['reason']}）")


def cmd_tables(args):
    rows = {r["pid"]: r for r in load_population()}
    data = [r for r in csv.DictReader(open(os.path.join(OUT, "coding.csv"), encoding="utf-8-sig"))
            if r["pid"] in rows]
    st = json.load(open(os.path.join(OUT, "stats.json"), encoding="utf-8"))
    snap = st.get("snapshot") or snapshot_block(st["n_papers"], st["n_codings"])
    head = (f"<!-- 审计快照 {FROZEN['version']}：{snap['n_papers']} 篇 / "
            f"{snap['n_codings']} 条编码；冻结基线 {snap['baseline_commit']}；"
            f"生成于 {snap['current_head']}；与冻结快照一致={snap['matches_frozen']} -->\n")
    lines = []
    # 表 1：编码频次（按篇去重；一篇可同时落多类，故各行之和不等于总篇数）
    lines.append("| 代码 | 缺陷类别 | 条数 | 涉及篇数 | 占 %d 篇的比例 |" % st["n_papers"])
    lines.append("|---|---|---:|---:|---:|")
    for c, name in CODES.items():
        npapers = len({r["pid"] for r in data if r["code"] == c})
        lines.append(f"| {c} | {name} | {st['code_counts'][c]} | {npapers} | "
                     f"{100 * npapers / st['n_papers']:.1f}% |")
    open(os.path.join(OUT, "table1_codes.md"), "w", encoding="utf-8").write(head + "\n".join(lines) + "\n")

    # 表 2：学校 × 编码（按篇去重）
    schools = [s for s, _ in Counter(r["school"] for r in rows.values()).most_common() if
               sum(1 for r in rows.values() if r["school"] == s) >= 50]
    hdr = "| 代码 | " + " | ".join(f"{s}（n={sum(1 for r in rows.values() if r['school'] == s)}）"
                                  for s in schools) + " |"
    lines = [hdr, "|---|" + "---:|" * len(schools)]
    for c in [c for c in CODES if c != "C0"]:
        cells = []
        for s in schools:
            n = len({r["pid"] for r in data if r["code"] == c and rows[r["pid"]]["school"] == s})
            base = sum(1 for r in rows.values() if r["school"] == s)
            cells.append(f"{n}（{100 * n / base:.1f}%）")
        lines.append(f"| {c} | " + " | ".join(cells) + " |")
    open(os.path.join(OUT, "table2_school.md"), "w", encoding="utf-8").write(head + "\n".join(lines) + "\n")

    # 表 3：年份带 × 编码（按篇去重）
    bands = ["≤2020", "2021–2022", "2023–2024", "2025–2026", "未知"]
    hdr = "| 代码 | " + " | ".join(f"{b}（n={sum(1 for r in rows.values() if year_band(r['year']) == b)}）"
                                  for b in bands) + " |"
    lines = [hdr, "|---|" + "---:|" * len(bands)]
    for c in [c for c in CODES if c != "C0"]:
        cells = []
        for b in bands:
            n = len({r["pid"] for r in data
                     if r["code"] == c and year_band(rows[r["pid"]]["year"]) == b})
            base = sum(1 for r in rows.values() if year_band(r["year"]) == b) or 1
            cells.append(f"{n}（{100 * n / base:.1f}%）")
        lines.append(f"| {c} | " + " | ".join(cells) + " |")
    open(os.path.join(OUT, "table3_year.md"), "w", encoding="utf-8").write(head + "\n".join(lines) + "\n")

    # 表 4：逐类实例（每类 3 条，按评级严重度取）
    buckets = defaultdict(list)
    for r in data:
        buckets[r["code"]].append(r)
    lines = ["| 代码 | 篇目（pid） | 学校 / 年份 | 位置 | 原文摘录（逐字） |", "|---|---|---|---|---|"]
    for c in CODES:
        if c == "C0":
            continue
        items = sorted(buckets.get(c, []), key=lambda r: (
            RATING_ORDER.get(rows[r["pid"]].get("rating", ""), 9), r["pid"]))[:3]
        for r in items:
            p = rows[r["pid"]]
            q = r["quote"].replace("|", "｜")
            lines.append(f"| {c} | {r['pid']} | {p['school']} / {p['year'] or '未知'} | "
                         f"{r['locator']} | {q} |")
    open(os.path.join(OUT, "table4_examples.md"), "w", encoding="utf-8").write(head + "\n".join(lines) + "\n")
    print("已写 table1_codes.md table2_school.md table3_year.md table4_examples.md")


def cmd_docx(args):
    sys.path.insert(0, OUT)
    import build_audit_docx
    build_audit_docx.build(os.path.join(OUT, "audit.md"), os.path.join(OUT, "audit.docx"))
    print("已写 audit.docx")


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("population").set_defaults(func=cmd_population)
    sub.add_parser("merge").set_defaults(func=cmd_merge)
    sub.add_parser("kappa").set_defaults(func=cmd_kappa)
    p = sub.add_parser("packets")
    p.add_argument("--per", type=int, default=54)
    p.set_defaults(func=cmd_packets)
    sub.add_parser("validate").set_defaults(func=cmd_validate)
    s = sub.add_parser("stats")
    s.add_argument("--json", default="")
    s.set_defaults(func=cmd_stats)
    sub.add_parser("tables").set_defaults(func=cmd_tables)
    sub.add_parser("docx").set_defaults(func=cmd_docx)
    a = ap.parse_args()
    sys.exit(a.func(a) or 0)


if __name__ == "__main__":
    main()
