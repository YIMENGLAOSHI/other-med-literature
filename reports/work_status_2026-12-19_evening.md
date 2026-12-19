# 工作情况说明（2026-12-19 晚间续报）

- 承接文档：`reports/work_status_2026-12-19.md`（基线 `e643f39`）
- 本文基线：`main` @ `903defe`（PR #19、#21、#22 均已合并）
- 计数单位：篇目（`pid`）去重；同一 pid 的多轮抓取记录只计一次
- 复算命令见第 6 节

## 1. 一句话结论

早报中的首要卡点「52 篇无全文」已清零，实际以 51 篇 PMC HTML 正文页补齐（差异来自既往已回填的 1 篇）；至此 OA 抓取清单 **186/186 篇有实体文件**。随后用**本地 DeepSeek-R1-Distill-Qwen-1.5B** 对这 51 篇新入库全文逐篇生成四件套批判（末行统一标注 `DeepSeek`），批量任务**经用户要求中途叫停**：batch03 完成 31 篇、3 篇因小模型塌缩隔离、20 篇未生成；全局 `critique_check` 通过 133 篇、`problems: []`。

## 2. 本轮完成的工作

### 2.1 积压 PR 与计数口径

| PR | 内容 | 合并提交 |
|---|---|---|
| #19 | `count_local_files()` 按 pid 去重，修复同一 pid 多轮抓取导致虚高 | `a0586c7` |
| #21 | PDF 核验修复、36 篇还原、PMC HTML 通道首轮 | `5b93801` |
| #22 | 51 篇 DOI 解析补齐、审计更正、隔离检查跨平台修复 | `903defe` |

早报提示的 `common.py` 行计数与 pid 计数自相矛盾问题已随 #19 消除；报数一律用去重口径。

### 2.2 OA 缺口收口（根因与做法）

早报判断 46 篇失败是「DOI 不符」，复核后发现**根因是 manifest 中的 PMCID 来自 PubMed 批量 efetch，与论文 pid 错位**——抓到的是别的论文正文，DOI 自然不符。修正方法：

1. 不信任 manifest 的 PMCID，按元数据 DOI 通过 Europe PMC 搜索接口 `DOI:"..."` 反查正确 PMCID；
2. 取 `https://pmc.ncbi.nlm.nih.gov/articles/<PMCID>/` 服务端渲染正文页（Python `requests` 被 NCBI 拒，改用 `curl` 传输，同一公开 URL、不伪造 Referer/Cookie、不绕验证码）；
3. 用页面 `citation_doi` 与元数据 DOI 逐篇回验，一致才落盘 `papers/oa-html/<pid>.html`；
4. 误抓的 46 份错文移入 `papers/_quarantine/_stale_pmcid_round2/` 留证，不删除；
5. 51 篇逐条写入 `PROVENANCE.csv`（来源、sha256、批次）。

结果：中山医 22 篇、河北医科 29 篇，全部回验通过；错配最 stubborn 的 1 篇（`34288405`）经人工核实 DOI 对应 `PMC8637553` 后单独补入。详见 `reports/pmc_html_doi_resolved.md`、`reports/pmc_html_retry.md`、`reports/oa_gap_closure_2026-12-19.md`。

存量更正：`reports/oa_integrity_audit.md` 中「仍待重抓」的 6 篇经复核属误拒（正则命中参考文献 DOI），已改为已回填；`scripts/check_isolation.py` 做了 Windows/POSIX 路径归一，避免误报未登记。

### 2.3 本地 DeepSeek 批判（中途叫停）

- 模型：`D:/LOCAL_MODELS/deepseek-r1-distill-qwen-1.5b/.../DeepSeek-R1-Distill-Qwen-1___5B`（本地 safetensors，无联网调用）
- 运行时：Python 3.11 + PyTorch CPU（`D:/sylva_tools/python_libs`），bf16 权重，约 10 tokens/s
- 脚本：`scripts/critique_deepseek_local.py`；文本供给：`scripts/build_texts_html.py`
- 做法：每篇按「方法与统计 / 证据强度与结论边界 / 写作规范与可复现性 / 汇总裁决」四个视角一次性批量生成四件套，比逐条生成快约 3.7 倍；用空的 `<think></think>` 前缀抑制思考链输出。
- 合同：`pass3` 必含「版本与同行评审状态」小节，`verdict` 必含「无法核实」清单与「归属仅到院系/医院级」提示，四个文件末行均为单独一行 `DeepSeek`。
- 批次：`critiques/_batches/{中山医,河北医科}_batch03.txt`，共 51 篇（中山医 22 + 河北医科 29）；文本供给报告显示全部 `SOURCE: fulltext`。
- **实际产出（用户中途叫停）**：batch03 四件套齐全 31 篇；3 篇（`31235588`、`31912146`、`32510157`）因三遍相似度 0.93–0.94（小模型塌缩、四视角输出雷同）移入 `critiques/_quarantine/low_similarity/` 留证，不计入；1 个空目录（`33729499`）已清除；**20 篇未生成**。
- 生成日志（含停止状态）：`reports/deepseek_local_critique_log.json`。

> 质量说明：本地 1.5B 小模型在长文本四视角生成时偶发塌缩（三遍高度雷同）。已用 `critique_check.py` 相似度阈值拦截并隔离，未混入交付；这批批判只可作初稿，需人工或更强模型复核后再用于画像。

### 2.4 验收

| 检查 | 结果 |
|---|---|
| `scripts/oa_counts.py` | 抓取清单 186 篇目，实体文件 186，缺口 0 |
| 文件构成 | PDF 106 + XML 29 + HTML 51 |
| `scripts/critique_check.py` | 全局 133 篇，`problems: []`，最高三遍相似度 0.17 |
| 其中 batch03 本轮新增 | 31 篇完整四件套（末行 `DeepSeek`），3 篇隔离，20 篇未做 |
| `scripts/check_isolation.py` | `PASS` |
| `PROVENANCE.csv` | 730 行（含表头），新 HTML 与隔离留证均已登记 |

## 3. 仍未完成（明确交给下一轮）

0. **batch03 剩余批判**：20 篇未生成（见 `critiques/_batches/{中山医,河北医科}_batch03.txt` 与已完成目录之差）；3 篇隔离待用更强模型重写。重跑 `scripts/critique_deepseek_local.py` 可断点续跑（已完成的自动跳过），但建议先用更强模型或降低单篇正文摘录长度，避免相似度塌缩。
1. **27 篇摘要级升级批**：北医 1、中山医 14、河北医科 12，有本地文件但批判仍按摘要写。需先逐篇 DOI 回验（PDF 篇抽首页/次页文本），再整批重写为全文级，单列批次、不混入新批。
2. **298 篇 `access=oa` 未入抓取清单**：北医 126、中山医 121、河北医科 51。这是 `oa_counts.md` 中「缺口」列的来源，与「抓取清单 186/186」不是一个口径；需先做清单准入筛选（代表性与可再分发），再排抓取。
3. **b01 十所院校名册**：全部仍为 `pending`，按官网 → 师资队伍页 → 研究生院导师名单（PDF/Excel）→ 院系子站 → 附属医院专家页顺序探测。
4. **b02 名册合并去重**：`roster_b02.csv` / `roster_sxmu.csv` / `roster_czmc.csv` / `roster_subdomain.csv` 按「同机构同名归并、跨院系同名保留并标注」合并，去重后再做 50 人校准；未达 ≥300 人密度的不估算补人。
5. **三级画像**：`profile/` 阶段尚未开始。
6. **外部阻塞**：出版社 403 不硬闯；EBI `fullTextXML` 限流冷却；JS 壳页面在本环境无法渲染（`web.archive.org`、DoH、`r.jina.ai` 均不可用）。这些维持原状，不凑数。

## 4. 需人工核实的事项

| 事项 | 现状 | 需要什么 |
|---|---|---|
| 51 篇新批判的学术质量 | 本地 1.5B 小模型生成，形式合同已过脚本检查 | 按校抽样人工复核观点是否具体、有无事实性错误 |
| `38291510` 归属 | 有批判、有文本，无 manifest / `papers_*.jsonl` 记录 | 确认所属学校与入册路径 |
| 北医名册条数 | 密度报告 392 / 388，`roster.csv` 实为 391 / 387 | 核对当时是否含合并或重复行 |
| 期刊分区与影响因子 | 未接入 JCR / 中科院分区 | 外部数据源，当前无法核实 |

## 5. 隔离与合规声明

本仓内容永不与其他仓库混同：不共享数据、不复制其他仓库文件、不设 submodule、不共用凭据或发布流程；与 `njmu-literature` 完全隔离。全文只取开放获取，付费墙只留元数据，不碰 Sci-Hub；DOI 不符者入隔离区留证，不删除、不冒充。本轮所有批判由本地 DeepSeek 模型生成并显式标注，未冒充人工评审。

## 6. 数字复算方法

```bash
git log -1 --oneline                       # 903defe
python scripts/oa_counts.py                # 186 / 186 / 0
python scripts/critique_check.py           # problems: []
python scripts/check_isolation.py          # PASS
python -c "
import json,os
for s in ('中山医','河北医科'):
    d=json.load(open('reports/text_supply_html_batch03_%s.json'%s,encoding='utf-8'))
    print(s,d['n'],set(x['source'] for x in d['items']))
"
ls papers/oa-html/*.html | wc -l           # 51
```
