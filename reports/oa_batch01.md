# OA 全文第一批（北医）

| 指标 | 值 |
|---|---:|
| 目标 | 188 |
| 已入库 | 24（JATS/XML） |
| no_fulltext | 0（188 篇全部有 PMC 记录） |

## 抓取节奏（已按新规调整）
- 每轮上限 **60 篇**，跑完即退出并推送，外层由下一次调用触发
- 并发 **3 路**；单请求超时 15 秒；退避 3 / 6 / 12 秒；线程 `result(timeout=45)` 强制回收
- 失败分类：`throttled`（超时/无响应）、`no_fulltext`、`http_403`、`bad_bytes`，全部写 manifest
- 上一轮 `throttled` 的 pid 在下一轮排序最前

## 本轮结果：全部 throttled
`pmcid` 批量 60/60 成功（4.8 秒），但随后 60 个 XML 请求全部超时（单请求 25.6 秒 ReadTimeout），
本轮新增 0 篇。独立复测 `PMC6055964/fullTextXML` 同样 ReadTimeout，
判定为 Europe PMC 侧限流/不可达，不是并发参数问题。

## 下一步
1. 等限流窗口过去后重跑（脚本已按 60 篇/轮 + 断点续跑设计，直接再调一次即可）；
2. 或改走 PMC OA 服务（`https://www.ncbi.nlm.nih.gov/pmc/utils/oa/oa.fcgi?id=PMCxxxx`）取 tgz/PDF，
   与 EPMC 不同域，可绕过当前限流。
