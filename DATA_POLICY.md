# DATA_POLICY：数据口径与收录政策

## 1. 范围

全国其他医学院校（首批 12 所：协和、北医、复旦上医、上交医、浙大医、中山医、华西、湘雅、同济医、首医、中国医大、南方医大）的公开师资名册与其公开论文。

## 2. 名册口径

- 来源：院校/学院/附属医院官网公开的师资队伍、教师名录、导师名单、专家介绍页面。
- 字段：name、institution、unit、department、title、role、is_graduate_supervisor、research_area、source_url、source_type、accessed_date、notes。
- 页面未标教学职称的临床医生记 `role=clinician`，不臆断。
- 同名保留原条目并标 `possible_duplicate`，不擅自合并。
- 不采集手机号、身份证号、私人邮箱；官方办公邮箱如确有必要另列，默认留空。
- 脱敏只作用于我们生成的 CSV/JSONL/文本，**不影响 PDF 原文入库**。

## 3. 论文口径

- 检索：Europe PMC 作者级单位串（各校英文名与附属医院别名），OpenAlex 仅用于补机构 ID。
- 匹配：先按单位串反查候选作者，再与名册姓名求交；置信度 high / medium / low，只有 high/medium 进 `papers.jsonl`。
- 每篇记录 DOI、PMID、PMCID、题名、期刊、年份、作者、单位、OA 状态、许可、来源 URL、本地路径、sha256。

## 4. 全文口径

- 只取开放获取：PMC、DOAJ、OpenAlex `best_oa_location`、Unpaywall。
- 付费墙：只留元数据，标 `access=paywalled`、`redistributable=no`，`papers/other/` 仅放说明文件。
- 不碰 Sci-Hub。
- 每批 200 篇 / ≤650 MB，校验 `%PDF` 头与 SHA-256，失败分类存档，支持断点续跑。
- **已下载的全文 PDF 全部入库**，保持原文，不二次加工、不打码、不删页；`PROVENANCE.csv` 的 `redaction` 写 `source-pdf-unmodified`，`sha256` 逐文件登记。
- 早期因隐私顾虑被排除在清单外的全文，重新扫描补录，`batch` 记 `backfill-01`。
- 付费墙论文不得用任何非授权渠道补原文。

## 5. 版本口径

- `peer_reviewed` 取 `true` / `false` / `unknown`：DOI 前缀或平台名属预印本服务器、全文出现预印本版式（如 Research Square）判 `false`；有 PMID/PMCID 且无相反证据判 `true`；其余 `unknown`。

## 6. 批判口径

- 每篇三遍独立成文：pass1 方法与统计；pass2 证据强度与结论边界；pass3 写作、报告规范与可复现性；`verdict.md` 汇总并给结论。
- 仅摘要者必须在首行标注「非全文批判（仅摘要+元数据）」，不得冒充全文。
- 无法核实的事项逐条列出；不虚构数据、文献、伦理批号。
- 全部批判文件末行单独标注 `DeepSeek`。
- **先验 DOI，再写批判**：任何一期（中山医、河北医科及其后各校）在进入批判前，必须逐篇用元数据 DOI 与全文内 DOI 比对（XML 取 `pub-id-type="doi"`，PDF 取首页/次页文本），不一致者移入 `papers/_quarantine/` 并按 DOI 重抓、复核后才可进入批次；清单与结论写入 `reports/oa_integrity_audit.md`。未通过校验的篇目不得出现在批判目录中。
- 批次自检统一跑 `scripts/critique_check.py`，`problems` 必须为空：三遍 3-gram 相似度 <0.32、末行 `DeepSeek`、仅摘要标注、`peer_reviewed` 非 true 时 pass3 带「版本与同行评审状态」、`attribution_level` 非 `department` 时 verdict 带「归属仅到院系/医院级」、verdict 带「无法核实」清单。

## 7. 已知边界

- 名册不声称完整；对动态加载、需登录、页面缺失的单位记录在 `reports/coverage.md`。
- 期刊分区与影响因子未接入 JCR/中科院分区，**无法核实**；画像只给期刊数与 Top 期刊集中度。
- 姓名+单位为启发式匹配，不等同作者身份确证。
