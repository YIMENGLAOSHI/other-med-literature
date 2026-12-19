# CHAF1A 泛素化与 GlcNAcylation 的交互调控 HIV-1 潜伏与再激活（*Journal of Virology*，2025）
证据基础：全文（*Journal of Virology*，2025；DOI: 10.1128/jvi.01518-25，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 数据可得性里的编号重复了一次

`DATA AVAILABILITY` 写"RNA-seq data are available in the NCBI GEO under accession number GSE166337, GSE166337, and GSE178670"，同一个编号连写两遍，中间本该是另一个数据集。`Data analysis` 一节写"Bulk RNA sequencing data were obtained from the Gene Expression Omnibus (GEO) database under accession numbers GSE166337 and GSE178670"，只有两个编号，说明本文用到的是两套公共数据加一套自产数据；`DATA AVAILABILITY` 里的第三个编号缺失，读者无法确认自产的 TFD 处理转录组究竟存在 GEO 还是只在 SRA（"Newly generated RNA-seq data from TFD-treated J-Lat 10.6 cells have been deposited in the Sequence Read Archive (SRA) under BioProject accession number PRJNA1304135"）。蛋白质组写"PXD024172"两次，前后一致，唯独转录组这处出错。

### qPCR 的换算公式里混进了与本实验无关的基因

`qPCR` 一节写"The relative expression of each gene was calculated as 2[Ct(Control-TRIM28)-Ct(Control-b-Actin)]-[Ct(Treatment-TRIM28)-Ct(Treatment-b-Actin)]"。TRIM28 在本文任何实验里都没有出现，本文的内参是 GAPDH（"The data were analyzed by a SYBR green-based system (Bio-Rad) and normalized to GAPDH"）。这段公式显然是从另一篇以 TRIM28 为靶点的稿件里复制过来没有替换，连上标都没有。它出现在方法的核心计算步骤上，读者若照此复算，得到的数值与文中图形对不上。同一段落的第一句"the identity of whether the TFD influences CHAF1A mRNA, HEK293T Cells treated with TFD for 48 h were collected and lysed"也是断句，主语从句没有谓语。

### 图注的用词错在实验类型上

`Fig. 3A` 的图注是"Schematic representation of the high-throughput sequencing method."，而该图画的是荧光素酶/荧光报告筛选：正文描述为"co-transfected with 30 ng pEGFP-CHAF1A-C1 and 20 ng pcDNA3.1-CFP per well, in which fluorescence intensity of GFP was used to indicate degradation efficiency of drugs and CFP for quantification of cell viability"。把化合物筛选写成"测序"，会误导读者以为图 A 是测序流程。同类问题还有 `Fig. 2C` 的图注"J-Lat 10.6 cells were infected with sgRNA targeting OGT (sgOGT) or OGA (sgOGA), with scrambled sgRNA as control (sgNC)"——sgRNA 是向导 RNA，本身不能被"感染"，能感染的是包装好的慢病毒；正文用词是对的（"single-guide RNA (sgRNA) in J-Lat 10.6 cells"），图注省掉了载体这一层。`Fig. 3I` 的正文写"sWAG analysis confirmed that CHAF1A glycosylation was substantially diminished"，方法一节写的是"sWGA pull-down assay"，sWAG 多了一个字母顺序错误。

### 单位的数量级在方法里错了三次

`shRNA-mediated knockdown and flow cytometry` 一节写"co-transfecting 3 mg of VSV-G (Addgene plasmid # 12259) glycoprotein-expression vector, 6 mg of lentiviral packaging construct pCMVDR8.2 ... and 6 µg shRNA expression lentiviral construct"。同一句里前两个是"mg"，第三个是"µg"；按质粒转染的常规量，前两个应为微克，写成毫克相当于三千倍的量。同一段后文写"6 mg of lentiviral packaging construct"，与前句一致地错。`Cell viability assay` 一节则写"The cell viability assay was conducted by measuring the percentage of amine-reactive fluorescent dye (BioLegend, 423113) non-permeant cells by flow cytometry"，而 `Fig. 3F` 的图注写"Cell viability was assessed using CellTiter-Glo assay"，`Fig. 5C` 也写"Cell viability was evaluated by CellTiter-Glo assay"。同一个终点用了两种完全不同的方法，方法一节只描述了流式法，正文与图注用的是发光法，读者无法判断哪一种是实际执行的。

### 同一批图的误差线定义不统一

`Statistical analysis` 说"means ± standard errors of the means (SEM)"，`Fig. 3F` 写"Data represent mean ± SEM from three independent experiments"，`Fig. 5C` 写"Data are presented as mean ± SD from three independent experiments"，`Fig. 6D` 写"Data are shown as mean ± SD"。SD 与 SEM 在同一篇里混用，且没有说明哪张图用哪一种。对 `Fig. 6D` 这种五个供者、两个浓度、两个组织来源的比较，误差线是 SD 还是 SEM 会直接影响读者对离散度的判断。显著性标记也不全：`Statistical analysis` 只列到"***: P < 0.001"，而 `Fig. 5` 的图注列了四级（"ns, not significant (P > 0.05); *P < 0.05; **P < 0.01; ***P < 0.001; ****P < 0.0001"），方法一节的标记体系与图注不一致。

### 药物处理的关键参数散落在图注里

TFD 的溶剂、储备液浓度与配制方式全文未给；TNF-α 的浓度与处理时长只在图注里出现（"J-Lat 10.6 cells were treated with DMSO or TNFα, 24 h later"），没有给 ng/mL；OSMI-4 的处理浓度在 `Fig. 5A` 写"OSMI-4 (an inhibitor of OGT)"，在 `Fig. 5C` 才给"25, 50, 100, and 200 µM"，而 `Fig. 5A` 用的是哪一个浓度没有说明；PUGNAc 的用法是"50 µM PUGNAC (an inhibitor of OGA) for 48 h"，但 `Fig. 5B` 的预处理写"pre-treated with OGA inhibitor PUGNAc for 24 h"，同一药物的处理时长在两处不同。MG132 给了"20 µM, 6 h"，这是全文交代得最清楚的一处。这些参数散落在图注与方法之间，读者要复原任何一个处理条件都得来回翻。

### 伦理只有一句机构名，没有批号

`ETHICS APPROVAL` 全文是"This study was approved by the Ethics Review Boards of Sun Yat-sen University and Guangzhou 8th People's Hospital."。`Study approval` 一节另写"The CD4+ T cells from healthy adult donors were provided by the Institutional Review Board of Guangzhou Blood Center (Guangzhou, Guangdong, China)"，同样没有编号。涉及 HIV 感染者、直肠组织活检与遗传修饰细胞的研究，伦理批号与知情同意的文本版本是标准要求；本文只有一句"All donors provided written informed consent"，没有说明直肠组织采集的额外同意是否单独取得。动物实验本文未涉及，这一点没有问题；但全文没有资助声明、没有作者贡献、没有利益冲突段落，正文从 `SUPPLEMENTAL MATERIAL` 直接进入 `## REFERENCES`，对一项使用临床标本与药物重定位主张的研究，资助方是否参与设计无从判断。

### 模型与试剂的来源交代得比多数同类论文细

应当肯定的是，细胞与试剂这一块写得很实：J-Lat 10.6 给了来源链条（"created by Dr. Eric Verdin ... obtained from Dr. Robert F. Siliciano"），TZM-bl 给了 NIH AIDS Reagent Program 的编号 8129，HEK293T 给了 CVCL_0063，所有抗体给了货号（如"anti-CHAF1A antibody (17037-1-AP, Proteintech)"、"anti-O-GlcNAc antibody (CTD110.6; #12938, CST)"），siRNA 与 sgRNA 序列全部列出，qPCR 引物、sWGA 用量（"250 µg total protein ... 50 µL of pre-washed ... agarose beads"）、qVOA 的酶解配方（"1.0 mg/mL Collagenase IV, 1.5 mg/mL Dispase II, 0.5 mg/mL Hyaluronidase, 30 µg/ml DNase I"）都可以照做。也正因为这一块扎实，前文那些错位（TRIM28 公式、mg 与 µg、CellTiter-Glo 与流式法）才显得像是定稿前的校对疏漏，而不是整体不严谨。

## 版本与同行评审状态

本文文本取自 PMC 正文 HTML，没有页码、没有期刊页眉页脚，也没有出版方的分栏与图版位置信息，因此无法从版式判断这是出版方定稿还是接收稿。正文没有 `Peer review` 小节，末尾只有 `DATA AVAILABILITY`、`ETHICS APPROVAL`、`SUPPLEMENTAL MATERIAL` 与 `## REFERENCES`，期刊采用开放评审、单盲还是双盲，文本中没有任何交代。正文未见预印本、勘误、更正或版本更新声明；由于全文没有资助、作者贡献与利益冲突段落，也无法从这些部分推断评审过程。元数据没有 peer_reviewed 记录，也没有随文附出的评审报告，故评审意见是否公开、审稿人是否要求过 O-GlcNAc 位点鉴定或储存库定量，均无法核实。

DeepSeek
