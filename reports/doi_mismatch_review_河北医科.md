# 河北医科 `doi_mismatch` 抽样复核（3 篇）

复核日期：2026-12-19
对象：`metadata/oa_manifest_河北医科.jsonl` 中 6 篇 `doi_mismatch`，抽前 3 篇。

## 抽样与做法

- 抽样：`31396089`、`36386510`、`34123852`（第二轮被判 `title_mismatch`，原件当日已被验证器删除）
- 做法：按元数据 DOI 走 Unpaywall 重取 PDF → `pdftotext` 前两页 → 检查 DOI 是否存在、是否等于元数据 DOI、标题前 60 字是否命中。

## 结果

| PMID | 元数据 DOI | 重取 | 首页 DOI | 标题命中 | 判定 |
|---|---|---|---|---|---|
| 31396089 | 10.3389/fphar.2019.00823 | Frontiers PDF，HTTP 200，4.8 MB | `10.3389/fphar.2019.00823` | 是 | 误拒 |
| 36386510 | 10.3389/fsurg.2022.971030 | Frontiers PDF，HTTP 200，2.1 MB | `10.3389/fsurg.2022.971030` | 是 | 误拒 |
| 34123852 | 10.3389/fonc.2021.682932 | Frontiers PDF，HTTP 200，6.0 MB | `10.3389/fonc.2021.682932` | 是 | 误拒 |

结论：**3/3 既不是「首页无 DOI」，也不是真不匹配，而是误拒**。三篇的首页 DOI 与元数据完全一致，
标题也能在前两页文本中命中。

## 根因

`scripts/fetch_oa2.py` 从未 `import subprocess`，而 `file_doi()` 与标题兜底都靠
`subprocess.run(["pdftotext", ...])`。调用直接抛 `NameError` 并被 `except` 吞掉：

1. `file_doi()` 对所有 PDF 恒返回空串 → 走标题兜底；
2. 标题兜底读的是 PDF 原始字节（二进制），永远匹配不上 → 一律判 `title_mismatch` 并删除；
3. 后来加的「前两页无文字 → no_text_layer」判据也因此把正常 PDF 误判为无文本层。

即：**PDF 这一侧的文本核验在整个仓库里从未真正生效**，不是个别论文的问题。

## 修复与回补

- 补上 `import subprocess`；PDF 文本提取超时放宽到 90 秒，提取失败记 `extract_error` 且不删文件
- 判定顺序改为：首页 DOI → 前 5 页 DOI → 标题前 60 字 → `no_text_layer`（全篇无文字）→ `title_mismatch`
- 把此前因该 bug 移入 `papers/_quarantine/` 的两校 PDF 全部复验：**36 篇全部通过并还原**，
  中山医 24→45、河北医科 13→28，隔离区两校残留归零
- 修复后复测上述 3 篇样本：`verify` 均返回 `True`

## 口径

- 被判 `doi_mismatch` 不等于论文或作者有问题；本次即证明是工具缺陷造成的误判。
- `no_text_layer` 仅指「全篇提不出文字」，需 OCR/人工目视后另行确认，不得作为归属或质量结论。
- 剩余 3 篇（`36313697`、`33898318`、`32714366`）未逐篇重取，但同一 bug 影响全部 PDF，
  已在下一轮按修复后的口径自动重试。

DeepSeek
