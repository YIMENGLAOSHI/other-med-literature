# other-med-literature

> 本仓库为独立私有文献研究仓，内容永不与其他仓库混同：不共享数据、不复制其他仓库的文件、不设 submodule、不共用凭据或发布流程；跨仓引用仅以只读链接/DOI 形式出现。

全国其他医学院校（协和、北医、复旦上医、上交医、浙大医、中山医、华西、湘雅、同济医、首医、中国医大、南方医大）的师资名册、论文元数据、开放获取全文与逐篇批判。

本仓与 `njmu-literature`（南京医科大学）**完全隔离**：两边各自独立采集、独立存储、独立发布；不在本仓存放对方仓的任何文件，也不从本仓引用对方仓的内部路径。

## 文档

- 隔离规则：[ISOLATION.md](ISOLATION.md)
- 数据口径：[DATA_POLICY.md](DATA_POLICY.md)
- 权利与许可：[RIGHTS.md](RIGHTS.md)
- 脱敏记录：[REDACTION_LOG.md](REDACTION_LOG.md)
- 逐文件登记：`PROVENANCE.csv`

## 目录

```
roster/          师资名册（roster.csv UTF-8 BOM / roster.jsonl）
metadata/        论文元数据 papers.jsonl、匹配结果、代表作清单、失败分类
papers/oa/       开放获取全文 PDF（按年份分目录）
papers/other/    付费墙论文的说明文件（不含全文）
critiques/       逐篇批判：<paper_id>/{pass1,pass2,pass3,verdict}.md
profile/         院校 / 科室 / 教师三级画像
scripts/         采集、匹配、下载、批判、画像、登记脚本
reports/         校准报告、采集报告、批判报告
snapshots/       页面 HTML 快照
```

## 当前进度

| 阶段 | 状态 |
|---|---|
| 1. 骨架 | 已完成 |
| 2. 试点 12 所院校名册 + 校准 | 进行中，见 `reports/pilot_report.md` |
| 3. 名册全量 + 论文元数据 | 未开始 |
| 4. OA 全文分批下载 | 未开始 |
| 5. 批判（每人 2–3 篇代表作） | 未开始 |
| 6. 三级画像 | 未开始 |

## 口径摘要

- 只用公开可访问的官方页面采集名册；不登录、不绕验证码、不用非公开接口。
- 论文检索以 Europe PMC 作者级单位串为主，OpenAlex 仅补机构 ID。
- 全文只取开放获取（PMC / DOAJ / OpenAlex best_oa_location / Unpaywall）；付费墙只留元数据并标 `access=paywalled`、`redistributable=no`；不碰 Sci-Hub。
- 批判每篇三遍独立成文 + verdict，末行标注 `DeepSeek`；仅摘要者标注「非全文批判（仅摘要+元数据）」；预印本标 `peer_reviewed=false`。
- 期刊分区与影响因子**无法核实**，画像只给期刊数与 Top 期刊集中度。
