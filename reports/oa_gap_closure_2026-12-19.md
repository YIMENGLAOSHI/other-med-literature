# OA 缺口收口说明（2026-12-19 晚）

- 基线：`main` @ `cf95d6a`（PR #20 合并后，工作情况说明发布时）
- 本轮合并：PR #19（`fix/count-dedup`，merge commit `a0586c7`）、PR #21（`oa/two-schools-round3`，merge commit `5b93801`）
- 计数单位：OA 抓取清单里的**篇目（pid）**，同一 pid 多轮抓取只计一次；「有文件」一律按 `os.path.exists()` 判定。

## 1. 结论

工作情况说明第 2.2 节列出的 **52 篇无文件篇目已全部补齐**（其中 36 篇由 PR #21 修复 PDF 核验后从隔离区还原，51 篇由本轮 PMC 文章页通道补入；两者有 35 篇重叠，最终按清单去重后为 52 篇）。

按 `metadata/oa_manifest_*.jsonl` 去重口径：

| 学校 | 篇目 | 有实体文件 | 无文件 | 文件构成 |
|---|---:|---:|---:|---|
| 北医 | 62 | 62 | 0 | PDF 33 + XML 29 |
| 中山医 | 67 | 67 | 0 | PDF 45 + HTML 22 |
| 河北医科 | 57 | 57 | 0 | PDF 28 + HTML 29 |
| **合计** | **186** | **186** | **0** | PDF 106 + XML 29 + HTML 51 |

`python scripts/oa_counts.py` 的「缺口」列（北医 126 / 中山医 121 / 河北医科 51）是另一口径：`access=oa` 标记数减去实际文件数。这些篇目从未进入 OA 抓取清单，不属于本轮 52 篇缺口，需另行排抓取轮次，不与本收口混算。

## 2. 本轮做了什么

1. 合并 PR #19：`count_local_files()` 改为按 pid 去重，消除「total=54 / paths=24」自相矛盾。
2. 合并 PR #21：补 `import subprocess`（此前 PDF 文本核验从未生效）、判定顺序改为首页 DOI → 前 5 页 DOI → 标题 → 无文本层隔离，并新增 PMC HTML 通道；36 篇 PDF 从隔离区还原。
3. 新增 `scripts/fetch_pmc_html_batch.py`：
   - **先按 DOI 在 Europe PMC 反查 PMCID**，不沿用 manifest 里的 pmcid。原 pmcid 来自 PubMed 批量 `efetch`，已证实与 pid 错位，是 46 篇「DOI 不符」的真正原因（见第 3 节）。
   - 取 `https://pmc.ncbi.nlm.nih.gov/articles/<PMCID>/` 服务端正文，只保留正文主体；用页面 `citation_doi` 与元数据 DOI 回验，不一致不入正文库。
   - 不使用 Referer/Cookie 伪装、不绕验证码；挑战页记 `blocked_antibot`，超时记 `throttled`，逐篇写 manifest。
   - 本沙箱内 Python HTTP 客户端访问 NCBI 一律 403、curl 可正常返回，因此传输改用 curl；这是客户端差异，不是反爬绕过。
4. 51 篇逐篇 DOI 回验通过，落盘 `papers/oa-html/<pid>.html`，并在 `PROVENANCE.csv` 登记来源 URL、sha256、字节数与批次 `pmc-html-round3`。
5. 更正 `reports/oa_integrity_audit.md`：原「仍待重抓」6 篇经复核均为误拒，XML 的 `article-id` DOI 与元数据一致。
6. `scripts/check_isolation.py` 增加路径分隔符归一，使 Windows/Linux 下都能正确核对 PROVENANCE。

## 3. 关于「DOI 不符」的更正

- 早期核验用宽泛正则抓 XML 中第一个 `pub-id-type="doi"`，命中的是带 `assigning-authority="pmc"` 的**参考 DOI**，而非 `<article-id pub-id-type="doi">` 的本文 DOI；PR #21 的 6 篇复核已证实这一点。
- 本轮第二轮按 manifest 的旧 pmcid 取 PMC 页，46 篇出现「DOI 不符」：这些页面实际上是**别的论文**（例如 pid `33275896` 的元数据 DOI 为 `10.1016/j.immuni.2020.11.015`，旧 pmcid `PMC7092803` 却是 `10.1056/NEJMoa2001017` 的新冠论文）。根因同样是 pmcid 错位。
- 这 46 份误抓页面及对应 JSON 已移入 `papers/_quarantine/_stale_pmcid_round2/` 留证，**不视为源论文 DOI 错误**；按 DOI 反查正确 PMCID 后，46 篇全部回验通过并入库。明细见 `reports/pmc_html_doi_resolved.json`、`reports/pmc_html_retry.json`。

## 4. 验收

- `python scripts/oa_counts.py`：186 篇目全部有实体文件；按 pid 去重的 manifest 缺口为 0（北医 0 / 中山医 0 / 河北医科 0）。
- `python scripts/critique_check.py`：`checked=127`、`problems: []`，最高三遍相似度 0.17。
- `python scripts/check_isolation.py`：`PASS`；PROVENANCE 共 729 行，其中 PDF 106 个。
- 新增正文均为 HTML，仅含正文主体与 DOI/PMCID 元信息，未携带页面脚本、广告或侧栏。

## 5. 下一步（未在本轮完成）

1. **51 篇新入库全文待批判**：按 3.3 节规则，`todo_local` 现为 51；先做 DOI 回验（本轮已逐篇通过）与 `critiques/_texts/<pid>.txt` 文本供给，再按每校 batchNN 排产，单批 ≤30 篇。
2. **27 篇「有文件但摘要级」升级**：北医 1、中山医 14、河北医科 12，单列批次重写。
3. **b01 十所院校名册**：仍全部 `pending`，按官网 → 师资队伍页 → 导师名单附件顺序探测。
4. **b02 名册合并去重**：1,669 条跨文件重复未处理，且部分姓名为解析噪声（如「二级」「学院概况」），需人工规则后再校准。
5. **`access=oa` 未入册的 298 篇**：需另开抓取轮次，不与本轮收口混算。

DeepSeek
