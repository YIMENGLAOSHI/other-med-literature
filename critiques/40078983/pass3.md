# ICA-qPCR 与 PMA-qPCR 用于完整感染性 H1N1 病毒的快速定量（*Biosafety and Health*，2024）
证据基础：全文（*Biosafety and Health*，2024；DOI: 10.1016/j.bsheal.2024.11.004，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 图注写成了结果句，但缺 n、缺误差棒定义、缺检验方法

Fig. 2 的图注是「Intact infectious H1N1 virus can be quantified by ICA-qPCR. A) The relative nucleic acid levels of the H1N1 virus in cells at varying absorption times. Significance levels were denoted as *** (P < 0.005) and **** (P < 0.0001) when compared to the control group. B) – C) The correlation between infectious titers determined by CCID50 assay and genome copies calculated by ICA-qPCR following 1.5 h and 15 minutes of cell incubation.」这段文字里，A 图的刻度、纵轴是绝对 GCs 还是相对表达、误差棒代表 SD 还是 SEM、每个时间点几孔几次独立实验，全部缺失；星号只给了含义，没给检验名与比较结构（是与哪一个对照比，还是逐时间点与 0 min 比）。

Fig. 3、Fig. 5、Fig. 6 有同样的问题。Fig. 5 的图注只写「A) – B) The efficacy of ICA-qPCR and PMA-qPCR in identifying and quantifying intact infectious H1N1 viruses in mixed samples」，读者无法知道「mixed samples」的混合比例、每组的起始滴度、以及纵轴 log10 GCs 的检测下限在哪。图注本应让图形脱离正文独立可读，本文的图注却更像结果节的小标题，把「说明了什么」写了，把「怎么做的」省了。

### 摘要、结论与结果三处的数值顺序互相错位

Highlights 里写：「achieving quantification limits of 126 cell culture infective dose 50 % (CCID50)/mL in ICA-qPCR after 15 minutes of absorption and 2,512 CCID50/mL in PMA-qPCR」。正文摘要写：「The quantification limit is 100 CCID50/mL in ICA-qPCR following a 1.5-hour cell absorption or 126 CCID50/mL after a 15-minute incubation」。结论写：「The quantification limit was 100 CCID50/mL in ICA-qPCR following a 1.5-hour cell absorption or 126 CCID50/mL after a 15-minute incubation」。三处数字一致，但句子结构有歧义：「the limit is 100 following a 1.5-hour absorption or 126 after a 15-minute incubation」既可以读成「1.5 小时对应 100、15 分钟对应 126」，也可以读成「限值是 100，否则在 15 分钟时为 126」。更反常的是方向：吸收时间从 15 分钟延长到 1.5 小时，灵敏度理应提高，定量限数字却从 126 降到 100，只改善了不到 30 %，与「1.5 小时显著更好」的叙述强度不匹配，而作者从未解释为何延长六倍时间只换来这一点提升。

同一份文稿里还有一处概念滑移：结果节把这个 100 称作「The limit of detection」，摘要与结论改称「quantification limit」。方法学论文的摘要把 LOD 写成 LOQ，会让数据库检索与后续对比全部失真，因为读者会拿它去与别人的 LOQ 比较。

### 多处术语与事实性表述错误，且分布在关键定义句上

「Virus sequences and conservative sites analysis」一节写「A total of 345 hemagglutinin (HA) sequences of homo sapiens H1N1 viruses」——「homo sapiens H1N1 viruses」是错的，H1N1 是流感病毒，不是人；此处应为「human-infecting H1N1」或「human seasonal H1N1」。同一现象在 Fig. 6B 的图注里重复出现：「Samples 1-4 were identified as belonging to the homo sapiens H1N1 virus」。

讨论节开篇有一句定义性错误：「GCs represent the number of target genomes integrated into the genome of the cells」。流感 A 病毒是分节段负义 RNA 病毒，其基因组不整合进宿主基因组，「integrated into the genome of the cells」描述的是一种并不存在的生物学过程。这句话恰好出现在全文最需要精确定义「基因组拷贝数」与「感染滴度」区别的位置，读者若据此理解 GCs，会得到完全错误的物理图像。同类问题还有：「were inverted to complementary DNA」（应为 reverse transcribed，inverted 在分子生物学里没有这个用法，全文出现两次）、「elevated temperatures can cause light damage to the nucleic acid and envelope」（light damage 与温度无关，疑为 slight damage 之误）、UV 剂量写作「400 mW/m2」（辐照度单位应为 mW/cm²，剂量应为 mJ/cm²，两者相差四个数量级）。

### 表格存在排版重复，正文与表格的对应关系也没有交代清楚

Table 2「Comparison of the conventional qPCR, CCID50, ICA-qPCR, and PMA-qPCR methods.」中，ICA-qPCR 的 advantages 列连续出现两个「c.」（「c. Shorter cell culture time can help avoid cell contamination.」与「c. It is effective in various applications...」），disadvantages 列又从「a.」重新编号。这类错误本身不致命，但它出现在全文唯一的总结性表格里，说明该表未经校对。同一张表把 CCID50 的优点写成「It is the gold standard for measuring the infectious viral titers」，而这正是正文从未论证、也从未给出处的前提。

正文与补充材料的依赖关系也需要说明。全文最关键的三条支撑数据都不在正文：引物序列与靶基因信息在 Table S2，RT-qPCR 的 RSD < 5 % 在 Table S3，「PMA treatment did not influence the capacity of H1N1 virus to infect cells」只有一句指向 Fig. S2C。读者若只拿到正文 PDF，无法核对引物是否特异、无法核对重复性是否真如所述、无法核对 PMA 是否影响感染力。方法学论文把方法细节放进补充材料可以接受，但把「方法不影响生物学功能」这一安全性前提也放进去，等于把最关键的一条论证交给了未同行的附件。

### 可复现性要素大面积缺失：MIQE 关键项、软件版本、原始数据

按 MIQE 的最低要求逐项对照，本文缺的是：每个检测批次的扩增效率（只有一条总标准曲线的 E = 100.33 %）、RNA 完整性指标（RIN 或 28S/18S）、逆转录的阴性对照与无模板对照在 ICA/PMA 两个体系里的具体设置、gDNA 残留的验证（虽用了 gDNA Removal 试剂盒，但未报告无逆转录对照的 Ct）、以及每个样本的 Ct 原始值。引物设计只写「specific primers were meticulously designed to target the conserved regions」，没有 BLAST 结果、没有二级结构或二聚体评估、没有扩增子长度。

软件与版本只交代了「GraphPad Prism (version 9)」；QuantStudio 5 随机软件的版本、熔解曲线分析的阈值设定、PMA 光活化的具体光源与距离（只写「80 W」）都未给出。数据可得性声明整篇缺失，既没有说原始 Ct 表是否可索取，也没有说标准曲线与回归的原始数据存放于何处。对于一篇主张「可替代传统培养法」的方法学论文，这些缺失使任何第三方都无法独立重复其定量限，而定量限是本文唯一可被检验的量化主张。

### 生物安全审批与样本来源的合规信息缺位

本文涉及甲型 H1N1（A/Puerto Rico/8/1934）、四株禽源 H1N1、H1N2、H1N8、H1N9，以及 H3N2、H5N1、H7N9 的核酸模板。按常规，高致病性禽流感相关操作需说明生物安全等级、审批机构与样本转移手续；文中只在方法节写了 MDCK 培养条件与病毒株名称，没有任何伦理或生物安全委员会的批准编号，也没有说明 H5N1、H7N9 的模板是灭活核酸还是活病毒、在几级实验室操作。禽源样本来自「Prof. Chai Hongliang from Northeast Forestry University」，属于跨单位样本转移，同样没有材料转移协议或来源审批的说明。

这类缺位在生物安全类期刊里尤其显眼，因为期刊定位本身就把「biosafety」放在标题上。作者在讨论中反复强调方法可用于「high-level biosafety laboratories and medical facilities」，却未交代自己的实验是在哪一级实验室完成的、灭活验证的样本是否经过本地生物安全委员会备案。对读者而言，这既是合规信息的缺失，也是判断方法能否在 BSL-3/4 环境下落地的前提。

### 无法核实（需补充材料）

引物 BLAST 结果与扩增子长度；每板扩增效率与熔解曲线单峰证据；RNA 完整性（RIN）与无逆转录对照的 Ct；ICA 与 PMA 两个体系的 NTC 设置细节；PMA 光活化的光源型号、距离与实测辐照度；UV 剂量的正确单位与实测值；GraphPad 之外的统计软件与 qPCR 软件版本；原始 Ct 表与标准曲线数据的存放位置；生物安全委员会审批编号与实验室等级；禽源样本的材料转移协议。以上信息在正文与可见补充材料中均未给出，本批判无法核实。

## 版本与同行评审状态

本文所据文本为 *Biosafety and Health* 2024 年发表版本（DOI: 10.1016/j.bsheal.2024.11.004），文内未标注投稿、接收或修回日期，也没有开放同行评审声明与审稿报告链接，故只能判断它是已定稿的出版版本，无法判断它经历过几轮评审。文本中保留了「homo sapiens H1N1 viruses」「were inverted to complementary DNA」「light damage」以及 Table 2 的重复编号等错误，说明这份 HTML 未经过出版方二次校对；纸本或 PDF 版是否已修正，无法核实。全文未提及预印本、勘误或版本更新。因此本批判的结论仅针对这一份文本，若后续有更正，相关条目需重新核对。
DeepSeek
