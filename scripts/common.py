"""共用请求封装。

注意：本环境出网走本地代理，**不要用 getent/nslookup 判断域名可用性**，
只以 requests/curl 的实际状态码为准（详见 reports/method_network.md）。
"""
"""通用抓取工具：限速、快照、文本清洗。仅访问公开页面，不登录、不绕验证码。"""
import hashlib
import os
import random
import re
import time

import requests

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
SNAP = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "snapshots")
os.makedirs(SNAP, exist_ok=True)

_s = requests.Session()
_s.headers.update({"User-Agent": UA, "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.6"})
_last = [0.0]


def get(url, delay=(1.0, 1.6), timeout=20):
    wait = random.uniform(*delay) - (time.time() - _last[0])
    if wait > 0:
        time.sleep(wait)
    _last[0] = time.time()
    try:
        return _s.get(url, timeout=timeout, allow_redirects=True)
    except Exception as e:  # 网络错误统一返回 None，由调用方记录
        return None


def snapshot(url, html):
    fn = os.path.join(SNAP, hashlib.md5(url.encode()).hexdigest()[:10] + ".html")
    with open(fn, "w", encoding="utf-8") as f:
        f.write(f"<!-- source: {url} -->\n" + html)
    return fn


def clean(t):
    if not t:
        return ""
    t = re.sub(r"<script.*?</script>", "", t, flags=re.S | re.I)
    t = re.sub(r"<style.*?</style>", "", t, flags=re.S | re.I)
    t = re.sub(r"<[^>]+>", " ", t)
    t = t.replace("&nbsp;", " ").replace("&amp;", "&")
    return re.sub(r"\s+", " ", t).strip()
