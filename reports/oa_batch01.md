# OA 全文第一批（北医）

| 指标 | 值 |
|---|---:|
| 目标（北医 OA） | 188 |
| 本轮落盘 | 5 |
| 格式 | 全部 JATS/XML |
| 入库方式 | 原件，`redaction=source-unmodified` |
| 上限 | 200 篇 / 650 MB |

## 吞吐问题（须先解决）
单篇耗时约 35–40 秒，主要卡在无 PMC XML 时的 PDF 探测超时。
按此速率 188 篇需约 2 小时。建议改为：先批量查 pmcid（一次 50 个），再并发 4 路抓 XML，
预计降到 15 分钟内。当前脚本 `scripts/fetch_oa.py` 已支持断点续跑（已存在的文件直接复用）。

## 批判交接
`critiques/_batches/北医_batch01.txt` 只登记已落盘的 pid；
`critiques/_texts/<pid>.txt` 在 XML 落盘时自动生成（7 行元数据头）。
