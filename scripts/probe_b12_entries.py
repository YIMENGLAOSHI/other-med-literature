"""b12 入口发现：抓首页，列出含「专家/名医/医师/团队/科室/导师」的链接。

用法：python scripts/probe_b12_entries.py <name>=<url> [<name>=<url> ...]
输出：.work/b12/entries_<name>.json（首页标题 + 候选链接列表）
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
KW = re.compile(r"(专家|名医|医师|医生|团队|科室|导师|出诊|门诊|人才|教授)")


def fetch(u):
    s = requests.Session()
    s.cookies.set("visited", "1")
    r = s.get(u, headers=UA, timeout=25, verify=False)
    b = r.content
    for enc in ("utf-8", "gbk", "gb2312"):
        try:
            r._decoded = b.decode(enc)
            break
        except UnicodeDecodeError:
            continue
    else:
        r._decoded = b.decode("utf-8", "ignore")
    return r


def main():
    os.makedirs(os.path.join(ROOT, ".work", "b12"), exist_ok=True)
    for arg in sys.argv[1:]:
        name, url = arg.split("=", 1)
        try:
            r = fetch(url)
        except Exception as e:
            print(f"{name}: 首页失败 {type(e).__name__}: {str(e)[:60]}")
            continue
        soup = BeautifulSoup(r._decoded, "html.parser")
        title = (soup.title.get_text(strip=True) if soup.title else "")[:60]
        links, seen = [], set()
        for a in soup.find_all("a", href=True):
            txt = re.sub(r"\s+", "", a.get_text())
            href = a["href"]
            if not KW.search(txt) and not re.search(r"(expert|doctor|team|dept|doctorlist)", href, re.I):
                continue
            if not href.startswith("http"):
                href = requests.compat.urljoin(r.url, href)
            key = (txt, href)
            if key in seen:
                continue
            seen.add(key)
            links.append({"text": txt[:30], "url": href})
        out = os.path.join(ROOT, ".work", "b12", f"entries_{name}.json")
        json.dump({"name": name, "home": url, "final": r.url, "status": r.status_code,
                   "title": title, "links": links}, open(out, "w", encoding="utf-8"),
                  ensure_ascii=False, indent=1)
        print(f"\n=== {name} [{r.status_code}] {title} ({r.url}) 候选链接 {len(links)}")
        for l in links[:40]:
            print(" ", l["text"], "|", l["url"])


if __name__ == "__main__":
    main()
