# 甘氨鹅脱氧胆酸经 S1PR2 诱导肝祖细胞向癌相关成纤维细胞分化促进肝癌发生（Biomarker Research，年份未标注）
证据基础：全文（Biomarker Research，年份未标注；DOI: 10.1186/s40364-025-00873-0）

## 第三遍：报告规范、写作与可复现性

### 图注与正文对不上号的几处
Fig 4B 的图注写"following exposure to 100 µM GCDCA for 7 or 14 days in vitro"，正文却写"cells gradually exhibited characteristic myofibroblastic morphological features on the 14th day"。Fig 4A 的图注给了两个星号级（*p<0.05, ***p<0.001），正文只说"significant GCDCA accumulation"，没有说明较低的那一级对应哪一组比较。Fig 6 的"RT-PCR analysis of inflammatory fibroblast marker expression"里，基因名写成"Acta2, Pdgfra, Ii-6, Col1a1, Col4a1, and Cxcl12"——"Ii-6"是 Il-6 的录入错误。讨论第 115 段末尾出现"[227]"这样一个三位数引用标记，与全文的上标编号体例不一致，读者无法据此定位文献。

### 结构上的一个错位
Methods 里"Measurement of liver BA"只写"14 patients with primary liver cancer"，没有写对照组织如何取、是否同一患者的癌旁、取材时间与冻存时长。Results 的 Fig 4A 却直接给出肿瘤与癌旁的对比。样本来源、配对关系、检测下限与内标（"10 µL of internal standard"未说是哪一种）都在方法里缺位。UPLC-MS/MS 的定量若没有内标名称与校准曲线，70 nmol/g 这个数不可复算。

### 统计报告只有星号
Statistical analysis 一节列了 t 检验、Mann–Whitney、单因素方差、Kruskal-Wallis、log-rank、Spearman，看上去齐全；实际图里几乎全是"*p<0.05, **p<0.01"。全文没有一处处效应量、置信区间或精确 P（唯一的精确值是 Fig 3 的 0.00062、0.00031，以及 Fig 3M 的 r=0.686, p=0.001）。多组比较用了方差分析，但事后检验方法与校正方式没写；单细胞差异基因用了 Wilcoxon，阈值 logFC 0.5 与 min.pct 0.25，未给多重比较后的 FDR。对一篇以"阻断剂逆转表型"为主证据的文章，缺少效应量使读者无法判断逆转是回到基线还是只回到一半。

### 报告规范：ARRIVE 的缺项
动物部分给了品系、周龄、体重、给药剂量与途径、终点时间，这些是可复现的；缺的是随机化方法、分组盲法、样本量依据、剔除标准与饲养环境的感染监控。病理与免疫荧光的定量是否盲法阅片，全文没有一句。按 ARRIVE 2.0 的关键项，随机化、盲法与样本量三项都空着，而 Fig 5C 与 Fig 7C 的核心结论正建立在这三项之上。

### 可得性与材料
单细胞数据有登录号 GSE218561，这是做得对的一处。缺的是：WB-F344 的 bulk RNA-seq（Fig 4E）与大鼠肝组织的转录组（Fig 5G）没有登录号，只写"转录组测序"；无分析代码；免疫荧光与 WB 的原始图未提供；Fig 3 的 CIBERSORTx 参考矩阵未公开，反卷积结果因此无法复现。作者在 Data availability 里写"All other supporting data are included in the manuscript and its supplementary materials"，但上述三类原始数据并不在正文或补充材料里。

### 伦理与署名的两处细节
人体样本由北京大学第三医院伦理委员会批准，号 IRB00006761-M2024652；动物实验由海军军医大学伦理委员会批准，号 EDWLL-018。作者单位与动物伦理所属机构不一致，文中没有说明大鼠在何处饲养与操作，这一点需要补充说明而非直接质疑。作者贡献段列出的姓名超过二十位，其中多位标注为"Investigation, Methodology, Data curation, Resources, Funding acquisition"，按 ICMJE 的标准，这类集体署名需要更具体的分工描述。资助列了六项国家自然科学基金与一项临床重点专科专项，利益冲突声明为无。

### 版本与同行评审状态
所据文本为 PMC 全文 HTML，含 Background/Methods/Results/Conclusions 的期刊排版结构与 Supplementary Information 链接，属于正式发表版。文本内没有卷期页码与出版年，因此年份标为"年份未标注"。没有随文公开的评审意见、作者回复或编辑决定信；该刊是否提供透明评审记录，无法从文本确认。是否先有预印本、发表后有无更正，同样无法核实。

DeepSeek
