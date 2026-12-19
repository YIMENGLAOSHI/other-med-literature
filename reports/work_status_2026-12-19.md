# 工作情况说明：全国其他医学院校文献收集与批判

- 日期：2026-12-19
- 统计基线：`main` @ `e643f39`（PR #18 合并后）
- 计数单位：**篇目（pid）**，同一 pid 的多轮抓取记录只计一次
- 复算方法：见第 5 节，命令可直接重跑

> 口径提示：`main` 上的 `scripts/common.py` 目前仍按 manifest **行**计数，`python3 scripts/common.py 中山医` 会输出 `total=54 / local=31`，而同一结果的 `paths` 只有 24 个 pid，两者自相矛盾。按 pid 去重的修正已提交为 PR #19（`fix/count-dedup`），**截至本说明编写时仍未合并**。本文一律采用去重后的篇目数（151 / 99 / 52），并对每篇逐条跑 `os.path.exists()` 复算，与去重结果一致。

## 摘要

| 指标 | 值 |
|---|---:|
| 进入论文阶段的院校 | 3 所（北医、中山医、河北医科） |
| 论文元数据 | 928 篇 |
| OA 标记 / 付费墙 | 484 / 444 |
| 已入册论文篇目（OA 抓取清单） | 151 篇 |
| 仓内确有全文文件 | 99 篇（70 PDF + 29 XML，233 MB） |
| 缺文件 | 52 篇（全部有 PMCID） |
| 有文件且未批判 | 0 篇 |
| 已批判 | 127 篇（全文级 72 / 摘要级 55） |
| 全国医药类本科名录 | 126 所，已分批 20 所，其余 106 所未动 |

## 1. 仓库定位与隔离边界

本仓（`other-med-literature`，**私有**）用于收集全国其他医学院校的公开师资名册、论文元数据与开放获取全文，并对论文逐篇做独立批判。首批对象为协和、北医、复旦上医、上交医、浙大医、中山医、华西、湘雅、同济医、首医、中国医大、南方医大 12 所；实际推进到论文阶段的是北医、中山医、河北医科 3 所。

**隔离声明（硬规则）**：本仓内容永不与其他仓库混同——不共享数据、不复制其他仓库的文件、不设 submodule、不共用凭据或发布流程；跨仓引用只以 DOI、公开 URL 等只读标识出现。与 `njmu-literature`（南京医科大学）完全隔离，两边各自独立采集、独立存储、独立发布，不在本仓存放对方仓库的任何文件，也不引用其内部路径。细则见 `ISOLATION.md`，逐文件登记见 `PROVENANCE.csv`（本说明入库后 546 条，其中 PDF 70 个）。

## 2. 现状

### 2.1 已入册学校与名册人数

| 学校 | 名册文件 | 条数 | 唯一姓名 | 状态 |
|---|---|---:|---:|---|
| 北京大学医学部 | `roster/roster.csv` | 391 | 387 | 已过校准，进入论文阶段 |
| 中山大学中山医学院 | `roster/roster.csv` | 226 | 226 | 已过校准，进入论文阶段 |
| 河北医科大学 | `roster/roster_hebmu.csv` | 622 | 590 | 已过校准，进入论文阶段 |
| b02 十校（主表） | `roster/roster_b02.csv` | 36 | 29 | 未达密度，未进校准 |
| 山西医科大学（下钻） | `roster/roster_sxmu.csv` | 78 | 76 | 未达密度，未进校准 |
| 长治医学院 | `roster/roster_czmc.csv` | 4 | 4 | 未达密度，未进校准 |
| 河北中医药大学、内蒙古医科大学（子域补充） | `roster/roster_subdomain.csv` | 312 | 191 | 尚未并入主表 |

合计 1,669 条；跨文件存在重复，**未做合并去重**，不能当作去重人数引用。

三校校准结论（50 人抽样、逐例人工复核，阈值 5%）：北医 usable 40 / 误配 0，中山医 usable 40 / 误配 1（2.5%），河北医科 usable 24 / 误配 0，均放行进入论文元数据阶段。b02 十校均未达 ≥300 人密度，按规则不校准、不估算补人。

### 2.2 论文元数据与 OA 全文存量

元数据（`metadata/papers_*.jsonl`）：928 篇，北医 399、中山医 334、河北医科 195；其中标 `oa=true` 484 篇（188 / 188 / 108），付费墙 444 篇（211 / 146 / 87）。代表作清单 265 篇（109 / 109 / 47），覆盖 38 / 40 / 19 位教师。

OA 抓取清单（`metadata/oa_manifest_*.jsonl`）按 pid 去重后的实况：

| 学校 | 篇目 | 有实体文件 | 无文件 | 缺文件原因（按 pid 取最坏状态） |
|---|---:|---:|---:|---|
| 北医 | 62 | 62 | 0 | — |
| 中山医 | 47 | 24 | 23 | `http_403` 17、`throttled` 4、`doi_mismatch` 2 |
| 河北医科 | 42 | 13 | 29 | `http_403` 23、`doi_mismatch` 6 |
| **合计** | **151** | **99** | **52** | — |

- manifest 实际有 158 行，中山医 54 行对应 47 篇（7 个 pid 各 2 行），差额全部来自多轮抓取，不是漏计。
- 落盘文件与篇目一一对应：`papers/oa/` 99 个文件 = 70 PDF + 29 XML，合计 233 MB。
- `papers/other/` 只有占位文件：付费墙论文按口径只留元数据，不放说明文件。
- 52 篇缺文件**全部有 PMCID**，这是下一步 PMC 通道可行的前提。

### 2.3 批判产出与验收标准

已批判 127 篇，每篇 4 个文件：`pass1.md`（方法与统计）、`pass2.md`（证据强度与结论边界）、`pass3.md`（写作、报告规范与可复现性）、`verdict.md`（汇总与结论）。127 个目录四件套齐全，`python3 scripts/critique_check.py` 结果 `problems: []`，最高三遍相似度 0.17，平均每篇 5,513 个汉字。

| 学校 | 已批判 | 全文级 | 摘要级 | 其中「有本地文件但按摘要批判」 |
|---|---:|---:|---:|---:|
| 北医 | 62 | 61 | 1 | 1 |
| 中山医 | 33 | 10 | 23 | 14 |
| 河北医科 | 31 | 1 | 30 | 12 |
| 未归属（pid 38291510） | 1 | 0 | 1 | 0 |
| **合计** | **127** | **72** | **55** | **27** |

- 按 manifest 口径，已批判覆盖 126/151；未批判 25 篇（中山医 14、河北医科 11）**全部无本地文件**，因此「有文件且未批判」为 0。
- 另有 1 篇（`38291510`）有批判目录与文本、`PROVENANCE.csv` 记 `kind=other`，但不在任何 manifest 与 `papers_*.jsonl` 中，属于登记缺口，见第 4 节。
- 批判标准（写入 `DATA_POLICY.md` 第 6 节并由脚本强制）：
  - 每篇三遍独立成文 + verdict，三遍 3-gram 相似度 **< 0.32**；
  - 四个文件末行单独一行 `DeepSeek`；
  - 仅摘要者必须标注「**非全文批判（仅摘要+元数据）**」，不得冒充全文；
  - `peer_reviewed` 非 true 时，`pass3` 必须含「版本与同行评审状态」小节；
  - `attribution_level` 非 `department` 时，`verdict` 必须写明「归属仅到院系/医院级」；
  - `verdict` 必须含「无法核实」清单。

### 2.4 DOI 回验与隔离区

制度：任何一期在进入批判前，逐篇用元数据 DOI 与全文内 DOI 比对（XML 取 `pub-id-type="doi"`，PDF 取首页/次页文本）。不一致者记 `doi_mismatch`，**移入 `papers/_quarantine/` 保留原件、不删除**，按 DOI 重抓并复核后才可进入批次；清单与结论写入 `reports/oa_integrity_audit.md`。

- 北医审计 62 篇：DOI 一致 38、不符 24、无法判定 0；24 份原始错文件全部留在 `papers/_quarantine/`（现存 24 个文件）。
- 其中 18 篇已在 `critique/bjmu-batch01` 按 DOI 重抓回填；其余 6 篇（`26130661`、`26540345`、`30005964`、`31970415`、`32483447`、`32587768`）经本轮复核，`papers/oa/` 内 XML 的 `pub-id-type="doi"` 与元数据一致。审计报告中「仍待重抓」一段已过期，应随本次说明更新。
- 中山医、河北医科的 manifest 另有 `doi_mismatch` 8 篇（2 + 6），均无落盘文件，尚待按 DOI 重抓。

### 2.5 全国院校名录铺开进度

`roster/schools.csv` 收录医药类本科院校 **126 所**，已分批 20 所：

| 批次 | 范围 | 所数 | 状态 |
|---|---|---:|---|
| b01 | 北京、天津、河北 | 10 | 全部 `pending`（只登记名录，未采集入口） |
| b02 | 河北、山西、内蒙古 | 10 | `ok` 5、`blocked` 2、`no_static_list` 1、`render_required` 1、`blocked:403` 1 |
| 未分批 | — | 106 | 未启动 |

b02 已出数的是山西医科（下钻 78 条）、河北医科（622 条）、河北中医药（子域 254 条）、内蒙古医科（子域 58 条）、长治医学院（4 条）；`roster_b02.csv` 主表另有 36 条零散条目（含河北医科大学临床学院 7 条），与上述文件存在重叠。邢台医学院、山西医药学院、晋中健康学院、山西中医药大学 4 所仍未取得静态名单。结论：**全国铺开只完成了 b01、b02 两批的入口层工作，其余 106 所尚未动。**

### 2.6 当前卡点

1. **52 篇缺文件**：`http_403` 40 篇（中山医 17、河北医科 23）、`throttled` 4 篇（中山医）、`doi_mismatch` 8 篇（中山医 2、河北医科 6）。
2. **EBI 限流**：Europe PMC `fullTextXML` 大批 ReadTimeout，已设 30 分钟冷却 + 连续 3 次失败熔断，避免空转。
3. **PMC OA Service 覆盖不全**：可达（1.3 秒返回），但只在 OA 子集内有链接，北医 60 篇样本全部 `no_fulltext`，属真实无全文，不计入失败率。
4. **出版社 PDF 直连 403**：按口径不伪造 Referer/Cookie，不绕付费墙，403 统一记 `http_403`。
5. **静态抓取拿不到 JS 壳页面**：容器内 chromium 为受管包装器，无法执行渲染；`web.archive.org`、DoH、`r.jina.ai` 在本环境均不可用（见 `reports/method_network.md`）。

## 3. 下一步工作

### 3.1 52 篇缺口补抓路线

**通道 A：PMC 网页全文（首选）**
52 篇全部有 PMCID，直接走 `https://pmc.ncbi.nlm.nih.gov/articles/PMCxxxxxxx/` 取服务端渲染的正文页，落盘 HTML 后转文本，按 XML 同一规则抽取 DOI 与元数据比对；对确认在 OA 子集的篇目，再用 PMC OA Service（`oa.fcgi?id=PMCxxxx`）取 tgz/PDF 原件。该域名与 EBI 不同域，不受当前限流影响。

**通道 B：EBI 限流恢复后补队列**
4 篇 `throttled`（均为中山医）排入队列最前，冷却期内直接跳过；限流恢复后优先用 `fullTextXML`（原件质量最好），落盘前用 XML 内 `pub-id-type` 复核 DOI。断点续跑，不重复请求已入库篇目。

**通道 C：出版社 403 绕行**
40 篇 `http_403` 不硬闯：改用出版社官方 OA 页面，以及 Unpaywall / OpenAlex `best_oa_location` 指向的机构仓库、Zenodo、Figshare 等第三方副本（该通道此前已成功入库 23 篇）。**不伪造 Referer/Cookie、不碰付费墙、不使用 Sci-Hub**；仍拿不到的保持无文件状态并写明原因，不凑数。

**共性要求**
- 落盘即回验：DOI 与元数据一致才进 `papers/oa/` 并在 `PROVENANCE.csv` 登记；不一致入 `papers/_quarantine/`，按 DOI 重抓。
- 节奏沿用 `reports/oa_batch01.md`：每轮上限 60 篇、并发 3、单请求 15 秒、退避 3/6/12 秒、失败分类写 manifest。
- 抓完一批后重跑 `count_local_files()`，`missing` 必须与缺口清单对得上；报数同时给分母与缺失原因。

### 3.2 全国铺开进度安排

- **先补 b01 十所**（现全部 `pending`）：按「官网 → 师资队伍页 → 研究生院导师名单（PDF/Excel）→ 院系子站 → 附属医院专家页」的顺序探测，逐校在 `roster/sources.csv` 落状态（`ok / empty / duplicated / skipped / render_required / unavailable`）。河北医科的经验（研究生院导师公示 PDF，622 条）说明导师名单是最稳的入口。
- **再收 b02 未完成的 5 所**：`no_static_list` 的邢台医学院与 `render_required` 的山西中医药大学，去源码里找 XHR/JSON 接口，找不到就维持现状；域名无解析的山西医药学院、晋中健康学院不再重复重试；`blocked:403` 的长治医学院改走研究生院、招生简章的静态附件。河北医科大学临床学院主表已有 7 条，其子域 `lcyxy.hebmu.edu.cn` 无解析，暂维持现状。
- **b02 名册合并去重**：把 `roster_b02.csv`、`roster_sxmu.csv`、`roster_czmc.csv`、`roster_subdomain.csv` 按「同机构同名归并、跨院系同名保留并标注」的既有规则合并，去重后再做 50 人校准；未达 ≥300 人密度的院校不估算补人。
- **再开 b03 起的新批次**：每批 10 所，按省份整批推进，每批产出一张 coverage 表（入口、可达性、抽取条数、阻塞原因）。未取得静态可核名单的院校只记状态，不进入名册与论文阶段。

### 3.3 每校批判批次排产规则

1. **唯一依据**：`count_local_files(school, done)` 返回的 `todo_local`（有实体文件且未批判的篇目数）。`access=oa` 标记、manifest 的 `status=ok`、代表作 `pdf_path`、抓取日志的「成功」条数，一律不得用于排批。
2. **三道门槛**：① 逐篇 DOI 回验通过（不符者入隔离区并重抓）；② 文本供给就位（`critiques/_texts/<pid>.txt`，首部写明 `SOURCE: fulltext` 或 `SOURCE: abstract`）；③ 批次清单登记在 `critiques/_batches/<校>_batchNN.txt`。
3. **批大小**：单批上限 30 篇（与中山医、河北医科 batch01 规模一致），实际按 `todo_local` 封顶，**不足不凑数**；`todo_local=0` 时不排批判批，转去补抓。
4. **排序**：全文级优先于摘要级；同校内按 pid 升序稳定排序；跨校按北医 → 中山医 → 河北医科轮转，谁有 `todo_local` 谁上。
5. **交付方式**：每篇 4 个文件；分支 `critique/<校拼音>-batchNN`；PR 以 **merge commit** 合并，不 squash、不 force push、不删分支。
6. **验收**：批后跑 `python3 scripts/critique_check.py --pids ...`，`problems` 必须为空（相似度 < 0.32、末行 `DeepSeek`、摘要级标注齐全、两项合同小节齐全）；PR 描述里写清分母、覆盖篇目与缺失原因。
7. **摘要级升级批单列**：现有 27 篇「有本地文件但仍为摘要级」不混入新批次，单独成批，先 DOI 回验再重写为全文级批判。

### 3.4 存量清理

- **27 篇摘要级升级**：北医 1、中山医 14、河北医科 12；先逐篇 DOI 回验（XML 篇可直接核，PDF 篇需抽首页/次页文本），通过后整批重写。
- **`38291510` 登记补齐**：补 manifest 与 `papers_*.jsonl` 条目，或在 `PROVENANCE.csv` 明确其来源，避免统计口径外挂。
- **PR #19 处置**：合并或关闭，避免 `scripts/common.py` 在不同分支给出两套数字。
- **更新审计报告**：`reports/oa_integrity_audit.md` 的「仍待重抓」6 篇已补齐并复核，应改为「已回填」并注明复核日期。

## 4. 待核实事项

| 事项 | 现状 | 需要什么 |
|---|---|---|
| 北医名册条数 | `reports/density_report.md` 记 392 条 / 388 唯一，`roster.csv` 实为 391 / 387，差 1 | 核对当时是否含 1 条同名合并或重复行 |
| `38291510` 归属 | 有批判、有文本，无 manifest / papers 记录 | 确认所属学校与入册路径 |
| 27 篇「有文件但摘要级」 | 本次只对其中 XML 篇做了 DOI 复核，PDF 篇未逐篇回验 | 对 PDF 篇抽首页/次页 DOI 比对 |
| 期刊分区与影响因子 | 未接入 JCR / 中科院分区 | 外部数据源，当前**无法核实** |
| b02 名册 | 1,669 条含跨文件重复 | 合并去重后再报人数 |

## 5. 数字复算方法

```bash
# 基线
git log -1 --oneline                       # e643f39 Merge pull request #18

# 各校篇目 / 有实体文件 / 无文件（注意：main 当前按 manifest 行计数）
python3 scripts/common.py 北医
python3 scripts/common.py 中山医            # 会输出 total=54 / local=31 / paths=24，自相矛盾
python3 scripts/common.py 河北医科

# 批判篇数与四件套自检
ls -d critiques/*/ | grep -v -E '_batches|_texts' | wc -l
python3 scripts/critique_check.py

# 按 pid 去重后的篇目统计（本文采用的口径）
python3 - <<'PY'
import json, os
tot = loc = 0
for s in ["北医", "中山医", "河北医科"]:
    by = {}
    for line in open(f"metadata/oa_manifest_{s}.jsonl", encoding="utf-8"):
        if line.strip():
            r = json.loads(line)
            by.setdefault(str(r["pid"]), []).append(r)
    local = 0
    for pid, grp in by.items():
        cands = [r["path"] for r in grp if r.get("path")]
        cands += [f"papers/oa/{pid}.{e}" for e in ("pdf", "xml")]
        local += any(os.path.exists(c) for c in cands)
    print(s, "篇目", len(by), "有文件", local, "无文件", len(by) - local)
    tot += len(by); loc += local
print("合计", tot, "有文件", loc, "无文件", tot - loc)
PY
```

复算结果：北医 62/62、中山医 47/24、河北医科 42/13，合计 **151 篇目 / 99 有实体文件 / 52 无文件**，与 PR #19 的去重口径一致。
