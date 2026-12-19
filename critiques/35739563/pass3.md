# 膳食模式与中国北方成人血尿酸浓度及高尿酸血症的关联（*Nutrition Journal*，2022）
证据基础：**非全文批判（仅摘要+元数据）**（DOI: 10.1186/s12937-022-00789-7）

## 第三遍：写作、报告规范与可复现性

### 结构式摘要缺了"研究设计"这一栏
摘要分 BACKGROUND、OBJECTIVE、METHODS、RESULTS、CONCLUSIONS 五段，看似规范，但 METHODS 的第一句 "The relationship ... was explored through a nutritional epidemiological survey in China (n = 4855)" 只交代了数据收集方式，不是研究设计。读者拿不到"横断面/病例对照/队列"这个最基本的标签，也拿不到调查年份、地区与抽样方法。观察性研究通行 STROBE 清单要求在题目或摘要中明确设计类型，这一条在本摘要里没有落实。

### 六位数样本量旁边一个事件数都没有
"n = 4855" 是摘要里最醒目的数字，但高尿酸血症多少例、男女各多少、尿酸均值与标准差多少，全部缺席。对一篇以高尿酸血症为结局的论文，事件数比总样本量更能说明统计效能；一千例样本里若只有八十例病例，四分位分析最上一层的估计会很不稳定。模式得分的取值范围与切点同样未给。

### "中国北方成人"的地理边界在摘要里消失了
题目承诺的是"中国北方成人"，摘要只写 "a nutritional epidemiological survey in China"。北方的饮食结构与尿酸负荷在沿海与内陆、城市与农村、面食区与米食区之间差别很大，不写省份与抽样框，读者无法判断这份样本代表谁，也无法在同一人群里复核。这不只是外推问题，也是可复现性问题。

### 术语与句式有两处该修的地方
"General linear regression" 用于连续结局尚可，但血尿酸通常右偏，是否取对数、是否改用广义线性模型（对数连接或 Gamma 分布）未交代；在右偏数据上用普通最小二乘，系数与置信区间都会被少数极高值牵动。句式上，RRR 那一句 "The participants in the third quartile of scores for the RRR dietary pattern, which was characterized by ... , had a significantly higher risk ... than those in the first quartile of scores for the RRR dietary pattern" 把同一个长定语说了两遍，读者要读两遍才能确认参照组。

### 数据、材料与伦理披露
*Nutrition Journal* 属 BMC 系列开放获取刊，通常要求 Data availability 声明；摘要未提示数据共享、补充材料或分析代码的存在。膳食模式研究最需要公开的是载荷矩阵与因子得分系数——没有这两张表，第三方无法把新样本映射到同一模式，所谓"重复"只能重做一套新模式。伦理审批与知情同意在摘要中亦未出现（摘要级缺席不等于全文缺席，但应标注）。关键词列了 Partial least-squares，而摘要没有任何偏最小二乘的结果，等于向检索系统承诺了一项未兑现的分析。

### 无法核实（需补充材料）

- 是否按 STROBE 撰写、是否附清单；
- 伦理委员会名称、批号与知情同意获取方式；
- 数据可得性声明与补充材料目录；
- 载荷矩阵、因子得分系数与模式命名规则；
- 尿酸检测方法（酶法/比色法）、仪器与批间变异；
- 是否报告精确 P 值与多重比较校正方法；
- 资助方、利益冲突与作者贡献声明；
- 摘要所称"中国"调查与题目"中国北方"之间的对应关系；
- 提交、修回与接受日期，以及是否发表过预印本；
- 全文讨论对横断面设计局限的表述。

## 版本与同行评审状态

本文在本库的记录是 PubMed/MEDLINE 收录的期刊论文（PMID 35739563，PUBLICATION TYPES 为 Journal Article 与 Research Support, Non-U.S. Gov't）。本库未记录该刊对本文采用的同行评审类型（单盲、双盲或开放评审）、审稿报告是否公开，也未记录预印本、AOP 与正式版之间的差异；所据文本仅有摘要，投稿与接受日期一并缺失。因此写作与报告层面的判断只能按"已发表版本的摘要"对待。

DeepSeek
