"""上交导师库：渲染后点击「查询」触发 jqGrid 的 XHR，抓取返回数据。

只做渲染与页面内的正常点击，不构造未公开接口、不伪造凭据。
"""
import json
import os

from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, ".work", "render")
CHROME = "/opt/google/chrome/chrome"


def main():
    os.makedirs(OUT, exist_ok=True)
    xhr, bodies = [], []
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME, args=["--no-sandbox", "--disable-gpu"])
        pg = b.new_page(user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120.0 Safari/537.36")

        def on_resp(r):
            try:
                ct = (r.headers or {}).get("content-type", "")
                if any(k in ct for k in ("json", "xml", "text/html")) and r.request.method in ("POST", "GET"):
                    if "daoshi" in r.url and not r.url.endswith((".js", ".css", ".png", ".jpg")):
                        xhr.append({"url": r.url, "method": r.request.method, "status": r.status, "ct": ct})
                        if "json" in ct and len(bodies) < 5:
                            bodies.append({"url": r.url, "body": r.text()[:3000]})
            except Exception:
                pass

        pg.on("response", on_resp)
        pg.goto("https://daoshi.shsmu.edu.cn", wait_until="networkidle", timeout=60000)
        clicked = []
        for sel in ("text=查询", "text=搜 索", "text=搜索", "button:has-text('查询')", "input[type=submit]"):
            try:
                el = pg.locator(sel).first
                if el.count() and el.is_visible():
                    el.click(timeout=5000)
                    clicked.append(sel)
                    pg.wait_for_timeout(6000)
                    break
            except Exception:
                continue
        text = pg.inner_text("body")
        rows = pg.locator("tr").count()
        open(os.path.join(OUT, "上交查询.html"), "w", encoding="utf-8").write(pg.content())
        json.dump({"clicked": clicked, "xhr": xhr, "samples": bodies},
                  open(os.path.join(OUT, "上交查询.xhr.json"), "w", encoding="utf-8"),
                  ensure_ascii=False, indent=1)
        print(f"clicked={clicked} rows={rows} text={len(text)} xhr={len(xhr)}")
        print("  正文:", text[:200].replace("\n", " "))
        b.close()


if __name__ == "__main__":
    main()
