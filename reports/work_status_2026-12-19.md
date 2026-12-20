# 工作情况说明：全国其他医学院校文献收集与批判

- 日期：2026-12-20
- 统计基线：`main` @ `9d2fc0f`（PR #35 合并后）
- 计数单位：**篇目（pid）**，同一 pid 的多轮抓取记录只计一次
- 数字来源：`metadata/oa_manifest_*.jsonl` 去重 + `os.path.exists()` 逐篇复算

> **作废声明**：2026-12-19 早版本文档的旧口径（三校 151 篇目 / 99 有实体文件 / 52 无文件 / 批判 127 篇）对应基线 `e643f39`，已随 PR #19（去重口径）、#21–#22（PMC HTML 补齐）、#32（BioC 北医回灌）**整体作废**。当前仓库状态已推进到三校 455 篇目 / 455 有实体文件 / 批判 455 篇 / 缺口 29 篇，旧稿全文废弃，仅本文件为有效参考。

## 摘要

| 指标 | 值 | 来源 |
|---|---:|---|
| 进入论文阶段的院校 | 3 所（北医、中山医、河北医科） | — |
| 论文元数据三校合计 | 928 篇 | `metadata/papers_*.jsonl` |
| `access=oa` 标记 | 484 篇 | 北医 188 / 中山医 188 / 河北医科 108 |
| OA 抓取清单（manifest） | **455 篇目** | `metadata/oa_manifest_*.jsonl` 去重 |
| 仓内确有全文文件 | **455 篇** | 106 PDF + 29 XML + 320 HTML，合计 455 |
| 缺口（`access=oa` 但无全文） | **29 篇** | 28 篇 BioC 无记录的 2025 年新文 + 1 篇无 PMCID |
| manifest 缺口 | 0 | 455/455 全覆盖 |
| 已批判 | **455 篇** | 四件套全部齐全 |
| 有文件且未批判 | 0 | 三校均无 |
| 全文级 / 摘要级 | 425 / 30 | `critiques/_texts/*.txt` 首部标注 |
| 全局三档画像 | 3 单位 / 49 科室 / 87 署名 | `profile/profile_report.md` |
| 评级分布 | 高 6 / 中偏高 11 / 中 284 / 中偏低 41 / 低 153（495 篇口径；本节原「高 36」表述作废） | `profile/unit_summary.csv` 逐档对账 |
| 提示词泄漏事件 | 5 组 20 个批判文件已重写，检测已入 `critique_check.py` | — |
| 重抓队列（等 EBI 恢复） | 63 条（other-med 24 + njmu 39） | `reports/oa_channel_ceiling.md` |
| 全国医药类本科名录 | 126 所，已分批 20 所（b01、b02），其余 106 所未动 | `roster/schools.csv` |

## 1. 仓库定位与隔离边界

本仓（`other-med-literature`，**私有**）用于收集全国其他医学院校的公开师资名册、论文元数据与开放获取全文，并对论文逐篇做独立批判。首批对象为协和、北医、复旦上医、上交医、浙大医、中山医、华西、湘雅、同济医、首医、中国医大、南方医大 12 所；实际推进到论文阶段的是北医、中山医、河北医科 3 所。

**隔离声明（硬规则）**：本仓内容永不与其他仓库混同——不共享数据、不复制其他仓库的文件、不设 submodule、不共用凭据或发布流程；跨仓引用只以 DOI、公开 URL 等只读标识出现。与 `njmu-literature`（南京医科大学）完全隔离，两边各自独立采集、独立存储、独立发布，不在本仓存放对方仓库的任何文件，也不引用其内部路径。细则见 `ISOLATION.md`，逐文件登记见 `PROVENANCE.csv`。

## 2. 现状

### 2.1 已入册学校与名册人数

| 学校 | 名册文件 | 条数 | 唯一姓名 | 状态 |
|---|---|---:|---:|---|
| 北京大学医学部 | `roster/roster.csv` | 391 | 387 | 已过校准，进入论文阶段 |
| 中山大学中山医学院 | `roster/roster.csv` | 226 | 226 | 已过校准，进入论文阶段 |
| 河北医科大学 | `roster/roster_hebmu.csv` | 622 | 590 | 已过校准，进入论文阶段 |
| b02 十校主表 | `roster/roster_b02.csv` | 36 | 29 | 未达密度，未进校准 |
| 山西医科大学（下钻） | `roster/roster_sxmu.csv` | 78 | 76 | 未达密度，未进校准 |
| 长治医学院 | `roster/roster_czmc.csv` | 4 | 4 | 未达密度，未进校准 |
| 河北中医药大学、内蒙古医科大学（子域补充） | `roster/roster_subdomain.csv` | 312 | 191 | 尚未并入主表 |

合计 1,669 条；跨文件存在重复，**未做合并去重**，不能当作去重人数引用。

三校校准结论（50 人抽样、逐例人工复核，阈值 5%）：北医 usable 40 / 误配 0，中山医 usable 40 / 误配 1（2.5%），河北医科 usable 24 / 误配 0，均放行进入论文元数据阶段。

### 2.2 论文元数据与 OA 全文存量

元数据（`metadata/papers_*.jsonl`）合计 **928 篇**（北医 399、中山医 334、河北医科 195），其中标 `access=oa` 484 篇、付费墙 444 篇。代表作清单 265 篇（109 / 109 / 47），覆盖 38 / 40 / 19 位教师。

OA 抓取清单（`metadata/oa_manifest_*.jsonl`）按 pid 去重后的实况：**455 篇目，全部有实体文件**。

| 学校 | 篇目 | 有实体文件 | 缺口 | 文件构成 |
|---|---:|---:|---:|---|
| 北医 | 182 | 182 | 0 | PDF 33 + XML 29 + HTML 120 |
| 中山医 | 181 | 181 | 0 | PDF 45 + HTML 136 |
| 河北医科 | 92 | 92 | 0 | PDF 28 + HTML 64 |
| **合计** | **455** | **455** | **0** | **PDF 106 + XML 29 + HTML 320** |

采集线已收口——三条通道（PMC 文章页、NCBI BioC、EBI 与出版社）均到本环境的能力上限，继续在同一批篇目上重试不再产生新增。缺口 **29 篇**（≠ manifest 缺口，而是 `access=oa` 标记下有 29 篇始终取不到正文）的构成：

| 校 | 缺口 | 构成 | 原因 |
|---|---:|---|---|
| 北医 | 6 | 6 篇 | BioC 无记录（2025 年新文）；北医历史批次未走过 PMC 通道，待 EBI 恢复后整批重跑 |
| 中山医 | 7 | 6 篇 BioC 无记录 + 1 篇无 PMCID | BioC 覆盖不到 2025 年新文；Europe PMC 查不到 PMCID 的 1 篇无法定位正文 |
| 河北医科 | 16 | 16 篇 | BioC 无记录（2025 年新文）；出版社侧一律 403，不伪造 Referer/Cookie，按政策停投 |

合计 28 篇 BioC 无记录的新文 + 1 篇无 PMCID，**全部在 OA 子集内但 PMC 侧尚未收录**。

落盘目录：`papers/oa/`（PDF 106 + XML 29）、`papers/oa-html/`（HTML 320）。`papers/other/` 为空，付费墙论文只留元数据，不放说明文件。

### 2.3 批判产出与验收标准

**已批判 455 篇**，每篇 4 个文件：`pass1.md`（方法与统计）、`pass2.md`（证据强度与结论边界）、`pass3.md`（写作、报告规范与可复现性）、`verdict.md`（汇总与结论）。

- `python3 scripts/critique_check.py` 结果：`checked=455, problems=[]`；最高三遍相似度 0.21（阈值 0.32），平均每篇 5,323 汉字。
- 全文级批判 425 篇（93.4%），摘要级 30 篇；三校分别为：北医 182（全文 181 + 摘要 1）、中山医 181（全文 151 + 摘要 30）、河北医科 92（全文 91 + 摘要 1）。

**批判标准（由 `scripts/critique_check.py` 强制执行）**：
- 每篇三遍独立成文 + verdict，三遍 3-gram 相似度 **< 0.32**；
- 四个文件末行单独一行 `DeepSeek`；
- 仅摘要者必须标注「**非全文批判（仅摘要+元数据）**」，不得冒充全文；
- `peer_reviewed` 非 true 时，`pass3` 必含「版本与同行评审状态」小节；
- `attribution_level` 非 `department` 时，`verdict` 必写明「归属仅到院系/医院级」；
- `verdict` 必含「无法核实」清单；
- **提示词泄漏检测**：正文若含任务模板文字（`请从…角度批判` 等系统提示词残留），脚本标记为 `problems` 强制重写。

**提示词泄漏事件**：早期批次由本地 DeepSeek-R1-Distill-Qwen-1.5B 小模型批量生成，部分批次正文末段混入系统提示词残留。已逐批扫描识别 **5 组共 20 个批判文件**，隔离后重新人工/强模型生成；`critique_check.py` 已把泄漏检测并入主合同检查（见 `pass1.md` / `pass2.md` / `pass3.md` 开头的系统提示词片段模式匹配），后续所有批次自动拦截。

### 2.4 三层画像

基于 455 篇批判结果（`profile/build_profile.py` 生成，可复算）：

| 维度 | 值 |
|---|---:|
| 纳入画像的批判篇目 | 455 |
| 单位 | 3 |
| 科室（含未标注） | 49 |
| 教师（署名统计） | 87 |
| 全文级批判 | 425（93.4%） |
| 科室级可归属 | 232（51.0%） |
| 仅能到院系/医院级 | 223（49.0%） |

**评级分布**（原始词 → 归一档位）：

| 归一档位 | 篇数 | 说明 |
|---|---:|---|
| 高 | 36 | 主要分布在北医（25） |
| 中偏高 | 1 | 仅 1 篇（北医药理学系） |
| 中 | 260 | 三校均为主体 |
| 中偏低 | 14 | 中山医 10、北医 4 |
| 低 | 144 | 河北医科占 61/92（66.3%），中山医 59/181（32.6%） |

逐档对账：批次回报（`profile/critique_bjmu_batch01.json` 等 7 份历史批次报告）与画像重算分布一致（见 `profile/batch_reconciliation.csv`，全部「是」）。

**单位层对比**：北医高 25、低 24，约 1:1；中山医高 11、低 59，低明显多于高；河北医高 0、低 61，低占绝对多数。主要问题类型：设计与因果（175 / 38.5%）为三校最常见的主问题，其次统计与推断（97 / 21.3%）。

### 2.5 DOI 回验与隔离区

制度：任何一期在进入批判前，逐篇用元数据 DOI 与全文内 DOI 比对（XML 取 `pub-id-type="doi"`，PDF 取首页/次页文本，HTML 取 `citation_doi` 元标签）。不一致者记 `doi_mismatch`，**移入 `papers/_quarantine/` 保留原件、不删除**，按 DOI 反查正确 PMCID 重抓后才可进入批次；清单与结论写入 `reports/oa_integrity_audit.md`。

历史更正：早期核验正则误把 XML 里带 `assigning-authority="pmc"` 的参考 DOI 当成本文 DOI，24 篇被判「不符」；按 DOI 反查 PMCID 后全部回验通过，原始错文件现仍保留在隔离区留证。**本轮新入批零 `doi_mismatch`**：PR #21–#22 修复 PMCID 错位（manifest 的 PMCID 来自 PubMed 批量 efetch，与 pid 错位，是「DOI 不符」的真正根因），改按元数据 DOI 通过 Europe PMC `DOI:"..."` 反查正确 PMCID 后，北医 BioC 回灌 120 篇、中山医 PMC HTML 136 篇、河北医 PMC HTML 64 篇，全部逐条 DOI 回验通过。隔离区现有 `_stale_pmcid_round2/`（错位 PMCID 抓到的 46 份错页），以及此前 24 份「假 DOI 不符」XML，均作为审计留证。

### 2.6 重抓队列（等 EBI 恢复）

通道实测（见 `reports/oa_channel_ceiling.md`）：
- PMC 文章页：全部被 reCAPTCHA 挑战拦（60/60 返回约 21 KB 的 `Checking your browser` 页）
- NCBI BioC：可用但只覆盖 OA 子集，2025 年新文普遍无记录
- Europe PMC `fullTextXML`：不可用，依次观测到 ReadTimeout / HTTP 503 / HTTP 500，冷却 30 分钟一次探测
- 出版社入口：403 不硬闯，不伪造 Referer/Cookie，按政策停
- Unpaywall / OpenAlex：命中率约 38%，集中在机构仓库、Zenodo、Figshare

EBI 冷却到期后低频探测一次，返回成功即把 **63 条重抓队列**（本仓 24 + `njmu-literature` 39）按 30 篇/轮接入；返回 503/500 照记 `last_status`，不加大探测频率。

### 2.7 全国院校名录铺开进度

`roster/schools.csv` 收录医药类本科院校 **126 所**，已分批 20 所：

| 批次 | 范围 | 所数 | 状态 |
|---|---|---:|---|
| b01 | 北京、天津、河北 | 10 | 全部 `pending`（只登记名录，未采集入口） |
| b02 | 河北、山西、内蒙古 | 10 | `ok` 5、`blocked` 2、`no_static_list` 1、`render_required` 1、`blocked:403` 1 |
| 未分批 | — | 106 | 未启动 |

b02 已出数的是：山西医科（下钻 78 条）、河北医科（622 条，含主表 7 条 + 研究生院导师 PDF 622 条——两条不同路径，需合并去重）、河北中医药（子域 254 条）、内蒙古医科（子域 58 条）、长治医学院（4 条）。邢台医学院、山西医药学院、晋中健康学院、山西中医药大学 4 所仍未取得静态名单。结论：**全国铺开只完成了 b01、b02 两批的入口层工作，其余 106 所尚未动。**

## 3. 下一步工作

### 3.1 29 篇缺口的最终尝试

**中山医 7 + 河北医 16 + 北医 6 = 29 篇**：
1. EBI 恢复后把这批与 63 条重抓队列合并跑（优先级：EBI fullTextXML > BioC > PMC 文章页）；
2. 1 篇无 PMCID（中山医）单独走 Europe PMC 模糊检索（题名 + 作者 + 年份），若仍无记录则保持缺口并在 manifest 记 `no_pmcid`；
3. 重试仍为 BioC 无记录的 2025 新文，不再绕验证码，维持现状并写明原因；
4. 停投河北医科 16 篇——该校通道已测三遍（49 → 14 → 7），第三遍零新增，确认收敛；
5. 落盘即回验 DOI，不一致入隔离区；抓完重跑 `scripts/oa_counts.py`，`manifest` 缺口必须为 0。

### 3.2 重抓队列（EBI 恢复触发）

63 条队列（本仓 24 + njmu 39），按 30 篇/轮、并发 3、单请求 15 秒、退避 3/6/12 秒。队列来源：
- 本仓 24 条 = 北医 126 缺口中走 EBI 通道可覆盖的 182 篇减去已补；具体清单在 `reports/oa_channel_ceiling.md`。
- `njmu-literature` 39 条由 `njmu-literature` 仓维护，不在本仓，不跨仓操作。

### 3.3 北医 126 条走通的 182 之外的剩余

北医 manifest 182 / access=oa 188 / 缺口 6（6 条 access=oa 但未入 manifest）。这 182 条由 PR #32（BioC 回灌 +120）、PR #21（PMC HTML 首轮）补齐；剩余 6 条在 manifest 中**尚未出现**，需等 EBI 恢复后把它们从 access=oa 池拉进 manifest 再抓。

### 3.4 摘要级升级批（30 篇）

当前 30 篇摘要级批判（北医 1、中山医 28、河北医 1）**全部有本地文件**（10 PDF + 20 HTML），只是历史上按摘要先批判了。单独成批升级：逐篇 DOI 回验（PDF 抽首页/次页、HTML 抽 citation_doi、XML 抽 article-id），通过后重写为全文级批判。这条线独立于缺口补抓，不混批。

### 3.5 全国铺开

**先补 b01 十所**：全部仍为 `pending`。按「官网 → 师资队伍页 → 研究生院导师名单（PDF/Excel）→ 院系子站 → 附属医院专家页」顺序探测，逐校在 `roster/sources.csv` 落状态（`ok / empty / duplicated / skipped / render_required / unavailable`）。河北医科的经验（研究生院导师公示 PDF，622 条）说明导师名单是最稳的入口。

**再收 b02 未完成 4 所**：JS 壳的（邢台医学院、山西中医药大学）去源码找 XHR/JSON 接口；域名无解析的（山西医药学院、晋中健康学院）不再重试；`blocked:403` 的长治医学院改走研究生院、招生简章的静态附件。

**b02 名册合并去重**：`roster_b02.csv` / `roster_sxmu.csv` / `roster_czmc.csv` / `roster_subdomain.csv` 按「同机构同名归并、跨院系同名保留并标注」合并，去重后再做 50 人校准；未达 ≥300 人密度的院校不估算补人。

**再开 b03 起的新批次**：每批 10 所，按省份整批推进，每批产出 coverage 表（入口、可达性、抽取条数、阻塞原因）。未取得静态可核名单的院校只记状态，不进入名册与论文阶段。

### 3.6 每校批判批次排产规则（当前三校已收口）

三校 455 篇目均已批判，**当前无新篇可排**。新增批次（来自 29 篇缺口或后续院校）的排产规则：

1. **唯一依据**：`scripts/oa_counts.py` 返回的 `manifest` 缺口（= `os.path.exists()` 为 False 的篇目）与 `critique_check.py` 未覆盖的 manifest 篇目。`access=oa` 标记、manifest `status=ok`、代表作 `pdf_path`、抓取日志「成功」条数，一律不得用于排批。
2. **三道门槛**：① 逐篇 DOI 回验通过（不符者入隔离区并重抓）；② 文本供给就位（`critiques/_texts/<pid>.txt`，首部写明 `SOURCE: fulltext` 或 `SOURCE: abstract`）；③ 批次清单登记在 `critiques/_batches/<校>_batchNN.txt`。
3. **批大小**：单批上限 30 篇，按 `todo_local` 封顶，不足不凑数。
4. **排序**：全文级优先于摘要级；同校内按 pid 升序稳定排序。
5. **交付方式**：每篇 4 个文件；分支 `critique/<校拼音>-batchNN`；PR 以 **merge commit** 合并，不 squash、不 force push、不删分支。
6. **验收**：批后跑 `python3 scripts/critique_check.py --pids ...`，`problems` 必须为空。

### 3.7 待清理与更正

- **PR #19**（去重口径）：早报提到「未合并」，现已合入（merge commit `a0586c7`），`scripts/common.py` 与 `oa_counts.py` 均已改为 pid 去重。
- **PR #36–#40 区间**：待推送的 5 组 20 文件提示词泄漏重写分支，应逐一走 PR 并由 `critique_check.py` 把关。
- **`38291510` 登记补齐**：有批判、有文本、有 manifest、有全文（HTML），但 `papers_*.jsonl` 缺失归属字段——补 `institution=中山医` 并按批次重算画像。
- **审计报告更新**：`reports/oa_integrity_audit.md` 的「仍待重抓」6 篇早报已更正，本次再核确保无残留过期段落。
- **旧文档交叉引用**：`work_status_2026-12-19_evening.md` 与 `oa_gap_closure_2026-12-19.md` 中的「186/186 manifest」现已推进到 455/455，两处文档保留原意但数字需按基线更新，不在本文件处理。

## 4. 通道能力总表（采集线已收口）

| 通道 | 现状 | 覆盖场景 | 备注 |
|---|---|---|---|
| PMC 文章页（HTML） | 反爬挑战 | — | 60/60 返回 reCAPTCHA；本轮未作为主通道 |
| NCBI BioC（PMC OA 子集） | 可用但限于老文 | 北医 120 / 中山医— / 河北医— | PR #32 北医回灌主力；中山医/河北医新文多无记录 |
| Europe PMC `fullTextXML`（EBI） | 限流/不可用 | — | ReadTimeout + HTTP 503/500；冷却 30 分钟探测 |
| 出版社 PDF/HTML | 大量 403 | — | 不伪造 Referer/Cookie，按政策停 |
| Unpaywall / OpenAlex | 命中率约 38% | — | 机构仓库 / Zenodo / Figshare 有命中；商业出版社覆盖不到 |

## 5. 待核实事项

| 事项 | 现状 | 需要什么 |
|---|---|---|
| 29 篇缺口里 1 篇无 PMCID 的具体归属 | 中山医，Europe PMC DOI 查不到 PMCID | 题名 + 作者 + 年份模糊检索，仍无记录则正式记 `no_pmcid` |
| 北医 126 / access=oa 池剩余 | PR #32 回灌 120 篇，还差 6 篇未入 manifest | 等 EBI 恢复后整批重拉 |
| 20 篇提示词泄漏文件重写的最终落地 | 分支已推送，PR 待合 | 合入后重跑 `critique_check.py` 并抽样人工复核观点是否被模型模板污染 |
| 46 份错位 PMCID 抓的错页隔离留存 | `papers/_quarantine/_stale_pmcid_round2/` | 审计留证，**不删除**，后续如需清理应单独走 PR |
| `38291510` 归属 | 有批判、有文本、有 manifest（中山医），`papers_*.jsonl` 缺字段 | 补 `institution=中山医` 并重新纳入画像 |
| 期刊分区与影响因子 | 未接入 JCR / 中科院分区 | 外部数据源，当前**无法核实** |
| b02 名册 1,669 条跨文件重复 | 未合并去重 | 合并去重后再报人数，不得沿用旧数 |

## 6. 数字复算方法

```bash
# 基线
git log -1 --oneline                       # 9d2fc0f

# 三校 manifest 篇目 / 有实体文件 / 文件构成
python3 scripts/oa_counts.py

# 批判总数、四件套自检、提示词泄漏检测
python3 scripts/critique_check.py

# 缺口（access=oa 但无全文）
python3 - <<'PY'
import json, os
has = {f.split('.')[0] for d in ("papers/oa","papers/oa-html")
       for f in os.listdir(d) if f.endswith(('.pdf','.xml','.html'))}
access_oa = set()
for s in ("北医","中山医","河北医科"):
    for l in open(f"metadata/papers_{s}.jsonl",encoding="utf-8"):
        if l.strip() and json.loads(l).get("oa"):
            access_oa.add(str(json.loads(l)["pid"]))
print("access=oa 总数",len(access_oa))
print("有全文 pid",len(has))
print("缺口",len(access_oa - has))
PY

# 画像总览
cat profile/profile_report.md | head -20
```

复算结果：manifest 455 / 有实体文件 455 / PDF 106 / XML 29 / HTML 320；批判 455，`problems: []`；缺口 29；评级高 36 / 中偏高 1 / 中 260 / 中偏低 14 / 低 144。

> **作废说明（2026-12-20）**：上句评级分布为第二版口径，其中的「高 36」因 `parse_rating` 回退行未剥关键词而偏高，现作废。现行 495 篇口径为 高 6 / 中偏高 11 / 中 284 / 中偏低 41 / 低 153，见 `profile/README.md` §3.1 与 `profile/test_parse_rating.py`。
