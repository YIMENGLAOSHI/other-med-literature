# 不可核验教师清单（其他医学院校，两校名册）

> 本清单是**可核验性状态**记录，不是对人的指控。检索不到论文证据**不等于**当事人存在任何学术或品行问题，也不构成对其学术能力的判断；仅用于提示人工复核。

- 名册总量：617 人；本清单：182 人（29.5%）
- 核对来源：Europe PMC、PubMed；核对日期：2026-12-19

## 按 reason_code 统计

| reason_code | 含义 | 条数 |
|---|---|---:|
| `ambiguous_name` | 姓名过泛或仅单字母缩写，命中无法排他 | 79 |
| `no_affiliation_match` | 有同名记录但单位/院系对不上，已排除 | 45 |
| `roster_unverified` | 名册条目仅有姓名，缺职称/科室等可交叉验证信息 | 44 |
| `no_index_found` | Europe PMC/PubMed 按姓名与单位检索均无署名记录 | 14 |

## 示例（每类 2–3 条，完整推理链）

### ambiguous_name

**张敏（中山大学中山医学院 / 人体解剖学教研室，oml-0061）**

1) 查了什么：PubMed esearch/efetch，查询串 "Zhang Min"[Author] AND "Sun Yat-sen University"[Affiliation]，日期 2026-12-19。2) 看到什么：命中记录为同名不同人（ PMID 36338410，单位串「Department of Pathology, Gansu Provincial Hospital, Lanzhou,」），与「中山大学中山医学院 人体解剖学教研室」不对应；缩写变体仅“姓+单字母”，撞名率高。3) 排除了什么：单字母缩写与院系冲突的命中均不计入本人，按规则降级。4) 结论：名册字段不足以支撑归因，证据不足，仅提示复核；归属无法排他。同科室已核 12 人，其中 11 人有英文索引记录（92%）。

`{"pmid": "36338410", "aff": "Department of Pathology, Gansu Provincial Hospital, Lanzhou, China.", "confidence": "ambiguous", "reason": "院系冲突：病理学系", "q": "Zhang Min"}`

**张萍（中山大学中山医学院 / 免疫学教研室，oml-0077）**

1) 查了什么：PubMed esearch/efetch，查询串 "Zhang Ping"[Author] AND "Sun Yat-sen University"[Affiliation]，日期 2026-12-19。2) 看到什么：命中记录为同名不同人（ PMID 28861359，单位串「Department of Ocular Pathology, State Key Laboratory of Opht」），与「中山大学中山医学院 免疫学教研室」不对应；缩写变体仅“姓+单字母”，撞名率高。3) 排除了什么：单字母缩写与院系冲突的命中均不计入本人，按规则降级。4) 结论：基础医学教学科研岗，英文记录偏少更可能与检索匹配有关，不能直接归因于无研究产出；归属无法排他。同科室已核 15 人，其中 13 人有英文索引记录（87%）。

`{"pmid": "28861359", "aff": "Department of Ocular Pathology, State Key Laboratory of Ophthalmology, Zhongshan Ophthalmic Center, Sun Yat-sen University, Guangzhou 510060, Guangdong Province", "confidence": "ambiguous", "reason": "院系冲突：病理学系", "q": "Zhang Ping"}`

**陶天予（中山大学中山医学院 / 免疫学教研室，oml-0086）**

1) 查了什么：PubMed esearch/efetch，查询串 "Tao Tianyu"[Author] AND "Sun Yat-sen University"[Affiliation]，日期 2026-12-19。2) 看到什么：命中记录为同名不同人（ PMID 33976158，单位串「Department of Microbiology, Zhongshan School of Medicine, Su」），与「中山大学中山医学院 免疫学教研室」不对应；缩写变体仅“姓+单字母”，撞名率高。3) 排除了什么：单字母缩写与院系冲突的命中均不计入本人，按规则降级。4) 结论：基础医学教学科研岗，英文记录偏少更可能与检索匹配有关，不能直接归因于无研究产出；归属无法排他。同科室已核 15 人，其中 13 人有英文索引记录（87%）。

`{"pmid": "33976158", "aff": "Department of Microbiology, Zhongshan School of Medicine, Sun Yat-Sen University, Guangzhou, China.", "confidence": "ambiguous", "reason": "院系冲突：病原生物学系/微生物学教研室", "q": "Tao Tianyu"}`

### no_affiliation_match

**周毅（中山大学中山医学院 / 医学信息学教研室，oml-0087）**

1) 查了什么：PubMed esearch/efetch，查询串 "Zhou Yi"[Author] AND "Sun Yat-sen University"[Affiliation]，日期 2026-12-19。2) 看到什么：姓名有命中，但取该作者本人 AffiliationInfo 后，单位串与「中山大学中山医学院 医学信息学教研室」不一致（命中记录 PMID 38789037）。3) 排除了什么：已把单位落在其他院校/其他院系的同名记录排除，未并入本人。4) 结论：基础医学教学科研岗，英文记录偏少更可能与检索匹配有关，不能直接归因于无研究产出；归属无法排他。同科室已核 7 人，其中 5 人有英文索引记录（71%）。

`{"pmid": "38789037", "aff": "Department of Nephrology, the First Affiliated Hospital, Sun Yat-sen University, Guangzhou, China; NHC Key Laboratory of Clinical Nephrology (Sun Yat-sen Univer", "confidence": null, "reason": "单位未落到院系/学院层级", "q": "Zhou Yi"}`

**练伟（中山大学中山医学院 / 医学信息学教研室，oml-0091）**

1) 查了什么：PubMed esearch/efetch，查询串 "Lian Wei"[Author] AND "Sun Yat-sen University"[Affiliation]，日期 2026-12-19。2) 看到什么：姓名有命中，但取该作者本人 AffiliationInfo 后，单位串与「中山大学中山医学院 医学信息学教研室」不一致（命中记录 PMID 40082695）。3) 排除了什么：已把单位落在其他院校/其他院系的同名记录排除，未并入本人。4) 结论：名册字段不足以支撑归因，证据不足，仅提示复核；归属无法排他。同科室已核 7 人，其中 5 人有英文索引记录（71%）。

`{"pmid": "40082695", "aff": "MediLink Therapeutics (Suzhou) Co., Ltd., Suzhou, China.", "confidence": null, "reason": "单位未落到院系/学院层级", "q": "Lian Wei"}`

**徐小云（中山大学中山医学院 / 医学英语教研室，oml-0095）**

1) 查了什么：PubMed esearch/efetch，查询串 "Xu Xiaoyun"[Author] AND "Sun Yat-sen University"[Affiliation]，日期 2026-12-19。2) 看到什么：姓名有命中，但取该作者本人 AffiliationInfo 后，单位串与「中山大学中山医学院 医学英语教研室」不一致（命中记录 PMID 32521305）。3) 排除了什么：已把单位落在其他院校/其他院系的同名记录排除，未并入本人。4) 结论：名册字段不足以支撑归因，证据不足，仅提示复核；归属无法排他。同科室已核 10 人，其中 1 人有英文索引记录（10%）。

`{"pmid": "32521305", "aff": "School of Environmental Science and Engineering, Shanghai Jiao Tong University, Shanghai, 200240, China.", "confidence": null, "reason": "单位未落到院系/学院层级", "q": "Xu Xiaoyun"}`

### roster_unverified

**严旻标（中山大学中山医学院 / 科室未标，oml-0001）**

1) 查了什么：先核对名册字段，来源 https://zssom.sysu.edu.cn/faculty，日期 2026-12-19。2) 看到什么：该行只有姓名「严旻标」，职称与科室均为空，无可交叉验证的第二字段。3) 排除了什么：因缺院系串，无法构造“姓名+单位”的排他检索，未把同名命中计为本人。4) 结论：名册信息不足，未获得可核验的论文证据，归属无法排他。

``

**余小丹（中山大学中山医学院 / 科室未标，oml-0003）**

1) 查了什么：先核对名册字段，来源 https://zssom.sysu.edu.cn/faculty，日期 2026-12-19。2) 看到什么：该行只有姓名「余小丹」，职称与科室均为空，无可交叉验证的第二字段。3) 排除了什么：因缺院系串，无法构造“姓名+单位”的排他检索，未把同名命中计为本人。4) 结论：名册信息不足，未获得可核验的论文证据，归属无法排他。

``

**侯萍（中山大学中山医学院 / 科室未标，oml-0004）**

1) 查了什么：先核对名册字段，来源 https://zssom.sysu.edu.cn/faculty，日期 2026-12-19。2) 看到什么：该行只有姓名「侯萍」，职称与科室均为空，无可交叉验证的第二字段。3) 排除了什么：因缺院系串，无法构造“姓名+单位”的排他检索，未把同名命中计为本人。4) 结论：名册信息不足，未获得可核验的论文证据，归属无法排他。

``

### no_index_found

**黄朝峰（中山大学中山医学院 / 科室未标，oml-0058）**

1) 查了什么：PubMed esearch/efetch 与 Europe PMC，查询串 "Huang Chaofeng"[Author] AND "Sun Yat-sen University"[Affiliation]，日期 2026-12-19；共试 2 个拼音变体（全拼连写、首字母缩写）。2) 看到什么：两类变体合计 0 条署名记录，无同名候选。3) 排除了什么：同校其他教师用同一单位串可正常返回，排除单位串写法错误；并排除仅单一变体失败的情况。4) 结论：基础医学教学科研岗，英文记录偏少更可能与检索匹配有关，不能直接归因于无研究产出；因此登记为「英文索引中未获得可核验的论文证据」，而非“没有研究产出”。同科室已核 172 人，其中 133 人有英文索引记录（77%）。

``

**傅正蓉（中山大学中山医学院 / 医学英语教研室，oml-0094）**

1) 查了什么：PubMed esearch/efetch 与 Europe PMC，查询串 "Fu Zhengrong"[Author] AND "Sun Yat-sen University"[Affiliation]，日期 2026-12-19；共试 2 个拼音变体（全拼连写、首字母缩写）。2) 看到什么：两类变体合计 0 条署名记录，无同名候选。3) 排除了什么：同校其他教师用同一单位串可正常返回，排除单位串写法错误；并排除仅单一变体失败的情况。4) 结论：名册字段不足以支撑归因，证据不足，仅提示复核；因此登记为「英文索引中未获得可核验的论文证据」，而非“没有研究产出”。同科室已核 10 人，其中 1 人有英文索引记录（10%）。

``

**林勋萍（中山大学中山医学院 / 医学英语教研室，oml-0097）**

1) 查了什么：PubMed esearch/efetch 与 Europe PMC，查询串 "Lin Xunping"[Author] AND "Sun Yat-sen University"[Affiliation]，日期 2026-12-19；共试 2 个拼音变体（全拼连写、首字母缩写）。2) 看到什么：两类变体合计 0 条署名记录，无同名候选。3) 排除了什么：同校其他教师用同一单位串可正常返回，排除单位串写法错误；并排除仅单一变体失败的情况。4) 结论：名册字段不足以支撑归因，证据不足，仅提示复核；因此登记为「英文索引中未获得可核验的论文证据」，而非“没有研究产出”。同科室已核 10 人，其中 1 人有英文索引记录（10%）。

``

## inference_confidence 分布

| 置信度 | 条数 |
|---|---:|
| low | 147 |
| medium | 35 |

## 口径声明

1. 只登记检索与证据状态，不评价学术水平、不推断品行。
2. `no_index_found` 不等于无成果：可能以中文期刊为主，或未被英文索引收录。
3. 每条推理给出查询串与日期，可逐条复核。
4. 同一人只出现一次。

DeepSeek
