# 网络探测方法（必读，避免重复踩坑）

## 结论先行
**不要用 `getent hosts` / `nslookup` 判断域名是否可用。** 本环境的出网走本地代理，
`getent` 只能看到系统 DNS 缓存，返回空或仅 AAAA 并不代表站点不可达。
判定标准只有一条：**用 `requests` 或 `curl` 实际发一次请求，看状态码**。

## 已验证的情况
| 现象 | 实际结论 |
|---|---|
| `getent hosts gschool.hebmu.edu.cn` 只返回 IPv6 | 走代理 `requests` 请求返回 200，可正常抓取 |
| `getent` 返回空（`www.heb1y.cn` 等） | 请求仍报 SSLError/连接失败，确属不可达 |
| `openssl s_client` 报 `connect:errno=2` | 是本地 DNS 无记录，不代表站点不存在；须改用 requests 复核 |

## 推荐探测顺序
1. 直接 `requests.get(url, verify=False)`，10–15s 超时，最多 2 次（不长时间重试）。
2. 失败再试同主域下的常见子域：`yjsy.`（研究生院）、`yxy.`（学院）、`gschool.`、`ren.`（人事）、
   `ydzp.`（招聘）、以及附属医院域名。
3. 主站可达但正文极短（<100 字符）→ 判 JS 壳，去源码找 XHR/JSON 接口；找不到标 `render_required`。
4. 只有以上都失败，才记 `blocked` 或域名不存在。

## 明确不可用的通道（2026-12-19 实测）
- `web.archive.org` / `archive.org`：CDX 返回 502，快照请求 `ERR_CONNECTION_CLOSED`
- `dns.google`、`cloudflare-dns.com`（DoH）：连接失败，无法绕本地 DNS
- `r.jina.ai` 文本代理：`ERR_CONNECTION_CLOSED`

## 脚本内约定
- `scripts/common.py` 的 `get()` 已封装代理下的请求；新增抓取脚本一律用它或同风格 `requests`
- 抓取脚本遇到 403/502 最多重试 2 次，间隔 0.8s，之后记 `blocked:<code>` 不再重试
