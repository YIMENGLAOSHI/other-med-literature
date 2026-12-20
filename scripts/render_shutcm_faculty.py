"""上海中医药大学研究生院「导师个人主页」：渲染后逐字母加载全部导师卡片。

站点列表是 JS 增量加载（首屏 10 张 + 更多按钮），按既定口径用无头浏览器把 JS 壳渲染出来，
不构造未公开接口。
"""
import json
import os
import re
import sys

from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "roster", "roster_b03_上中医导师库.jsonl")
BASE = "https://faculty.shutcm.edu.cn/pyjslb.jsp?urltype=tsites.PinYinTeacherList&wbtreeid=1001&py=%s&lang=zh_CN"
CHROME = "/opt/google/chrome/chrome"


def parse_cards(html):
    out = []
    for blk in re.findall(r"<h3>(.*?)</h3>(.*?)</dl>", html, re.S):
        name = re.sub(r"<[^>]+>", "", blk[0]).strip()
        if not (2 <= len(name) <= 4):
            continue
        fields = dict(re.findall(r"<p>([^：<]{2,10})：([^<]*)</p>", blk[1]))
        out.append({"name": name, **{k: v.strip() for k, v in fields.items()}})
    return out


def main():
    letters = sys.argv[1] if len(sys.argv) > 1 else "abcdefghijklmnopqrstuvwxyz"
    rows = []
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME, args=["--no-sandbox", "--disable-gpu"])
        pg = b.new_page(user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0 Safari/537.36")
        for ch in letters:
            pg.goto(BASE % ch, wait_until="networkidle", timeout=60000)
            seen_pages, page_no = set(), 0
            while True:
                got = parse_cards(pg.content())
                new = [g for g in got if (g["name"], g.get("所在单位", "")) not in seen_pages]
                for g in new:
                    seen_pages.add((g["name"], g.get("所在单位", "")))
                    rows.append(g)
                page_no += 1
                if page_no >= 60:
                    break
                try:
                    nxt = pg.locator("a.Next").first
                    if not nxt.count() or "disabled" in (nxt.get_attribute("class") or ""):
                        break
                    nxt.click(timeout=5000)
                    pg.wait_for_timeout(1800)
                except Exception:
                    break
            print("  %s -> %d 条 / %d 页" % (ch, len(seen_pages), page_no), flush=True)
        b.close()

    seen, out = set(), []
    for r in rows:
        k = (r["name"], r.get("所在单位", ""))
        if k in seen:
            continue
        seen.add(k)
        out.append({
            "name": r["name"],
            "institution": "上海中医药大学",
            "institution_en": "Shanghai University of Traditional Chinese Medicine",
            "unit": r.get("所在单位") or "上海中医药大学",
            "department": "",
            "title": r.get("职称", ""),
            "role": r.get("导师类别", ""),
            "is_graduate_supervisor": True,
            "research_area": "",
            "source_url": "https://faculty.shutcm.edu.cn/",
            "source_type": "gradschool",
            "accessed_date": "2026-12-20",
            "match_confidence": "high",
            "evidence": "faculty.shutcm.edu.cn 研究生院导师个人主页 拼音教师列表（渲染后加载）",
            "notes": "学历 %s；邮箱 %s；自动抽取，待人工复核" % (r.get("学历", ""), r.get("电子邮箱", "")),
        })
    with open(OUT, "w", encoding="utf-8") as f:
        for r in out:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print("WROTE", OUT, len(out), "条 /", len({r['name'] for r in out}), "人 /", len({r['unit'] for r in out}), "单位")


if __name__ == "__main__":
    main()
