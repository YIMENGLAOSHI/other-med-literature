# 未选择中国肺癌患者致癌驱动基因胚系突变图谱（*Frontiers in Oncology*，2021）
证据基础：全文（*Frontiers in Oncology*，2021；DOI: 10.3389/fonc.2021.647598，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 标题把 117 个意义未明变异写成了"致癌胚系突变"

标题为"Profiling Oncogenic Germline Mutations in Unselected Chinese Lung Cancer Patients"。正文的实际构成是：LP/P 变异 14 例（0.03%），VUS 117 例（0.3%），后者占全部被分析变异的九成。VUS 的定义就是"现有证据不足以判定致病"，因此标题中的 Oncogenic 只对 14 例成立，对另外 117 例不成立。摘要结论又写"the germline mutation in oncogenic driver genes"，把"驱动基因"（一个基因分类）与"致癌突变"（一个变异分类）合并成同一个短语，这是本文最需要修改的一处措辞：驱动基因里的胚系变异绝大多数是良性多态性或 VUS，这恰恰是本文数据所显示的。

### 基因型术语的混用使 Table S1 的判读失效

`## The Prevalence and Spectrum of Germline Mutations in Driver Genes` 写"The majority of patients (127/131) harbored a heterogeneous mutation and only one patient (P73) harbored a homozygous ROS VUS"，同一句里 heterogeneous 与 homozygous 并列，说明作者想表达的是 heterozygous。这不是简单的拼写问题：heterogeneous 指变异构成混杂，heterozygous 指等位基因型，二者在胚系语境下含义完全不同，而全文没有一处使用 heterozygous。同一段还写"SUV were also identified in RET"，SUV 应为 VUS；"ROS"与"ROS1"在正文与图注间交替出现；"MET proto-oncogene, receptor tyrosine kinase (MET)"在摘要与方法的展开方式不同。对于一份以变异清单为核心产出的论文，基因型术语的错误会直接影响读者对 Table S1 中 Het/Homo 两列的信任。

### 图注不交代 n、检验与箱线含义

Figure 3 的图注全文只有一句"The spectrum of germline mutations in driver genes."——没有坐标轴含义、没有颜色编码、没有每个基因的变异数，而正文正是靠这张图支撑"32 个不同变异"的谱系结论。Figure 4 的图注为"(A) Germline mutation and histology; (B) The association of somatic and LP/P mutations with onset age; (C) The association of somatic mutation and VUS with onset age. *** indicates a P-value <0.001."，没有一组 n，没有说明年龄分布用什么图形呈现、箱体与须代表什么统计量，也没有说明 P 值来自哪种检验。Figure 1 的图注定义了六个缩写，却没有给出流程图各节点的实际人数，而这些人数正是第一遍指出的对不上的部分。三张图没有一张达到自明标准。

### 正文引用了图注里不存在的分图

`## The Prevalence and Spectrum of Germline Mutations in Driver Genes` 交替引用"Figure 2A"、"Figure 2B"、"Figure 2C"，分别对应患病率、LP/P 分布与 VUS 分布。Figure 2 的图注只描述了两个分图："(A) The prevalence of putative pathogenic mutations in each driver gene. (B) Distribution of likely pathogenic/pathogenic (LP/P) variants and variants of uncertain significance (VUS) in each driver gene."没有 (C)。这意味着正文第三处引用指向一个图注未定义的面板，读者无法确定 26%、18%、12% 这些比例究竟来自哪张图。交叉引用错位在结果部分出现了不止一次，属于排版前的校对遗漏。

### Table 2 与正文对同一患者的变异记载互相矛盾

`## The Baseline Somatic Genomic Profile in LP/P Germline Mutation Carriers` 写"The patient with pathogenic germline MET exon16 p.H1094R also acquired EGFR exon21 p.L858R at baseline"，而 Table 2 中 P14（MET exon16 p.H1094R）的基线体细胞改变一栏是"EGFR exon21 p.L861R"。L858R 与 L861R 是两个不同位点，前者是常见驱动突变，后者罕见。同一段还说"Of the 10 patients with EGFR LP/P germline mutations, 70% (n = 7) also acquired somatic EGFR driver mutation exon21 p.L858R or exon19 deletion"，但按 Table 2 逐行核对，这 7 人中有 1 人（P3）的体细胞改变是 exon20 p.G719A，不属于该句限定的两种变异。分子一旦写错，后续所有关于"共存模式"的推论都失去锚点。

### 数据可得性声明没有提供任何可下载的数据

`## Data Availability Statement` 全文为"The original contributions presented in the study are included in the article/ Supplementary Material. Further inquiries can be directed to the corresponding authors."这不是可得性声明，而是拒答模板。对于胚系变异研究，最小可交付物应包括：逐患者的变异表（基因、转录本、HGVS c./p.、WBC 等位频率、肿瘤等位频率、ACMG 证据码）、以及向 ClinVar 或 LOVD 的提交编号。本文一样都没有，Supplementary Table S1 在 PMC 版本中只有一个指向出版社网站的外链，且随文未附。任何试图复用这 131 例数据的读者，只能靠 OCR 图表。

### 缺少资助声明，而检测由商业实验室完成

全文的小节依次是 Data Availability Statement、Ethics Statement、Author Contributions、Conflict of Interest、Supplementary Material，没有 Funding 一节。与此同时，`## Sequencing and Germline Variant Calling` 写明测序在"a Clinical Laboratory Improvement Amendments (CLIA)/CAP-certified laboratory"完成，panel 由"Burning Rock Biotech, Guangzhou, China"提供。测序服务与 panel 设计方属于实质性资源来源，而利益冲突声明仅写"the absence of any commercial or financial relationships that could be construed as a potential conflict of interest"。这不涉及对任何个人的评价，但属于报告规范的缺项：读者无法判断 panel 基因选择、VUS 阈值与复发计数是否受商业检测菜单影响。

### 伦理与知情同意的理由前后给了两个版本

`## Study Design and Patients' Information` 写"Informed consent was not required due to the retrospective nature of the study"，`## Ethics Statement` 写"Written informed consent for participation was not required for this study in accordance with the national legislation and the institutional requirements"。一处归因于回顾性设计，一处归因于国家法规与机构要求，两者是不同的伦理依据。此外，伦理部分只写经"The Fourth Hospital of Hebei Medical University"的 IRB 审查批准，没有批号、没有批准日期；`## Study Design and Patients' Information` 又单独声明遵循 2013 年修订版赫尔辛基宣言。胚系遗传数据属于最敏感的一类人类数据，其知情同意豁免的理由应当只有一条且可核查。

### 可复现性所需的最小软件与参数信息不完整

`## Sequencing and Germline Variant Calling` 给出 Trimmomatic v0.36、VarDict 1.5.1、GRCh37/hg19 与 BWA 的两个参数"-Y -M"，但没有 BWA 版本号；Intervar 只有名称没有版本与打分阈值；`## Statistical Analysis` 只有"All data were analyzed using R software"，无版本、无包名、无随机种子（本文无随机过程，但代码缺失使任何重算不可能）。变异命名未给转录本编号，读者无法确认 p.V786M、p.V897A 等位点对应的转录本，而 EGFR 存在多个转录本，同一 c. 位点在不同转录本上的 p. 命名不同。这些都不是苛刻要求：没有它们，Table 2 与 Table 3 的任何一个位点都无法被第三方独立重标注。

## 版本与同行评审状态

本文所据文本为 PMC 正文 HTML，不是出版方 PDF 排版版，因此没有页码、没有期刊页眉页脚，无法从版式判断它是出版方定稿还是接收稿。正文中没有任何关于同行评审类型的说明，既未提及开放评审、也未提及评审报告随文发布，故评审方式无法核实。全文未见预印本声明、勘误（erratum）、更正（corrigendum）或版本更新说明；`## Supplementary Material` 只给出出版社网址，无法核实补充材料是否与本文同步发布。Data Availability 声明把数据指向"article/Supplementary Material"，与 PMC 版实际呈现的内容不一致，这一点的核实需要出版方页面。

DeepSeek
