# other-med-literature

> [!NOTE]
> **📌 仓库状态** · 🟢 活跃 · `HTML` · 最近推送 2026-12-24 · 提交历史见 [commits](https://github.com/YIMENGLAOSHI/other-med-literature/commits/main) · **医学与生命科学**
> 🏠 [账户主页](https://github.com/YIMENGLAOSHI) ｜ 🗂 [全目录 garden-index](https://github.com/YIMENGLAOSHI/garden-index) ｜ 📜 [运营登记 garden-registry](https://github.com/YIMENGLAOSHI/garden-registry)

> 本仓库为独立私有文献研究仓，内容永不与其他仓库混同：不共享数据、不复制其他仓库的文件、不设 submodule、不共用凭据或发布流程；跨仓引用仅以只读链接/DOI 形式出现。

全国其他医学院校（协和、北医、复旦上医、上交医、浙大医、中山医、华西、湘雅、同济医、首医、中国医大、南方医大）的师资名册、论文元数据、开放获取全文与逐篇批判。

本仓与 `njmu-literature`（南京医科大学）**完全隔离**：两边各自独立采集、独立存储、独立发布；不在本仓存放对方仓的任何文件，也不从本仓引用对方仓的内部路径。

## 不可核验教师清单

入口：[reports/unverifiable_faculty.csv](reports/unverifiable_faculty.csv)、[reports/unverifiable_faculty.md](reports/unverifiable_faculty.md)。

**这是可核验性状态记录，不是对人的指控。** 检索不到论文证据不等于当事人存在任何学术或品行问题，也不构成对其学术能力的判断；清单只用于提示人工复核。

- 字段：`roster_id, school, department, name, reason_code, reason_detail, reasoning, inference_basis, inference_confidence, evidence, checked_sources, checked_date, match_confidence`
- `reason_code`：`no_index_found / ambiguous_name / no_affiliation_match / roster_unverified / source_blocked / roster_parse_suspect`
- `reasoning` 四步推理链（查了什么 / 看到什么 / 排除了什么 / 结论），并结合职称、导师身份、研究方向、单位类型等名册字段解释归因
- `inference_confidence`：high 有字段支撑的直接归因；medium 属合理推断；low 明确写“证据不足，仅提示复核”

## 文档

- **当前有效参考**：[reports/work_status_2026-12-19.md](reports/work_status_2026-12-19.md)（基线 `main @ 9d2fc0f`，2026-12-20 更新；三校 455 / 455 manifest、批判 455、画像 3 单位/49 科室/87 署名，缺口 29 篇）
- 隔离规则：[ISOLATION.md](ISOLATION.md)
- 数据口径：[DATA_POLICY.md](DATA_POLICY.md)
- 权利与许可：[RIGHTS.md](RIGHTS.md)
- 脱敏记录：[REDACTION_LOG.md](REDACTION_LOG.md)
- 历史报告（基线各异，数字已过期，只读存档）：
  - [reports/oa_gap_closure_2026-12-19.md](reports/oa_gap_closure_2026-12-19.md)（基线 `cf95d6a`，PR #20 合入后；52 篇缺口补齐）
  - [reports/work_status_2026-12-19_evening.md](reports/work_status_2026-12-19_evening.md)（基线 `903defe`，PR #22 合入后；manifest 186 / 批判 133，均已推进）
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
| 2. 试点 12 所院校名册 + 校准 | 北医、中山医、河北医科三校已过校准；b01、b02 十所未达密度 |
| 3. 名册全量 + 论文元数据 | 三校 928 篇；全国 126 所名录已分批 20 所，其余 106 所未动 |
| 4. OA 全文分批下载 | manifest 455/455 有实体文件（PDF 106 / XML 29 / HTML 320）；缺口 29 篇（28 篇 BioC 无记录新文 + 1 篇无 PMCID）；`access=oa` 但从未入 manifest 另有 444 篇付费墙 |
| 5. 批判（每人 2–3 篇代表作） | 三校 455 篇四件套全部通过 `critique_check`（`problems: []`）；全文级 425 / 摘要级 30；5 组 20 个文件曾发生提示词泄漏，已重写并加检测 |
| 6. 三级画像 | 已产出 5 单位 / 46 科室 / 129 署名（554 篇，基线 `2d4cf16`），评级高 6 / 中偏高 26 / 中 301 / 中偏低 60 / 低 161；旧「高 36」「高 170」两版均作废，见 `profile/README.md` §3.1 |

## 口径摘要

- 只用公开可访问的官方页面采集名册；不登录、不绕验证码、不用非公开接口。
- 论文检索以 Europe PMC 作者级单位串为主，OpenAlex 仅补机构 ID。
- 全文只取开放获取（PMC / DOAJ / OpenAlex best_oa_location / Unpaywall）；付费墙只留元数据并标 `access=paywalled`、`redistributable=no`；不碰 Sci-Hub。
- 批判每篇三遍独立成文 + verdict，末行标注 `DeepSeek`；仅摘要者标注「非全文批判（仅摘要+元数据）」；预印本标 `peer_reviewed=false`。
- 期刊分区与影响因子**无法核实**，画像只给期刊数与 Top 期刊集中度。
