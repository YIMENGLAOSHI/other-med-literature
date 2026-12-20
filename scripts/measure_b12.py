"""b12 名录页可枚举规模测量：每页条数 × 总页数 × 翻页可达性。

用法：python scripts/measure_b12.py <name> <url> [page2_url] [pageN_url]
- 抓首页，统计「主任医师/副主任医师/教授/主治医师」出现次数作为条目量近似；
- 解析分页：共 N 页 / 尾页链接 / 数字页码最大值；
- 若给出 page2_url，实际抓第 2 页验证是否被拦（403/412/420/验证页）。
输出：.work/b12/measure_<name>.json，HTML 存 .work/b12/pages/<name>_p1.html
"""
import json
import os
import re
import sys

import requests
import urllib3
from bs4 import BeautifulSoup

urllib3.disable_warnings()
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"}
TITLE_KW = re.compile(r"(主任医师|副主任医师|主治医师|主任药师|主任技师|教授|副教授)")


def fetch(u):
    s = requests.Session()
    s.cookies.set("visited", "1")
    r = s.get(u, headers=UA, timeout=30, verify=False)
    for enc in ("utf-8", "gbk", "gb2312"):
        try:
            return r, r.content.decode(enc)
        except UnicodeDecodeError:
            continue
    return r, r.content.decode("utf-8", "ignore")


def measure(name, url, page2=None):
    outdir = os.path.join(ROOT, ".work", "b12", "pages")
    os.makedirs(outdir, exist_ok=True)
    try:
        r, html = fetch(url)
    except Exception as e:
        rec = {"name": name, "url": url, "error": f"{type(e).__name__}: {str(e)[:80]}"}
        print(f"{name}: 抓取失败 {rec['error']}")
        return rec
    open(os.path.join(outdir, f"{name}_p1.html"), "w", encoding="utf-8").write(html)
    soup = BeautifulSoup(html, "html.parser")
    txt = re.sub(r"\s+", " ", soup.get_text(" ", strip=True))
    n_title = len(TITLE_KW.findall(txt))
    m = re.search(r"共\s*(\d+)\s*页", txt)
    total_page = int(m.group(1)) if m else None
    nums = [int(x) for x in re.findall(r"[?&](?:page|p|PageNo|pageNo|pageno)=(\d+)", html)]
    if nums:
        total_page = max(total_page or 0, max(nums))
    rec = {"name": name, "url": url, "status": r.status_code, "final": r.url,
           "html_len": len(html), "title_kw_hits": n_title,
           "total_page_declared": total_page,
           "pagination_sample": sorted(set(nums))[:10],
           "next_page_links": len(soup.find_all(string=re.compile(r"下一页|下页|>"))),
           "has_jslink": bool(soup.find("script", src=re.compile(r"(list|expert|doctor)", re.I)))}
    if page2:
        try:
            r2, h2 = fetch(page2)
            rec["page2"] = {"url": page2, "status": r2.status_code, "len": len(h2),
                            "title_kw_hits": len(TITLE_KW.findall(BeautifulSoup(h2, "html.parser").get_text(" ", strip=True))),
                            "blocked": r2.status_code in (403, 412, 420, 429) or len(h2) < 2000}
            open(os.path.join(outdir, f"{name}_p2.html"), "w", encoding="utf-8").write(h2)
        except Exception as e:
            rec["page2"] = {"url": page2, "error": f"{type(e).__name__}: {str(e)[:80]}", "blocked": True}
    dst = os.path.join(ROOT, ".work", "b12", f"measure_{name}.json")
    json.dump(rec, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps(rec, ensure_ascii=False))
    return rec


if __name__ == "__main__":
    args = sys.argv[1:]
    if len(args) < 2:
        print(__doc__)
        sys.exit(1)
    measure(args[0], args[1], args[2] if len(args) > 2 else None)
