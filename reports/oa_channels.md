# OA 三通道实测（北医，一轮 60 篇）

| 通道 | 成功 | 失败 | 失败类型 | 单篇耗时 |
|---|---:|---:|---|---|
| 1. EBI fullTextXML | 0/60 | 60 | `throttled`（ReadTimeout 15s×3） | 约 45s/篇，3 次失败后熔断 |
| 2. PMC OA Service | 0/60 | 60 | 无 pdf/tgz 链接（该批不在 OA 子集） | 1–3s |
| 3. 出版社 PDF（europepmc render） | 0/60 | 60 | `http_403` | 1–8s |

本轮总耗时 208 秒，新增 0 篇，北医累计 **24 篇**（均为此前 EBI 通道成功时的 XML 原件）。

## 结论
- EBI 域当前整体超时（单请求复测 22.5s ReadTimeout），已加**熔断**：连续 3 次失败后本轮不再尝试，避免 60×45s 空转。
- PMC OA Service 可达（1.3s 返回）但只在 OA 子集内有链接，本批 60 篇全部无链接，属 `no_fulltext`。
- 出版社 PDF 兜底被 403 拦。

## 建议
1. EBI 恢复后优先用它（原件质量最好）；
2. PMC OA 的 `no_fulltext` 是**真实无全文**，不是失败，应在统计里单列，不计入失败率；
3. 出版社通道需要带 Referer + 会话 Cookie，当前直连一律 403，暂不作为主通道。

## Unpaywall / OpenAlex 通道（新增）

| 指标 | 值 |
|---|---:|
| 本轮目标 | 60 |
| 新增成功 | **23** |
| 累计入库 | 47 |
| 新增格式 | pdf 22 / xml 1 |

EBI 已加 30 分钟冷却（连续 3 次失败即熔断并记 `until`），冷却期内直接跳过，不再空转。
PMC OA 无链接归为 `no_fulltext`（`reason=oa_no_link`），不计入失败率。
新增副本来自机构仓库/Zenodo/Figshare 等第三方域名，`source_channel=unpaywall_or_openalex`。
