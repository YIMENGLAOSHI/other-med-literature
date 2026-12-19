# 泛癌突变不耐受精细定位识别 CHEK1 为肺腺癌免疫抑制驱动因子（*Advanced Science*，2025）
证据基础：全文（*Advanced Science*，2025；DOI: 10.1002/advs.202521265）

## 第三遍：报告完整性、可复现性与版本状态

### 一处剂量在两个地方写成两个数

Methods 的 Xenografted Models 段写：荷瘤第 8 天随机分组后，"mice in the treatment group received the CHEK1 inhibitor SRA737 daily by oral gavage at a dose of 150 mg/kg"。而图 7 的图注写 "(K, L) Impact of CHEK1 inhibition (SRA737, 50 mg/kg/day)"。150 与 50 相差三倍，同一实验不可能既是前者又是后者。剂量是这类体内药效实验最关键的单一参数，读者按正文复现会得到与图完全不同的暴露量。MIF 抑制剂一组同样对不上：Methods 写 "randomized to receive either the MIF inhibitor ISO-1 ... or PBS (5/group)"，随后说明 PBS 组死亡一只、处理组相应剔除一只，图注却标 "PBS, n = 4/group"。剔除规则本身可以接受，但图注与正文的分母没有统一。

### 全文没有局限性小节

在整篇正文中检索不到任何以 limitation 起头的段落，讨论部分直接以"未来可整合多组学与人工智能"收尾。对一篇同时包含公共数据再分析、细胞筛选、动物实验与临床队列的工作，至少有三件事需要在正文里写明：两套突变目录不可完全对齐、MIG 定义内含必需性门槛、33 例免疫治疗队列的效能不足。把这三条留给读者自行发现，等于把判断成本转移给了引用者。

### 数据可得性声明与实际产出不匹配

Data Availability Statement 只有一句：数据"available from the corresponding author upon reasonable request"。但本文至少产生了三类可沉积数据：C57BL/6J 荷瘤小鼠经 SRA737/ISO-1 处理后的单细胞转录组（图 7O–V）、H1299 的 Perturb-seq 读数（图 5B）、以及多重免疫荧光的原始图像。前三类在同类期刊通常要求存入 GEO/SRA 并给出登录号，本文一个号也没有。与之相对，Table S1–S7 的编号体系是完整的，说明补充材料存在，缺的是原始层数据。

### 伦理与同意的写法只覆盖了一部分工作

Ethical Statement 一句："adhered to the Declaration of Helsinki and was ethically approved by the Ethics Committee of the Zibo Central Hospital (No. R2024‐060)"。问题有三：其一，本文主体是公共队列再分析，赫尔辛基声明针对的是人体研究，用一句通则覆盖全部内容并不合适；其二，动物实验只写"handled according to the institutional ethical guidelines"，没有批号，也没有动物伦理委员会名称，而 C57BL/6J 荷瘤与给药属于必须报批的操作；其三，作者贡献里明确有人"collected the clinical samples"，却全文没有知情同意表述。同一文本中，伦理批号出现在 Zibo，而样本采集与测序在别处完成，两地关系也未交代。

### 结构、编号与规范对照

摘要—引言—结果—讨论—结论—实验部分的结构清楚，Novelty 式表述放在结论段。图号从 1 到 7、补充图到 S12、表到 S7，正文引用与图注基本对得上，这一点做得比多数多组学论文整齐。但按预测模型报告规范（TRIPOD）逐条对照，缺项集中在：模型建立与验证的人群描述、缺失值处理、校准、以及"模型如何使用"的决策曲线；本文把 LASSO 预后评分当作附带结果呈现，却在摘要里给出 C-index 与 AUC，读者无从判断这些数字的应用边界。术语层面，"MIG""CMPS""miDriver"三个自造词在摘要、图注与 Methods 中的定义颗粒度不一致：图 1A 给的是依赖评分 > 0.9 与 FDR < 0.1，Methods 又叠加 Fisher 合并与脆弱性数据，摘要则只说"1 020 MIGs across 8 096 tumors"。

## 版本与同行评审状态

所据文本为 PMC 全文（HTML 抽取），对应 *Advanced Science* 的在线版本，含 ABSTRACT 至 References 与 Supporting information 条目，但抽取文本中没有卷期页码、没有收稿/接受/发表日期，也没有版权行，故无法据此确认具体版本号。期刊为 Wiley 出版，是否随文公开评审意见、审稿人姓名与轮次，本批判可及的文本中均无法核实；是否为预印本先发、是否存在更正（Correction）或撤稿，同样无法核实。可以确认的只有：文中列出了 Supporting information 一项，说明补充材料已被期刊接收并随文发布。

DeepSeek
