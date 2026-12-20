"""对 render_required 的入口做无头渲染：只把 JS 壳跑起来，取渲染后的 DOM 与 XHR 列表。

用法：python scripts/render_entry.py <名称> <url> [--wait 8]
产物：.work/render/<名称>.html、.work/render/<名称>.xhr.json
"""
import argparse
import json
import os
import sys

from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, ".work", "render")
CHROME = "/opt/google/chrome/chrome"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("name")
    ap.add_argument("url")
    ap.add_argument("--wait", type=int, default=8)
    a = ap.parse_args()
    os.makedirs(OUT, exist_ok=True)
    xhr = []
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME, args=["--no-sandbox", "--disable-gpu"])
        pg = b.new_page(user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120.0 Safari/537.36")

        def on_resp(r):
            try:
                ct = (r.headers or {}).get("content-type", "")
                if "json" in ct or "javascript" in ct:
                    xhr.append({"url": r.url, "status": r.status, "ct": ct})
            except Exception:
                pass

        pg.on("response", on_resp)
        pg.goto(a.url, wait_until="domcontentloaded", timeout=60000)
        pg.wait_for_timeout(a.wait * 1000)
        html = pg.content()
        text = pg.inner_text("body")
        open(os.path.join(OUT, a.name + ".html"), "w", encoding="utf-8").write(html)
        json.dump(xhr, open(os.path.join(OUT, a.name + ".xhr.json"), "w", encoding="utf-8"),
                  ensure_ascii=False, indent=1)
        print(f"{a.name} html={len(html)} text={len(text)} xhr={len(xhr)}")
        print("  正文样例:", text[:160].replace("\n", " "))
        b.close()


if __name__ == "__main__":
    main()
