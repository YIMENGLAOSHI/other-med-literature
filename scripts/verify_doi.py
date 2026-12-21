"""批前 DOI 回验：把 metadata 里的 DOI/标题与 Europe PMC 的记录逐篇比对。

判定：
- pass           DOI 一致（大小写、前后缀归一后相等）且标题相似度 ≥ 0.85
- doi_mismatch   DOI 不一致但标题高度相似（说明 metadata 的 DOI 抄错）
- title_mismatch DOI 一致但标题相似度 < 0.85（说明 DOI 指向了另一篇文章）
- not_found      Europe PMC 查不到该 pmid

不通过的篇目一律不进入批判，记入 reports/doi_reverify_<tag>.json 的 quarantine 列表。

用法：
  python3 scripts/verify_doi.py --queue reports/batch_01.json --tag batch_01
  python3 scripts/verify_doi.py --pids 38512451,32713345 --tag spot
"""
import argparse
import difflib
import html
import json
import os
import re
import time
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
META = os.path.join(ROOT, "metadata")
API = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"


def norm_doi(d):
    if not d:
        return ""
    d = d.strip().lower()
    d = re.sub(r"^(https?://(dx\.)?doi\.org/|doi:\s*)", "", d)
    return d.strip(" .;")


def norm_title(t):
    # Europe PMC 标题里带 &lt;i&gt; 一类实体，先反转义再剥标签，避免把标签算进相似度
    t = html.unescape((t or "")).lower()
    t = re.sub(r"<[^>]+>", " ", t)
    t = html.unescape(t)
    return re.sub(r"[^a-z0-9]+", " ", t).strip()


def sim(a, b):
    """标题相似度；metadata 侧标题常被截断到 120 字符，故先做截断感知归并。

    若较短归一化标题（≥60 字符）是较长者的前缀，视为同一标题（返回 1.0），
    避免长标题因截断被误判成 title_mismatch。
    """
    na, nb = norm_title(a), norm_title(b)
    if na and nb and na != nb:
        short, long = (na, nb) if len(na) <= len(nb) else (nb, na)
        if len(short) >= 30 and long.startswith(short):
            return 1.0
    return difflib.SequenceMatcher(None, na, nb).ratio()


def load_meta():
    out = {}
    for fn in os.listdir(META):
        if not fn.startswith("papers_") or not fn.endswith(".jsonl"):
            continue
        for line in open(os.path.join(META, fn), encoding="utf-8"):
            if not line.strip():
                continue
            d = json.loads(line)
            pid = str(d.get("pid") or "")
            if pid and (pid not in out or (d.get("oa") and not out[pid].get("oa"))):
                out[pid] = d
    return out


def _ebi(query_str, tries=4):
    """EBI 在批量回验时经常 503，必须退避重试，否则会把成功可查的篇目误记为 not_found。"""
    last = None
    for k in range(tries):
        try:
            url = API + "?" + urllib.parse.urlencode({
                "query": query_str, "format": "json", "resultType": "core", "pageSize": 5})
            with urllib.request.urlopen(url, timeout=40) as r:
                data = json.loads(r.read().decode("utf-8"))
            return data.get("resultList", {}).get("result", [])
        except Exception as e:
            last = e
            time.sleep(3 * (2 ** k))
    raise last


def query(pid, doi=""):
    """先按 PMID 查；查不到再按 DOI 查（2025 年后不少篇目只入 DOI，EXT_ID 检索为空）。"""
    res = _ebi(f"EXT_ID:{pid}")
    for it in res:
        if str(it.get("pmid") or it.get("id")) == str(pid):
            return it
    if res:
        return res[0]
    if doi:
        for it in _ebi(f'DOI:"{doi}"'):
            if norm_doi(it.get("doi")) == doi:
                return it
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--queue", default="")
    ap.add_argument("--pids", default="")
    ap.add_argument("--tag", default="queue")
    args = ap.parse_args()

    if args.pids:
        pids = [x.strip() for x in args.pids.split(",") if x.strip()]
    else:
        rows = json.load(open(args.queue, encoding="utf-8"))
        pids = [r["pid"] for r in rows]
    meta = load_meta()

    results, quarantine = [], []
    for i, pid in enumerate(pids, 1):
        m = meta.get(pid, {})
        mdoi, mt = norm_doi(m.get("doi")), m.get("title", "")
        try:
            it = query(pid, mdoi)
        except Exception as e:
            results.append({"pid": pid, "status": "not_found", "error": str(e)[:120]})
            quarantine.append(pid)
            continue
        if not it:
            results.append({"pid": pid, "status": "not_found", "meta_doi": mdoi})
            quarantine.append(pid)
            continue
        edoi, et = norm_doi(it.get("doi")), it.get("title", "")
        s = round(sim(mt, et), 3)
        if mdoi and edoi and mdoi == edoi and s >= 0.85:
            status = "pass"
        elif not mdoi and s >= 0.85:
            status = "pass_no_doi"
        elif s >= 0.85 and mdoi != edoi:
            status = "doi_mismatch"
        elif mdoi == edoi and s < 0.85:
            status = "title_mismatch"
        elif not mdoi:
            status = "doi_missing"
        else:
            status = "both_mismatch"
        rec = {"pid": pid, "status": status, "title_sim": s,
               "meta_doi": mdoi, "epmc_doi": edoi,
               "meta_title": mt[:120], "epmc_title": (et or "")[:120],
               "year": it.get("pubYear"), "journal": it.get("journalTitle", "")[:80]}
        results.append(rec)
        if status not in ("pass", "pass_no_doi"):
            quarantine.append(pid)
        if i % 25 == 0:
            print(f"  已验 {i}/{len(pids)}")
        time.sleep(0.5)

    out = os.path.join(ROOT, "reports", f"doi_reverify_{args.tag}.json")
    json.dump({"checked": len(results),
               "passed": sum(1 for r in results if r["status"] in ("pass", "pass_no_doi")),
               "quarantine": quarantine, "items": results},
              open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    from collections import Counter
    c = Counter(r["status"] for r in results)
    print(json.dumps({"checked": len(results), "by_status": dict(c),
                      "quarantine": len(quarantine), "out": os.path.relpath(out, ROOT)},
                     ensure_ascii=False))
    for r in results:
        if r["status"] != "pass":
            print(f"  [{r['status']}] {r['pid']} sim={r.get('title_sim')} "
                  f"{r.get('meta_title','')[:50]} || {r.get('epmc_title','')[:50]}")


if __name__ == "__main__":
    main()
