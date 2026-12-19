"""共用请求封装。

注意：本环境出网走本地代理，**不要用 getent/nslookup 判断域名可用性**，
只以 requests/curl 的实际状态码为准（详见 reports/method_network.md）。
"""
"""通用抓取工具：限速、快照、文本清洗。仅访问公开页面，不登录、不绕验证码。"""
import hashlib
import json
import os
import random
import re
import time

try:
    import requests
except ModuleNotFoundError:  # 计数与文本处理不需要网络依赖
    requests = None

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
SNAP = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "snapshots")
os.makedirs(SNAP, exist_ok=True)

_s = requests.Session() if requests else None
if _s:
    _s.headers.update({"User-Agent": UA, "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.6"})
_last = [0.0]


def get(url, delay=(1.0, 1.6), timeout=20):
    wait = random.uniform(*delay) - (time.time() - _last[0])
    if wait > 0:
        time.sleep(wait)
    _last[0] = time.time()
    if _s is None:
        return None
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


ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def count_local_files(school=None, done=None):
    """统计“仓内确有全文文件”的篇目——唯一口径出口。

    硬规则（见 reports/counting_rules.md）：
      - 只有 `os.path.exists(path)` 通过才算“有 PDF/有全文”；
      - `access=oa`、`pdf_path` 字段、manifest 的 `status=ok`、抓取“成功”日志，
        都**不算**有全文，禁止用它们计数。

    每篇的候选路径 = manifest 行的 `path` + `papers/oa/<pid>.{pdf,xml}`，
    任一路径实际存在即计 1 篇（同一 pid 多路径只计一次）。

    参数
      school: "北医" / "中山医" / "河北医科"；None 表示全部并按学校分组
      done:   已批判的 pid 集合；给出时额外统计剩余待做的篇目

    返回
      {"total": 条目数, "local": 有实体文件的篇目数, "missing": 无文件篇目数,
       "by_status": {status: n}, "paths": {pid: path}, "no_file": [pid...],
       "todo_local": 有文件且未批判的篇目数（仅在给 done 时出现）}
    """
    schools = [school] if school else ["北医", "中山医", "河北医科"]
    rows = []
    for s in schools:
        fp = os.path.join(ROOT, "metadata", f"oa_manifest_{s}.jsonl")
        if not os.path.exists(fp):
            continue
        for line in open(fp, encoding="utf-8"):
            if line.strip():
                r = json.loads(line)
                r["_school"] = s
                rows.append(r)

    # 同一 pid 在 manifest 里可能有多行（多轮抓取），按“篇目”去重后再计数
    by_pid = {}
    for r in rows:
        pid = str(r.get("pid") or "")
        if pid:
            by_pid.setdefault(pid, []).append(r)

    out = {"total": 0, "local": 0, "missing": 0, "by_status": {},
           "paths": {}, "no_file": []}
    if done is not None:
        out["todo_local"] = 0
    for pid, group in by_pid.items():
        out["total"] += 1
        cands = []
        for r in group:
            if r.get("path"):
                cands.append(r["path"])
        for ext in ("pdf", "xml"):
            cands.append(os.path.join("papers", "oa", f"{pid}.{ext}"))
        hit = next((c for c in cands if os.path.exists(os.path.join(ROOT, c))), None)
        # 状态取该 pid 最“坏”的一行（有失败原因就记失败原因），便于看卡在哪
        st = next((r.get("status") for r in group
                   if r.get("status") and r.get("status") != "ok"), "ok")
        out["by_status"][st] = out["by_status"].get(st, 0) + 1
        if hit:
            out["local"] += 1
            out["paths"][pid] = hit
            if done is not None and pid not in done:
                out["todo_local"] += 1
        else:
            out["missing"] += 1
            out["no_file"].append(pid)
    return out


if __name__ == "__main__":
    import sys
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    print(json.dumps(count_local_files(arg), ensure_ascii=False, indent=1))
