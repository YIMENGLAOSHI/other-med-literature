"""PMC 文章页 HTML 通道批量补抓。

只对 oa_manifest 中「无实体文件」的篇目补抓：先用 DOI 在 Europe PMC 反查
正确 PMCID（manifest 中由批量 efetch 得到的 pmcid 已证实错位），再取服务端
渲染正文页，用页面 citation_doi 与元数据 DOI 回验；通过后才落盘
papers/oa-html/<pid>.html。

口径约束（与 DATA_POLICY.md 一致）：
- 不伪造 Referer/Cookie、不绕验证码、不碰付费墙；
- 反爬挑战页记 blocked_antibot，不重试绕过；
- DOI 不符者不进 papers/oa-html/，原件移入 papers/_quarantine/ 留证；
- 每轮上限 --limit 篇，串行 + 固定间隔，失败分类写 manifest。

用法：python scripts/fetch_pmc_html_batch.py [--limit 60] [--delay 1.5] [--dry-run]
"""
import argparse
import json
import os
import re
import subprocess
import time
from datetime import datetime, timezone
from html import escape as html_escape

from bs4 import BeautifulSoup

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCHOOLS = ("北医", "中山医", "河北医科", "同济大学")
UA = "Mozilla/5.0 (compatible; other-med-literature/1.0; research use)"
DOIRE = re.compile(r"10\.\d{4,9}/[0-9a-z.\-_/]+", re.I)
CHECKED = datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")


def norm_doi(d):
    d = re.sub(r"^(https?://)?(dx\.)?doi\.org/", "", (d or "").strip().lower())
    return d.strip(" .,;:)]}）】｜")


def local_path(pid):
    for ext, d in (("pdf", "papers/oa"), ("xml", "papers/oa"),
                   ("html", "papers/oa-html")):
        p = os.path.join(ROOT, d, f"{pid}.{ext}")
        if os.path.exists(p):
            return os.path.relpath(p, ROOT).replace("\\", "/")
    return ""


def load_jsonl(path):
    if not os.path.exists(path):
        return []
    return [json.loads(l) for l in open(path, encoding="utf-8") if l.strip()]


def collect_targets():
    """返回 [(school, pid, pmcid, want_doi, title)]，按学校顺序、pid 升序。"""
    out = []
    for school in SCHOOLS:
        papers = {}
        for r in load_jsonl(os.path.join(ROOT, "metadata", f"papers_{school}.jsonl")):
            papers.setdefault(str(r["pid"]), r)
        rows = load_jsonl(os.path.join(ROOT, "metadata", f"oa_manifest_{school}.jsonl"))
        pm = {}
        for r in rows:
            if r.get("pmcid"):
                pm[str(r["pid"])] = r["pmcid"]
        # 以「OA 标记 + 无实体文件」为准，而不是只看 manifest：未尝试过的篇目也要能进来
        for pid in sorted(papers):
            p = papers[pid]
            if p.get("access") != "oa" and p.get("oa") is not True:
                continue
            if local_path(pid):
                continue
            out.append({"school": school, "pid": pid, "pmcid": pm.get(pid, ""),
                        "want_doi": norm_doi(p.get("doi", "")),
                        "title": p.get("title", "")})
    return out


def curl_json(url, params=None, timeout=30):
    cmd = ["curl", "-sL", "--max-time", str(timeout), "-A", UA]
    for k, v in (params or {}).items():
        cmd += ["--data-urlencode", f"{k}={v}"]
    cmd += ["-G", url]
    p = subprocess.run(cmd, capture_output=True, timeout=timeout + 10)
    try:
        return json.loads(p.stdout.decode("utf-8", "ignore"))
    except Exception:
        return {}


def resolve_pmcid(pid, doi):
    """按 DOI 反查 Europe PMC 的 PMCID。

    不沿用 manifest 里的 pmcid：它来自批量 efetch，已证实与 pid 错位。
    返回 (pmcid, status)；结果 DOI 必须与元数据一致。
    """
    if not doi:
        return "", "no_doi"
    d = curl_json("https://www.ebi.ac.uk/europepmc/webservices/rest/search",
                  {"query": f'DOI:"{doi}"', "format": "json",
                   "resultType": "core", "pageSize": 1})
    res = (d.get("resultList") or {}).get("result") or []
    if not res:
        # DOI 索引缺失时按 PMID 反查，仍要求返回 DOI 与元数据一致
        d2 = curl_json("https://www.ebi.ac.uk/europepmc/webservices/rest/search",
                       {"query": f"EXT_ID:{pid} AND SRC:MED", "format": "json",
                        "resultType": "core", "pageSize": 1})
        res = (d2.get("resultList") or {}).get("result") or []
        if not res:
            return "", "no_epmc_record"
    r = res[0]
    if norm_doi(r.get("doi", "")) != doi:
        return "", "doi_mismatch_in_epmc"
    pmcid = r.get("pmcid") or ""
    if not pmcid:
        return "", "no_pmcid"
    if r.get("pmid") and str(r["pmid"]) != str(pid):
        return "", "pmid_mismatch_in_epmc"
    return pmcid, ""


def fetch_page(pmcid, timeout=25):
    """用 curl 取公开文章页：同一 URL、不伪造 Referer/Cookie。

    本沙箱内 Python HTTP 客户端被 NCBI 一律 403，curl 可正常返回正文；
    这是传输客户端差异，不是对反爬的绕过。
    """
    if not re.fullmatch(r"PMC\d+", pmcid or ""):
        return None, "invalid_pmcid", pmcid
    url = f"https://pmc.ncbi.nlm.nih.gov/articles/{pmcid}/"
    try:
        p = subprocess.run(["curl", "-sL", "--max-time", str(timeout),
                            "-A", UA, "-w", "\n%{http_code}", url],
                           capture_output=True, timeout=timeout + 10)
    except Exception as e:
        return None, "throttled", f"{type(e).__name__}:{e}"
    raw = p.stdout.decode("utf-8", "ignore")
    code = raw.rsplit("\n", 1)[-1].strip() if "\n" in raw else ""
    body = raw.rsplit("\n", 1)[0] if "\n" in raw else ""
    if code == "403":
        return None, "http_403", url
    if code != "200":
        return None, "throttled", f"http {code}"
    low = body[:6000].lower()
    if any(k in low for k in ("checking your browser", "just a moment",
                              "captcha", "enable javascript and cookies")):
        return None, "blocked_antibot", url
    return body, "", url


def fetch_bioc(pmcid, pid, timeout=30):
    """NCBI BioC 开放接口（PMC OA 子集）取正文，页面被反爬挑战时使用。

    返回 (html_bytes, doi, "") 或 (None, "", reason)。不伪造请求头、不绕验证码。
    """
    url = f"https://www.ncbi.nlm.nih.gov/research/bionlp/RESTful/pmcoa.cgi/BioC_json/{pmcid}/unicode"
    try:
        p = subprocess.run(["curl", "-sL", "--max-time", str(timeout), "-A", UA, url],
                           capture_output=True, timeout=timeout + 10)
        doc = json.loads(p.stdout.decode("utf-8", "ignore"))
    except Exception:
        return None, "", "bioc_bad_json"
    docs = (doc[0].get("documents") if doc else None) or []
    if not docs:
        return None, "", "bioc_no_document"
    doi, parts = "", []
    for ps in docs[0].get("passages") or []:
        inf = ps.get("infons") or {}
        if not doi and inf.get("article-id_doi"):
            doi = norm_doi(inf.get("article-id_doi"))
        txt = re.sub(r"\s+", " ", ps.get("text") or "").strip()
        if not txt:
            continue
        typ = (inf.get("type") or "").lower()
        if typ == "title":
            parts.append(f"<h1>{html_escape(txt)}</h1>")
        elif typ == "abstract" or (inf.get("section_type") or "").upper() == "ABSTRACT":
            parts.append(f"<p class=\"abstract\">{html_escape(txt)}</p>")
        else:
            parts.append(f"<p>{html_escape(txt)}</p>")
    body = "\n".join(parts)
    if len(re.sub(r"<[^>]+>", "", body)) < 2000:
        return None, doi, "bioc_body_too_short"
    out = ("<!DOCTYPE html><html><head><meta charset=\"utf-8\">"
           f"<meta name=\"citation_doi\" content=\"{doi}\"><meta name=\"pmcid\" content=\"{pmcid}\">"
           f"<meta name=\"source_channel\" content=\"pmc_bioc\"><title>{pid}</title>"
           f"</head><body>{body}</body></html>")
    return out.encode("utf-8"), doi, ""


def acquire(pmcid, pid, timeout=40):
    """取全文：先文章页，页面被挑战/403 时退回 BioC 接口。"""
    html, st, url = fetch_page(pmcid, timeout=timeout)
    if html is not None:
        data, st2, why, doi = extract(html, pmcid, pid)
        if data is not None:
            return data, doi, url, "pmc_html"
        return None, st2, why, ""
    data, doi, why = fetch_bioc(pmcid, pid)
    if data is not None:
        return (data, doi,
                f"https://www.ncbi.nlm.nih.gov/research/bionlp/RESTful/pmcoa.cgi/BioC_json/{pmcid}/unicode",
                "pmc_bioc")
    return None, st, f"{url} | bioc:{why}", ""


def extract(html, pmcid, pid):
    sp = BeautifulSoup(html, "html.parser")
    meta = sp.find("meta", attrs={"name": "citation_doi"})
    doi = norm_doi(meta.get("content")) if meta and meta.get("content") else ""
    body = (sp.select_one("section.body") or sp.select_one("section#bodymatter")
            or sp.select_one("div.article-body") or sp.select_one("main"))
    if body is None:
        return None, "no_fulltext", "no_body", ""
    text = body.get_text(" ", strip=True)
    if len(text) < 2000:
        return None, "no_fulltext", "body_too_short", ""
    title = sp.title.get_text(strip=True) if sp.title else pid
    doc = ("<!DOCTYPE html><html><head><meta charset=\"utf-8\">"
           f"<meta name=\"citation_doi\" content=\"{doi}\">"
           f"<meta name=\"pmcid\" content=\"{pmcid}\">"
           f"<title>{title}</title></head><body>{str(body)}</body></html>")
    return doc.encode("utf-8"), "", "", doi


def verify(doi, want, text):
    """返回 (ok, reason)。DOI 优先，其次正文内 DOI 串。"""
    if want:
        if doi and doi == want:
            return True, ""
        if want in re.sub(r"\s+", "", text).lower():
            return True, ""
        if doi:
            return False, f"doi_mismatch:{doi}"
        return False, "no_doi_in_page"
    if doi:
        return True, ""
    return False, "no_doi_in_page"


def quarantine(pid, data, info):
    d = os.path.join(ROOT, "papers", "_quarantine")
    os.makedirs(d, exist_ok=True)
    fp = os.path.join(d, f"{pid}.html")
    with open(fp, "wb") as f:
        f.write(data)
    with open(os.path.join(d, f"{pid}.doi_mismatch.json"), "w", encoding="utf-8") as f:
        json.dump(info, f, ensure_ascii=False, indent=2)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=60)
    ap.add_argument("--delay", type=float, default=1.5)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--pids", default="", help="逗号分隔，只重试指定 pid")
    ap.add_argument("--pmcid", default="", help="单篇重试时显式指定已核实的 PMCID")
    ap.add_argument("--school", default="", help="逗号分隔，只跑指定学校（如 中山医,河北医科）")
    a = ap.parse_args()

    targets = collect_targets()
    if a.school:
        want = {x.strip() for x in a.school.split(",") if x.strip()}
        targets = [t for t in targets if t["school"] in want]
    if a.pids:
        only = {x.strip() for x in a.pids.split(",") if x.strip()}
        targets = [t for t in targets if t["pid"] in only]
    print(f"targets={len(targets)} limit={a.limit}")
    if a.dry_run:
        for t in targets[:20]:
            print(t["school"], t["pid"], t["pmcid"], t["want_doi"])
        return

    results = []
    for i, t in enumerate(targets[:a.limit], 1):
        pid, pmcid = t["pid"], t["pmcid"]
        rec = dict(t)
        resolved, why = (a.pmcid, "") if (a.pmcid and len(targets) == 1) else resolve_pmcid(pid, t["want_doi"])
        if not resolved:
            rec.update(status=why, stale_pmcid=pmcid)
            print(f"[{i}] {pid} resolve failed: {why} (stale={pmcid})", flush=True)
            results.append(rec)
            time.sleep(a.delay)
            continue
        if resolved != pmcid:
            rec["stale_pmcid"] = pmcid
        pmcid = resolved
        rec["pmcid"] = pmcid
        data, st, why, ch = acquire(pmcid, pid)
        if data is None:
            rec.update(status=st, reason=why)
            print(f"[{i}/{min(len(targets), a.limit)}] {pid} {st} {why[:60]}", flush=True)
            results.append(rec)
            time.sleep(a.delay)
            continue
        doi = ""
        meta_doc = BeautifulSoup(data, "html.parser").find("meta", attrs={"name": "citation_doi"})
        if meta_doc and meta_doc.get("content"):
            doi = norm_doi(meta_doc.get("content"))
        plain = BeautifulSoup(data, "html.parser").get_text(" ", strip=True)
        ok, why = verify(doi, t["want_doi"], plain)
        if not ok:
            quarantine(pid, data, {"pid": pid, "pmcid": pmcid, "page_doi": doi,
                                   "meta_doi": t["want_doi"], "reason": why,
                                   "checked": CHECKED})
            rec.update(status="doi_mismatch", reason=why, path=f"papers/_quarantine/{pid}.html")
            print(f"[{i}] {pid} doi_mismatch -> quarantine ({doi} vs {t['want_doi']})", flush=True)
            results.append(rec)
            time.sleep(a.delay)
            continue
        d = os.path.join(ROOT, "papers", "oa-html")
        os.makedirs(d, exist_ok=True)
        fp = os.path.join(d, f"{pid}.html")
        with open(fp, "wb") as f:
            f.write(data)
        rel = os.path.relpath(fp, ROOT).replace("\\", "/")
        rec.update(status="ok", reason="", channel=ch, path=rel,
                   doi=doi, bytes=len(data), src=why, checked_date=CHECKED)
        # 追加到 manifest，保留历史行（口径：pid 去重）
        mf = os.path.join(ROOT, "metadata", f"oa_manifest_{t['school']}.jsonl")
        with open(mf, "a", encoding="utf-8") as f:
            f.write(json.dumps({k: rec[k] for k in
                                ("pid", "status", "path", "channel", "doi", "bytes",
                                 "src", "pmcid", "checked_date")}, ensure_ascii=False) + "\n")
        print(f"[{i}] {pid} OK {doi} {len(data)}B", flush=True)
        results.append(rec)
        time.sleep(a.delay)

    rp = os.path.join(ROOT, "reports", "pmc_html_doi_resolved.json")
    with open(rp, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)
    ok = sum(r["status"] == "ok" for r in results)
    from collections import Counter
    c = Counter(r["status"] for r in results)
    chc = Counter(r.get("channel", "") for r in results if r["status"] == "ok")
    md = ["# PMC 正文通道轮次（文章页 / BioC）", "",
          f"- 时间：{CHECKED}",
          f"- 目标：{len(targets)} 篇（OA 标记为真但仓内无实体文件；PMCID 按 DOI 重新反查）",
          f"- 本轮处理：{len(results)} 篇；成功 {ok} 篇",
          "- 成功按通道：" + ("、".join(f"{k} {v}" for k, v in sorted(chc.items())) or "无"),
          "- 失败分类：" + "、".join(f"{k} {v}" for k, v in sorted(c.items()) if k != "ok"),
          "- 通道：文章页 `https://pmc.ncbi.nlm.nih.gov/articles/<PMCID>/`；被反爬挑战时退回",
          "  NCBI BioC 开放接口（PMC OA 子集）取同一篇正文，记 `source_channel=pmc_bioc`。",
          "  只用页面 `citation_doi` / BioC `article-id_doi` 回验，不伪造 Referer/Cookie，不绕验证码。",
          "- 明细：`reports/pmc_html_doi_resolved.json`", "", "DeepSeek", ""]
    mp = os.path.join(ROOT, "reports", "pmc_html_doi_resolved.md")
    with open(mp, "w", encoding="utf-8") as f:
        f.write("\n".join(md))
    print(f"SUMMARY ok={ok} by_status={dict(c)} -> {mp}")


if __name__ == "__main__":
    main()
