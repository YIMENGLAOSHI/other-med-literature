# PEDF 在肝细胞癌发展中胞内与胞外的相反功能（*Cell Death & Disease*，2019）
证据基础：全文（*Cell Death & Disease*，2019；10:742；DOI: 10.1038/s41419-019-1976-4）

## 第三遍：写作、报告规范与可复现性

### Methods 章节的关键信息缺失

Methods 用 lentivirus 构建了"stable HepG2 or BEL-7402 cells"过表达 PEDF 和 mPEDF，但：

（1）mPEDF 的突变位点完全没有说明——Methods 只写了三种载体名称（pLenti-EF1a-EGFP-F2A-Puro-CMV, pLenti-EF1a-EGFP-F2A-Puro-CMV- PEDF, pLenti-EF1a-EGFP-F2A-Puro-CMV-mPEDF），没有说明 mPEDF 具体突变了哪里（是缺失 N 端信号肽？还是截断的某个结构域？）；
（2）稳定株的筛选条件（puromycin 浓度、筛选时长）没写；
（3）过表达效率（qPCR 和 Western blot 的 fold change）没给出原始数据——正文只说"mPEDF 介导了胞内 PEDF 积累"，但没有图像或数值；
（4）细胞系来源中 "HepG2 cells were kindly provided by Professor Jun Li" 这种说法不规范，应该同时说明细胞系的身份验证（STR 图谱）和传代次数。

### 统计方法的具体参数

Methods 关于统计方法只写了"Data were expressed as mean ± SD. Statistical analysis was performed using Student's t test, one-way ANOVA, or chi-square test. P < 0.05 was considered statistically significant"——没有任何具体细节：

（1）Kaplan-Meier 分析中 PEDF 表达高低的分组阈值是什么（中位数？四分位？）；
（2）TCGA 差异表达分析用了什么包（DESeq2/edgeR/limma）、阈值是多少、校正了什么混杂因素；
（3）所有 ANOVA 是否做了事后检验（LSD？Bonferroni？）；
（4）是否做了正态性检验和方差齐性检验。

Cell Death & Disease 对统计方法的要求虽然不如 Nature 高，但至少应该给出足够的细节让读者可以独立判断结果的可靠性。

### Western blot 的可复现性信息

Methods 列了所有抗体的来源，但没有给出具体货号（catalog number）和克隆号（clone number），只有"Anti-PEDF (Millipore, Sigma)"这种模糊描述。Pediatric 相关抗体在不同批次间差异很大，货号是判断抗体是否可靠的最低要求。

此外，CHX chase 实验（AMPK 半衰期测定）的具体条件：CHX 浓度多少？处理时间点（0, 2, 4, 6, 8 h？）？原始 WB 凝胶图在正文中没有展示，只给出了定量柱状图——读者无法判断蛋白条带是否在预期分子量位置、是否有非特异条带。

### 动物实验的伦理与细节

Methods 提到"male athymic nude mice"（BALB/c nude），但没有说明：（1）伦理批准号；（2）小鼠周龄；（3）每只小鼠接种的细胞数；（4）随机分组方法；（5）肿瘤生长的测量频率；（6）动物终点（是否观察到肿瘤达到伦理上限？）。这些是动物实验报告的最低要求。

### 患者样本的来源与伦理

Methods 写"Human HCC tissue samples were obtained from patients who underwent surgical treatment at the Sun Yat-sen Memorial Hospital"，但没有伦理批准号——"Chinese Ethical Review Committee"过于宽泛，应该给出具体的医院伦理委员会编号和批准时间。

74 例 HCC 患者中 65 男 9 女（性别比 7.2:1），这个比例非常不均衡——是否排除了女性？还是男性 HCC 发病率高导致的？正文没有说明。

### 结论的措辞

结论段开头写"We found that PEDF had no association with patients' prognosis, although PEDF was highly expressed and inhibited angiogenesis in HCC tumor tissues"，这句话同时承认了"PEDF 表达无预后价值"和"PEDF 在肿瘤中高表达且抑制血管生成"，然后用"胞内 vs 胞外效应相反"来解释这个矛盾——但这个解释的证据链断裂（如前文分析）。结论中最关键的"胞内 PEDF 通过 AMPK 泛素化降解促进肿瘤"和"胞外 PEDF 抑制血管生成"两个主张，前者缺乏 E3 连接酶的鉴定，后者缺乏直接的体内证据（动物实验的 CD31 染色没有做定量分析）。

### 版本与同行评审状态

本文元数据中无 peer_reviewed 字段记录。所据文本来自 Cell Death & Disease 出版方 PDF，页眉标注"Li et al. Cell Death and Disease (2019)10:742"与 DOI 10.1038/s41419-019-1976-4，可确认是最终出版版本而非接收稿。CDD 的同行评审通常是单盲，本文正文中未声明评审模式。接收日期 2018 年 11 月、接受日期 2019 年 8 月，从接收到接受长达 9 个月，说明可能经历了多轮审稿；当前 PDF 中未见勘误、更正或版本更新的痕迹。

DeepSeek
