# M2b 巨噬细胞外泌体减轻 DSS 诱导的结肠炎（*Frontiers in Immunology*，2019）
证据基础：全文（*Frontiers in Immunology*，2019；DOI: 10.3389/fimmu.2019.02346）

## 第三遍：写作、报告规范与可复现性

### 图号在正文里倒着出现

Results 的第四个与第五个小节依次为 "Regulate Inflammatory Cytokine Production" 与 "Increased Treg Percentages"，前者四段全部指向 Figure 6，后者指向 Figure 5。读者按顺序读到 Figure 6 时，Figure 5 尚未出现；而 Figure 5 承载的是 Treg 这一核心终点，Figure 6 则是细胞因子的 mRNA。这种倒序在排版阶段本可避免，它造成的直接后果是讨论部分在 "Treg 一节" 里同时引用 (Figure 5) 与 (Table 5)，读者需要来回翻检才能确认哪张图对应哪条结论。同类问题是 "Figure 7B" 在 Results 中被写成 "The CCL1 protein expression in M2b macrophage exosomes was significantly higher than that in other exosomes"，但图注只写 "exosome marker CD63 used as internal reference"，没有给出灰度值、重复次数或统计符号，"significantly" 在图与图注中都找不到对应的检验。

### 引言与方法对 M2b 的诱导条件自相矛盾

引言写 "The M2b macrophages can be induced by stimulation with immune complexes, toll-like receptor (TLR) agonists, or IL-1 receptor ligands"，方法写 "stimulated with IL-13 (M2a), IL-10 (M2c), or IL-1β (M2b)"。单独用 IL-1β 属于 IL-1 受体配体路径的一种，但省略了免疫复合物与 TLR 协同这一在文献中最常用来定义 M2b 的条件。更关键的是全文没有给出四种极化后的表型验证：没有 Arg1、iNOS、Mrc1、CD206、IL-10/IL-12 比值中的任何一项，只有 Figure 7B 显示 M2b 组 CCL1 较高。也就是说，"M2a/M2b/M2c" 这三个标签在本文中仅由单一刺激因子推定，读者无法确认细胞是否真的极化到了预期表型。

### 三张评分量表都缺预先定义与一致性检验

Table 1 把 DAI 拆成体重下降（0–4）、便血（0–4）与腹泻（0–3）三项，Table 2 的宏观评分从 0 分排到 "6–10" 分档，Table 3 的组织学评分把炎症范围、中性粒与淋巴组织细胞浸润、隐窝损伤、隐窝脓肿、黏膜下水肿、杯状细胞丢失、反应性上皮增生七项相加。三张表都没有说明评分是否在造模前设定、由几名观察者判读、观察者间一致性如何。正文只对宏观与组织学评分写了 "blinded"，没有写 DAI 的判读者是否知情——而 DAI 是每日称重与粪便观察得出的，恰是最难保持盲法的终点。组织学评分的两组"治疗"组出现 14.4 分（高于疾病对照 12.5），若评分为盲法且量表预先定义，这种反向结果本应在正文中报告并解释。

### 定量 PCR 没有交代相对定量的算法

"RNA Extraction and Real-Time Polymerase Chain Reaction (PCR)" 一节给了 Trizol、逆转录试剂盒、SYBR Green 与 95 ℃ 5 s／60 ℃ 20 s 的循环条件，却没有写相对定量所用的算法（标准曲线还是比较 Ct 法）、扩增效率、熔解曲线，也没有写每个样本的复孔数与内参基因（GAPDH 只出现在图注里）。Table 4 列出 IL-1β、IL-6、IL-17A、CCL1、CCR8、IL-4 与 GAPDH 的引物，但表格在文本抽取后正反向引物与基因名错行，读者无法逐行配对。对一篇结论主要由 qPCR 支撑的论文（Figure 6 三个面板、Figure 8A 三个指标），这些缺项使结果无法被独立复算。

### 数据与材料没有任何可下载的落点

Data Availability Statement 全文只有一句 "All datasets generated for this study are included in the manuscript/supplementary files"。文本中没有一处引用 Supplementary Figure 或 Supplementary Table，也没有任何序列、原始流式文件、图像或表格数据的存放地址。相对可肯定的一点是方法学细节还算完整：抗体来源（BD Biosciences）、试剂批号级别的厂家、DSS 分子量区间（36–50 kDa）、给药体积与途径都写到了，外泌体分离试剂盒也有厂家；这些让"重复一次实验"在原理上可行，但"核对作者的数字"不可行。

### 伦理与报告规范只到最低限度

"Animals and Ethics" 写 "All animal experimental procedures were approved by the Animal Research Ethics Committee of Sun Yat-sen University"，Ethics Statement 重复了同一句，两处都没有批准编号；动物数量、饲养条件、人道终点、排除标准、随机化与盲法均未按 ARRIVE 的条目逐项交代。Funding 一节列出七项资助（含 2018M640858、81572014、81871682、81860330、81860365 等），Conflict of Interest 声明无利益冲突，作者贡献分段清楚，这三点是本文报告规范中做得较好的部分。参考文献表共 56 条且格式统一，可以核对，但文本按双栏抽取后编号顺序被打乱（先出现 5–30，再回到 1–4），引用编号与文献的对应关系需要读者自行重排。

### 数据、材料与伦理披露

本文的披露分为两极：方法与试剂层面相当具体，抗体厂家、DSS 分子量、给药途径与时长、流式抗体组合（CD3e、CD4、CD25、Foxp3）都写明，NanoSight 型号与电镜型号也给了；但数据层面几乎为零，没有原始数据、没有补充材料实体、没有图像原始文件，动物伦理只有机构名称而无批号。对一篇 2019 年的 Frontiers 论文，这种组合在当时并不罕见，但它意味着本文的可复现性停留在"能再做一遍"，而不是"能核对一遍"。伦理披露的缺口不影响结论方向，却使读者无法判断动物使用是否经过独立审查。

### 无法核实（需补充材料）

- 动物伦理批准编号与审查日期；
- 四种极化巨噬细胞的表型标志数据；
- 引物表逐行配对关系、扩增效率与 qPCR 定量算法；
- 三张评分量表的预先定义、判读人数与一致性统计；
- Figure 7B 的灰度定量与重复次数；
- 任何补充图表或原始数据的存放位置；
- DAI 判读者是否对分组知情；
- 外泌体给药的原始称量记录（以判断 50 mg 是否为 µg 之误）。

## 版本与同行评审状态

本文在 PubMed/MEDLINE 中有收录记录（PMID 31749791，文本头未给出 PUBLICATION TYPES，按期刊栏目为 Original Research），但本库元数据没有 peer_reviewed 字段，因此本批判不把"已通过同行评审"当作来自元数据的事实。所据文本为出版方 PDF 抽取件，含编辑 Mats Bemark、评审 Dapeng Chen 与 Alan C. Moss，以及收稿 2019-06-04、接受 2019-09-17、出版 2019-10-16 三个日期。该刊当时采用署名评审，但评审报告是否公开、有无预印本或后续勘误、版本间差异如何，文本内均无线索，无法确认。

DeepSeek
