"""OA 全文抓取（并发版）：批量取 pmcid → 并发抓 JATS/XML → PDF 兜底。

用法：python scripts/fetch_oa2.py 北医
输出：papers/oa/、metadata/oa_manifest_<校>.jsonl、critiques/_texts/、critiques/_batches/
失败分类：no_fulltext / xml_http_404 / pdf_not_pdf / timeout / other
"""
import hashlib
import io
import tarfile
import json
import os
import re
import subprocess
import sys
import time
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor

import requests
from bs4 import BeautifulSoup

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from common import UA  # noqa: E402

EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
EPMC = "https://www.ebi.ac.uk/europepmc/webservices/rest"


def load(p):
    return [json.loads(l) for l in open(os.path.join(ROOT, p), encoding="utf-8") if l.strip()]


def sess():
    s = requests.Session()
    s.headers.update({"User-Agent": UA})
    return s


def pmcids(pmids, s):
    """每 50 个一批 efetch，取 PMC id。"""
    out = {}
    for i in range(0, len(pmids), 50):
        chunk = pmids[i:i + 50]
        for attempt in range(2):
            try:
                r = s.post(f"{EUTILS}/efetch.fcgi",
                           data={"db": "pubmed", "id": ",".join(chunk), "retmode": "xml"}, timeout=40)
                if r.status_code != 200:
                    continue
                root = ET.fromstring(r.content)
                for art in root.iter("PubmedArticle"):
                    pmid = art.findtext(".//PMID") or ""
                    # 只认 PubmedData/ArticleIdList，不能扫全树：ReferenceList 里也有 <ArticleId>，
                    # 会把参考文献的 PMC id 覆盖成本文 PMCID（曾导致整批取到别人的全文）
                    for aid in art.findall("./PubmedData/ArticleIdList/ArticleId"):
                        if aid.get("IdType") == "pmc":
                            out[pmid] = (aid.text or "").strip()
                break
            except Exception:
                time.sleep(1.2)
    return out


COOL = 1800  # EBI 冷却 30 分钟
EBIF = os.path.join(ROOT, ".work", "ebi_cooldown.json")


def load_cool():
    try:
        return json.load(open(EBIF, encoding="utf-8"))
    except Exception:
        return {"until": 0.0, "fails": 0, "last_probe": 0.0}


def save_cool(d):
    os.makedirs(os.path.dirname(EBIF), exist_ok=True)
    json.dump(d, open(EBIF, "w", encoding="utf-8"), ensure_ascii=False)


EBIFLAG = {"probe": False}
EMAIL = "research@example.org"


def fetch_one(p, pmcid, d):
    pid = str(p["pid"])
    for ext in ("xml", "pdf"):
        fp = os.path.join(d, f"{pid}.{ext}")
        if os.path.exists(fp):
            return {"pid": pid, "path": os.path.relpath(fp, ROOT), "content_type": ext,
                    "bytes": os.path.getsize(fp), "status": "ok", "src": "resume"}
    hfp = os.path.join(ROOT, "papers", "oa-html", f"{pid}.html")
    if os.path.exists(hfp):
        return {"pid": pid, "path": os.path.relpath(hfp, ROOT), "content_type": "html",
                "bytes": os.path.getsize(hfp), "status": "ok", "src": "resume"}
    if not pmcid:
        return {"pid": pid, "status": "no_fulltext", "reason": "no_pmcid"}
    s = sess()
    u = f"{EPMC}/{pmcid}/fullTextXML"
    st_cool = load_cool()
    cooling = time.time() < st_cool.get("until", 0)
    if cooling:
        attempt_range = []          # 冷却期内一个请求都不发
    elif st_cool.get("fails", 0) >= 3 and not EBIFLAG["probe"]:
        EBIFLAG["probe"] = True     # 冷却到期：只放行一次单篇探测
        attempt_range = range(1)
    else:
        attempt_range = range(3)
    for attempt in attempt_range:
        try:
            r = s.get(u, timeout=15)
            if r.status_code == 200 and b"<article" in r.content[:4000]:
                save_cool({"until": 0.0, "fails": 0, "last_probe": time.time()})
                fp = os.path.join(d, pid + ".xml")
                open(fp, "wb").write(r.content)
                return {"pid": pid, "path": os.path.relpath(fp, ROOT), "content_type": "xml",
                        "bytes": len(r.content), "status": "ok", "src": u, "channel": "ebi"}
            if r.status_code == 403:
                return {"pid": pid, "status": "http_403", "reason": u}
            if r.status_code == 404:
                break
        except Exception:
            st_cool["fails"] = st_cool.get("fails", 0) + 1
            st_cool["last_probe"] = time.time()
            if st_cool["fails"] >= 3:
                st_cool["until"] = time.time() + COOL
            save_cool(st_cool)
            if st_cool.get("until", 0) > time.time():
                break
        time.sleep(3 if attempt == 0 else (6 if attempt == 1 else 12))
    # 通道 2：NCBI PMC efetch（与 EBI 同一全文库，但走 eutils 主机，EBI 限流时可继续取）
    if pmcid:
        got, st, why = fetch_ncbi_pmc(pmcid, pid, d)
        if got:
            kind, fp, data, href = got
            return {"pid": pid, "path": os.path.relpath(fp, ROOT), "content_type": kind,
                    "bytes": len(data), "status": "ok", "src": href, "channel": "ncbi_pmc"}
    # 通道 3/4：Unpaywall → OpenAlex（机构仓库、Zenodo、Figshare 等）
    for fn, ch in ((unpaywall, "unpaywall"), (openalex, "openalex")):
        got = fn((p.get("doi") or "").strip(), pid, d, s)
        if got and got[1]:
            kind, fp, data = got[1]
            return {"pid": pid, "path": os.path.relpath(fp, ROOT), "content_type": kind,
                    "bytes": len(data), "status": "ok", "src": got[0], "channel": ch}
    # 通道 4：PMC OA Service
    got, st, why = fetch_pmc_oa(pmcid, pid, d)
    if got:
        kind, fp, data, href = got
        return {"pid": pid, "path": os.path.relpath(fp, ROOT), "content_type": kind,
                "bytes": len(data), "status": "ok", "src": href, "channel": "pmc_oa"}
    # 通道 5：PMC 文章页正文兜底（仅前面通道都失败时）
    dh = os.path.join(ROOT, "papers", "oa-html")
    os.makedirs(dh, exist_ok=True)
    got, st, why = fetch_pmc_html(pmcid, pid, dh)
    if got:
        kind, fp, data, doi, href = got
        return {"pid": pid, "path": os.path.relpath(fp, ROOT), "content_type": kind,
                "bytes": len(data), "status": "ok", "src": href, "channel": "pmc_html"}
    # 通道 6：出版社 PDF 兜底，9 秒超时；403 直接记，不重试、不伪装请求头
    try:
        u2 = f"https://europepmc.org/articles/{pmcid}?pdf=render"
        r = s.get(u2, timeout=9)
        if r.status_code == 200 and r.content[:5] == b"%PDF-":
            fp = os.path.join(d, pid + ".pdf")
            open(fp, "wb").write(r.content)
            return {"pid": pid, "path": os.path.relpath(fp, ROOT), "content_type": "pdf",
                    "bytes": len(r.content), "status": "ok", "src": u2, "channel": "publisher"}
        if r.status_code == 403:
            # 出版社拒绝：不伪造 Referer/Cookie 硬绕，如实记 http_403，等 EBI 恢复后补
            return {"pid": pid, "status": "http_403", "reason": u2}
        return {"pid": pid, "status": ("bad_bytes" if r.status_code == 200 else "throttled"),
                "reason": f"pdf http {r.status_code}"}
    except Exception as e:
        return {"pid": pid, "status": st or "throttled", "reason": why}


def try_url(url, pid, d, s):
    """下载原件，命中返回 (kind, path, bytes)；否则 None。单通道 8 秒。"""
    try:
        r = s.get(url, timeout=8, allow_redirects=True)
    except Exception:
        return None
    if r.status_code != 200 or len(r.content) < 1024:
        return None
    if r.content[:5] == b"%PDF-":
        fp = os.path.join(d, pid + ".pdf")
        open(fp, "wb").write(r.content)
        return ("pdf", fp, r.content)
    if b"<article" in r.content[:4000]:
        fp = os.path.join(d, pid + ".xml")
        open(fp, "wb").write(r.content)
        return ("xml", fp, r.content)
    return None


def unpaywall(doi, pid, d, s):
    if not doi:
        return None
    try:
        r = s.get(f"https://api.unpaywall.org/v2/{doi}", params={"email": EMAIL}, timeout=8)
        if r.status_code != 200:
            return None
        best = r.json().get("best_oa_location") or {}
        u = best.get("url_for_pdf") or best.get("url")
        return (u, try_url(u, pid, d, s)) if u else None
    except Exception:
        return None


def openalex(doi, pid, d, s):
    if not doi:
        return None
    try:
        r = s.get(f"https://api.openalex.org/works/doi:{doi}", timeout=8)
        if r.status_code != 200:
            return None
        u = ((r.json().get("best_oa_location") or {}).get("pdf_url"))
        return (u, try_url(u, pid, d, s)) if u else None
    except Exception:
        return None


def fetch_ncbi_pmc(pmcid, pid, d):
    """NCBI PMC 全文（eutils efetch db=pmc）：返回 (kind, path, bytes, url) 或 (None, status, reason)。

    与 EBI fullTextXML 同源，但走 eutils 主机；只在返回里含 <body 时认全文，
    后续仍走 verify() 的 DOI/标题回验，防止拿到勘误或他人文章。
    """
    s = sess()
    u = f"{EUTILS}/efetch.fcgi?db=pmc&id={pmcid}&retmode=xml"
    try:
        r = s.get(f"{EUTILS}/efetch.fcgi", params={"db": "pmc", "id": pmcid, "retmode": "xml"},
                  timeout=30)
    except Exception as e:
        return None, "throttled", type(e).__name__
    if r.status_code == 403:
        return None, "http_403", u
    if r.status_code != 200:
        return None, "throttled", f"http {r.status_code}"
    if b"<body" not in r.content:
        return None, "no_body", u
    fp = os.path.join(d, pid + ".xml")
    open(fp, "wb").write(r.content)
    return ("xml", fp, r.content, u), "ok", ""


def fetch_pmc_oa(pmcid, pid, d):
    """PMC OA Service：拿 tgz/pdf 链接并下载，返回 (kind, path, bytes, url) 或 (None, status, reason)."""
    s = sess()
    u = f"https://www.ncbi.nlm.nih.gov/pmc/utils/oa/oa.fcgi?id={pmcid}"
    try:
        r = s.get(u, timeout=5)
    except Exception as e:
        return None, "throttled", type(e).__name__
    if r.status_code == 403:
        return None, "http_403", u
    if r.status_code != 200:
        return None, "throttled", f"http {r.status_code}"
    links = re.findall(r'href="([^"]+)"[^>]*format="(pdf|tgz)"', r.text)
    if not links:
        links = re.findall(r'format="(pdf|tgz)"[^>]*href="([^"]+)"', r.text)
        links = [(b, a) for a, b in links]
    for href, fmt in links:
        if href.startswith("ftp://"):
            href = href.replace("ftp://ftp.ncbi.nlm.nih.gov", "https://ftp.ncbi.nlm.nih.gov")
        try:
            rr = s.get(href, timeout=25)
        except Exception:
            continue
        if rr.status_code != 200 or len(rr.content) < 1024:
            continue
        if fmt == "pdf" and rr.content[:5] == b"%PDF-":
            fp = os.path.join(d, pid + ".pdf")
            open(fp, "wb").write(rr.content)
            return ("pdf", fp, rr.content, href), None, None
        if fmt == "tgz":
            try:
                tf = tarfile.open(fileobj=io.BytesIO(rr.content), mode="r:gz")
                pdfs = [m for m in tf.getmembers() if m.name.lower().endswith(".pdf")]
                xmls = [m for m in tf.getmembers() if m.name.lower().endswith(".xml")]
                if pdfs:
                    data = tf.extractfile(pdfs[0]).read()
                    fp = os.path.join(d, pid + ".pdf")
                    open(fp, "wb").write(data)
                    return ("pdf", fp, data, href), None, None
                if xmls:
                    data = tf.extractfile(xmls[0]).read()
                    fp = os.path.join(d, pid + ".xml")
                    open(fp, "wb").write(data)
                    return ("xml", fp, data, href), None, None
            except Exception:
                continue
    return None, "no_fulltext", "oa_no_file"


DOIRE = re.compile(r"10\.\d{4,9}/[0-9a-z.\-_/]+", re.I)


def fetch_pmc_html(pmcid, pid, dh):
    """PMC 文章页正文兜底：只存正文主体，DOI 取页面 citation_doi。

    不使用 Referer/Cookie 等伪装；遇到反爬/挑战页如实记 blocked_antibot，不重试。
    返回 (kind, path, data, doi, url) 或 (None, status, reason)。
    """
    u = f"https://pmc.ncbi.nlm.nih.gov/articles/{pmcid}/"
    try:
        r = sess().get(u, timeout=20)
    except Exception as e:
        return None, "throttled", type(e).__name__
    if r.status_code == 403:
        return None, "http_403", u
    if r.status_code != 200:
        return None, "throttled", f"http {r.status_code}"
    html = r.text
    low = html[:6000].lower()
    if "checking your browser" in low or "just a moment" in low or "captcha" in low:
        return None, "blocked_antibot", u
    sp = BeautifulSoup(html, "lxml")
    meta = sp.find("meta", attrs={"name": "citation_doi"})
    doi = norm_doi(meta.get("content")) if meta and meta.get("content") else ""
    body = (sp.select_one("section.body") or sp.select_one("section#bodymatter")
            or sp.select_one("div.article-body") or sp.select_one("main"))
    if body is None:
        return None, "no_fulltext", "no_body"
    if len(body.get_text(" ", strip=True)) < 2000:
        return None, "no_fulltext", "body_too_short"
    doc = ("<!DOCTYPE html><html><head><meta charset=\"utf-8\">"
           f"<meta name=\"citation_doi\" content=\"{doi}\">"
           f"<meta name=\"pmcid\" content=\"{pmcid}\"><title>{sp.title.get_text(strip=True) if sp.title else pid}</title>"
           f"</head><body>{str(body)}</body></html>")
    data = doc.encode("utf-8")
    fp = os.path.join(dh, pid + ".html")
    open(fp, "wb").write(data)
    return ("html", fp, data, doi, u), None, None


def norm_doi(d):
    d = re.sub(r"^(https?://)?(dx\.)?doi\.org/", "", (d or "").strip().lower())
    return d.strip(" .,;:)]}）】｜")


def file_doi(fp):
    if fp.endswith(".xml"):
        t = open(fp, "rb").read().decode("utf-8", "ignore")[:200000]
        m = re.search(r'pub-id-type="doi"[^>]*>\s*([^<\s]+)', t)
        if m:
            return norm_doi(m.group(1))
        m = DOIRE.search(t)
        return norm_doi(m.group(0)) if m else ""
    if fp.endswith(".html"):
        t = open(fp, "rb").read().decode("utf-8", "ignore")[:200000]
        m = re.search(r'<meta[^>]+name=["\']citation_doi["\'][^>]+content=["\']([^"\']+)', t, re.I)
        if m:
            return norm_doi(m.group(1))
        m = re.search(r'<meta[^>]+content=["\']([^"\']+)["\'][^>]+name=["\']citation_doi["\']', t, re.I)
        if m:
            return norm_doi(m.group(1))
        return ""
    try:
        t = subprocess.run(["pdftotext", "-f", "1", "-l", "2", fp, "-"],
                           capture_output=True, text=True, timeout=60).stdout
    except Exception:
        return ""
    m = DOIRE.search(t)
    return norm_doi(m.group(0)) if m else ""


def verify(fp, want_doi, want_title):
    """DOI 回验：首页 DOI → 前 5 页 DOI → 标题；PDF 无文本层单列并移入 _quarantine。

    提取超时/失败不删文件（记 extract_error），避免把大体量 PDF 当错文。
    """
    got = file_doi(fp)
    want = norm_doi(want_doi)
    if got and want and got == want:
        return True, ""
    text, err = "", ""
    if fp.endswith(".pdf"):
        try:
            text = subprocess.run(["pdftotext", "-f", "1", "-l", "5", fp, "-"],
                                  capture_output=True, timeout=90).stdout.decode("utf-8", "ignore")
        except Exception as e:
            err = f"{type(e).__name__}:{e}"
        if err:
            return False, f"extract_error:{err}"
    else:
        try:
            text = open(fp, "rb").read().decode("utf-8", "ignore")[:200000]
        except Exception:
            text = ""
    flat = re.sub(r"\s+", "", text).lower()
    if want and want in flat:
        return True, ""

    def norm_txt(s):
        s = (s or "").lower()
        s = re.sub(r"-\s*\n\s*", "", s)          # 连字符换行还原
        s = re.sub(r"[^a-z0-9]+", " ", s)        # 标点/换行统一为空格
        return re.sub(r"\s+", " ", s).strip()

    frag = norm_txt(want_title)[:80]
    if len(frag) > 20 and frag in norm_txt(text):
        return True, ""
    if got and want:
        os.remove(fp)
        return False, f"doi_mismatch:{got}"
    # PDF 全篇都提不出文字：属"无文本层"，不是错文，留证待人工/OCR 确认（不进库）
    if fp.endswith(".pdf") and len(re.sub(r"\s+", "", text)) < 50:
        q = os.path.join(ROOT, "papers", "_quarantine")
        os.makedirs(q, exist_ok=True)
        try:
            os.replace(fp, os.path.join(q, os.path.basename(fp)))
        except Exception:
            pass
        return False, "no_text_layer"
    os.remove(fp)
    return False, "title_mismatch"


def plain(xml_bytes):
    try:
        sp = BeautifulSoup(xml_bytes.decode("utf-8", "ignore"), "lxml")
        for t in sp(["ref-list", "back"]):
            t.decompose()
        return sp.get_text("\n", strip=True)
    except Exception:
        return ""


def main():
    key = sys.argv[1]
    papers = [p for p in load(f"metadata/papers_{key}.jsonl") if p["access"] == "oa"]
    done = set()
    prev = os.path.join(ROOT, f"metadata/oa_manifest_{key}.jsonl")
    if os.path.exists(prev):
        pm = load(f"metadata/oa_manifest_{key}.jsonl")
        done = {x["pid"] for x in pm if x.get("path")}
        st = {str(x["pid"]): x.get("status", "ok") for x in pm}
        papers = [p for p in papers if str(p["pid"]) not in done]

        def prio(p):
            s0 = st.get(str(p["pid"]))
            if s0 is None:
                return 0                     # 从未尝试过的优先
            if s0 in ("throttled", "no_text_layer"):
                return 1                     # 超时/无文本层次之
            return 2                         # http_403 等已知硬阻排在最后
        papers.sort(key=prio)
    papers = papers[: int(os.environ.get('OA_ROUND', 30))]
    d = os.path.join(ROOT, "papers", "oa")
    os.makedirs(d, exist_ok=True)
    os.makedirs(os.path.join(ROOT, "critiques", "_texts"), exist_ok=True)
    os.makedirs(os.path.join(ROOT, "critiques", "_batches"), exist_ok=True)
    t0 = time.time()
    s = sess()
    mp = pmcids([str(p["pid"]) for p in papers], s)
    t_pm = time.time() - t0
    print(f"pmcid 批量完成：{len(mp)}/{len(papers)} 有 PMC 记录，耗时 {t_pm:.1f}s", flush=True)
    res = []
    with ThreadPoolExecutor(max_workers=int(os.environ.get("OA_WORKERS", 3))) as ex:
        futs = {ex.submit(fetch_one, p, mp.get(str(p["pid"]), ""), d): p for p in papers}
        for fu, p in futs.items():
            try:
                res.append(fu.result(timeout=45))
            except Exception:
                res.append({"pid": str(p["pid"]), "status": "throttled", "reason": "future_timeout"})
    # 收尾对账：被判 future_timeout 的线程可能在超时后仍写盘，逐篇回验，通过才计入
    for i, (p, r) in enumerate(zip(papers, res)):
        if r.get("status") == "ok":
            continue
        pid = str(p["pid"])
        cands = [(os.path.join(d, f"{pid}.{ext}"), ext) for ext in ("xml", "pdf")]
        cands.append((os.path.join(ROOT, "papers", "oa-html", f"{pid}.html"), "html"))
        for fp, ext in cands:
            if not os.path.exists(fp):
                continue
            good, why = verify(fp, p.get("doi", ""), p.get("title", ""))
            if good:
                data = open(fp, "rb").read()
                res[i] = {"pid": pid, "path": os.path.relpath(fp, ROOT), "content_type": ext,
                          "bytes": len(data), "status": "ok", "src": "late", "channel": "late"}
            break
    for r in res:
        if r.get("status") == "ok" and r.get("src") not in ("resume", "late"):
            fp = os.path.join(ROOT, r["path"])
            pm = next((x for x in papers if str(x["pid"]) == r["pid"]), {})
            good, why = verify(fp, pm.get("doi", ""), pm.get("title", ""))
            if not good:
                r["status"] = "no_text_layer" if why == "no_text_layer" else "doi_mismatch"
                r["reason"] = why
                r.pop("path", None)
    man, texts, total = [], [], 0
    for p, r in zip(papers, res):
        if r["status"] != "ok":
            man.append({"pid": r["pid"], "name": p["name"], "status": r["status"], "reason": r.get("reason", ""),
                        "pmcid": mp.get(str(p["pid"]), "")})
            continue
        fp = os.path.join(ROOT, r["path"])
        data = open(fp, "rb").read()
        total += len(data)
        man.append({"pid": r["pid"], "name": p["name"], "path": r["path"], "content_type": r["content_type"],
                    "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest(), "source_url": r.get("src", ""),
                    "access": "oa", "redistributable": "unknown",
                    "redaction": "source-pdf-unmodified" if r["content_type"] == "pdf" else "source-unmodified",
                    "source_channel": r.get("channel", "none"), "batch": "oa-batch01",
                    "accessed_date": "2026-12-19"})
        if r["content_type"] == "xml":
            body = plain(data)
            if body:
                with open(os.path.join(ROOT, "critiques", "_texts", f'{r["pid"]}.txt'), "w", encoding="utf-8") as f:
                    f.write(f'PID: {r["pid"]}\nTITLE: {p["title"]}\nAUTHOR: {p["name"]}\n')
                    f.write(f'UNIT: {p.get("unit","")} / {p.get("department","")}\nJOURNAL: {p.get("journal","")}\n')
                    f.write(f'DOI: {p.get("doi","")}\nSOURCE: xml\n\n')
                    f.write(body[:200000])
                texts.append(r["pid"])
    # 清单按 pid 合并：本轮结果覆盖同 pid 旧记录，其余旧记录保留（不因单轮覆盖历史）
    mpath = os.path.join(ROOT, f"metadata/oa_manifest_{key}.jsonl")
    merged = {}
    if os.path.exists(mpath):
        for x in load(f"metadata/oa_manifest_{key}.jsonl"):
            merged[str(x["pid"])] = x
    for r in man:
        merged[str(r["pid"])] = r
    with open(mpath, "w", encoding="utf-8") as f:
        for pid in merged:
            f.write(json.dumps(merged[pid], ensure_ascii=False) + "\n")
    # 本轮新增文本另存清单，不动批判批次文件（批次由 build_texts_school.py 维护）
    bpath = os.path.join(ROOT, "critiques", "_batches", f"{key}_oa_texts.txt")
    old = []
    if os.path.exists(bpath):
        old = [x.strip() for x in open(bpath, encoding="utf-8") if x.strip()]
    if texts:
        open(bpath, "w", encoding="utf-8").write(
            "\n".join(old + [t for t in texts if t not in old]) + "\n")
    ok = [x for x in man if x.get("path")]
    from collections import Counter
    c = Counter(x.get("status", "ok") for x in man)
    ch = Counter(x.get("source_channel", "none") for x in ok)
    cool = load_cool()
    print(f'CHANNELS {dict(ch)} NOFULL {c["no_fulltext"]} FAIL {len(man)-len(ok)-c["no_fulltext"]} '
          f'COOL {"yes" if time.time() < cool.get("until", 0) else "no"}')
    print(f'{key}: 目标 {len(papers)}，成功 {len(ok)}（pdf {sum(1 for x in ok if x["content_type"]=="pdf")} /'
          f' xml {sum(1 for x in ok if x["content_type"]=="xml")} /'
          f' html {sum(1 for x in ok if x["content_type"]=="html")}），no_fulltext {c["no_fulltext"]}，'
          f'其他失败 {len(man)-len(ok)-c["no_fulltext"]}，文本 {len(texts)}，'
          f'合计 {total/1048576:.1f} MB，总耗时 {time.time()-t0:.1f}s')


if __name__ == "__main__":
    main()
