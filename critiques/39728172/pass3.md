# 以 CY1-4 纳米骨架递送系统提高 IDO 抑制剂 CY1-4 的抗肿瘤效果（*Journal of Functional Biomaterials*，2024）
证据基础：全文（*Journal of Functional Biomaterials*，2024；DOI: 10.3390/jfb15120372）

## 第三遍：写作、报告规范与可复现性

### 制剂学的基本参数没有进主文

本文的卖点是"把难溶性 CY1-4 装进介孔硅骨架并用 HPMC 与 DSPE-PEG2000 包覆"，但主文没有载药量（DL）、包封率（EE）、粒径与多分散指数、Zeta 电位中的任何一项。处方以 CY1-4:Sylysia:HPMC:DSPE-PEG2000 = 1:3:3:3（w/w/w/w）投料，投料比不等于载药量；没有实测载药量，读者就无法判断 233.22 µg/mL 的溶解度是"每毫升介质中多少毫克制剂"贡献的，也无法把体外溶出曲线与体内剂量对应起来。比表面积与孔容在 Table S3，PXRD 与 SEM 在 Figure S2、S3，DSC 未做——对一篇以"无定形态"为核心解释的文章，缺 DSC 与载药量两项，等于把最关键的两块拼图放进了补充材料或干脆没做。

### 数据可得性没有落到数据上

Data Availability Statement 全文为"The original contributions presented in the study are included in the article/Supplementary Material, further inquiries can be directed to the corresponding authors"。这是一句标准免责语。本文的原始数据包括 HPLC 色谱图（血药浓度、Kyn/Trp）、流式 FCS 文件、肿瘤生长个体曲线、生存个体记录，这些都不在正文或补充材料中。对一项结论依赖"24 倍暴露提升"与"66.3% 抑瘤率"的研究，第三方至少应能拿到个体层面的瘤体积与浓度—时间数据，才能复算 AUC 与统计量。

### 伦理与 ARRIVE 声明之间存在落差

Institutional Review Board Statement 给了两个批号（DLASBD0402、DLASBD0403），批准日期 2024 年 8 月 20 日，并声明"animal experiments were conducted following ARRIVE guidelines"。按 ARRIVE 2.0 逐条对照，实际报告的情况是：随机化有两处文字（"randomly divided"），但没有随机方法；盲法完全没有（瘤径由同一实验者用游标卡尺测量，流式分析无盲法声明）；样本量依据没有；排除标准没有；安乐死方法给了（异氟烷麻醉后颈椎脱臼），但生存实验中动物死于瘤负荷，未给预先设定的安乐死阈值（如瘤体积上限或体重下降百分比），而对照组第 16 天瘤体积已达 1901 ± 470 mm³。伦理批号的日期晚于通常的实验周期，这一点本身不构成问题，但文中没有说明实验起止时间，无法核对。

### 方向的表述有多处会让读者读反

Results 3.5 写"the ratio of Kyn/Trp in the MSNM@CY1-4 group was about 0.4-fold more than that in the control group"，紧接着的结论却是"effectively block the metabolism of Trp to Kyn"。若比值真是对照的 0.4 倍（即下降 60%），"0.4-fold more"这一写法是错的；若真是"多 0.4 倍"（即 1.4 倍），则与"抑制 IDO"的结论相反。同样的写法出现在肿瘤组织（"about 0.3-fold more than that in the control group"）与"about 0.5-fold more than that in the CY1-4 suspension group"。三处并列，读者只能靠上下文猜作者想说的是"降至 0.4 倍"。这类表述在药效学论文里是硬伤，因为它直接决定结论的方向。

### 肿瘤与淋巴结的段落互相串位

第 3.6 节写 TDLN 的那一段（"The infiltration of Tregs in TDLN in the control group was high …"）紧接着说"the proportion of Tregs infiltrated in tumor was significantly decreased (p < 0.01)"，把肿瘤写进了淋巴结的段落；而上一段（肿瘤部分）给的是 p < 0.05。两处 p 值一个 0.05 一个 0.01，指向的却是同一个指标（Treg 比例）。摘要在总结时写"reduced Tregs in tumor tissues and tumor-draining lymph nodes"，读者无法判断哪一个 p 值对应哪一个组织。Figure 5 的子图编号（b1、b2）也偏离期刊常规，图注与正文的对应关系需要读者自行拼接。

### 统计方法与表格信息不足以复算

Table 2 只给均值 ± SD（n = 5）与星号，没有说明用的是 t 检验还是 ANOVA、是否做了方差齐性检验、AUC 是否按非房室模型逐只计算后再汇总。Cmax 的单位写作 mg/L，剂量写作 mg/kg，两者之间的换算（按体重与给药体积）未给。Figure 4d 的生存曲线没有任何统计方法标注，正文却用了"significantly"。

### 补充材料清单是完整的，但主文引用不足

Supplementary Materials 一节把 Figure S1–S4 与 Table S1–S3 逐一列出（UV-vis、SEM、PXRD、BJH 孔径分布、溶解度、比表面积与孔容），这在 MDPI 的格式里属于规范做法。问题在于主文对这些数据的引用只是"shown in the supporting information"，没有一句定量描述，例如包覆前后比表面积从多少降到多少、孔容损失多少——这些数字恰恰是判断"药物是否真的进入孔道"的依据。

## 版本与同行评审状态

本文本取自 PMC 全文 HTML，对应 *Journal of Functional Biomaterials*（MDPI）的在线版本（DOI: 10.3390/jfb15120372），保留了 MDPI 的标准栏目：Supplementary Materials、Author Contributions、Institutional Review Board Statement、Informed Consent Statement（"Not applicable"）、Data Availability Statement、Conflicts of Interest，以及 Publisher's Note。文本中没有独立的 Funding 段落（作者贡献中列有"funding acquisition, X.Z."），资助来源与编号因此无法核实。MDPI 部分期刊会随文公开评审报告，但本文本内没有审稿人姓名、轮次或评审报告链接，评审历史无法核实；是否为预印本、有无更正或撤稿，文本中亦无记录，无法核实。期刊分区与影响因子不在文本内，无法核实。

DeepSeek
