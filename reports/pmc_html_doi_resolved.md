# PMC 正文通道轮次（文章页 / BioC）

- 时间：2026-12-20T14:47:54+08:00
- 目标：20 篇（OA 标记为真但仓内无实体文件；PMCID 按 DOI 重新反查）
- 本轮处理：20 篇；成功 1 篇
- 成功按通道：pmc_bioc 1
- 失败分类：blocked_antibot 10、no_epmc_record 9
- 通道：文章页 `https://pmc.ncbi.nlm.nih.gov/articles/<PMCID>/`；被反爬挑战时退回
  NCBI BioC 开放接口（PMC OA 子集）取同一篇正文，记 `source_channel=pmc_bioc`。
  只用页面 `citation_doi` / BioC `article-id_doi` 回验，不伪造 Referer/Cookie，不绕验证码。
- 明细：`reports/pmc_html_doi_resolved.json`

DeepSeek
