# 人类骨骼肌衰老图谱（*Nature aging*，2024）
证据基础：全文（*Nature aging*，2024；DOI: 10.1038/s43587-024-00613-3，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 供体数与分组数在三处不同

摘要写 "90,902 single cells and 92,259 single nuclei from 17 donors"；`## Single-cell and single-nucleus skeletal muscle aging atlas` 写 "8 young (approximately 20–40 years old) and 9 aged (approximately 60–75 years old) donors"；Fig. 2d 图注写 "young (five donors) versus aged (seven donors)"；讨论又写 "we included a few specimens from middle-aged donors (approximately 50–60 years old)"。四处口径各不相同：17 = 8 + 9，但 5 + 7 = 12，剩下 5 位供体在哪里；若讨论中的"middle-aged"确实存在，"8 + 9"的两段式描述就漏掉了一类样本。图注是读者核对 n 的唯一入口，这里从摘要到图注三层数字都不闭合。

### 小节标题与流程参数中的硬笔误

`## Methods` 之下的验证方法标题写作 `## Immunfluorescence`，少了字母 o；同一节里单核数据的过滤参数写 "for nuclei (min 400 and max 5,000 genes, min 500 counts and max 400,00 counts)"，"400,00" 既不是 40,000 也不是 400,000 的规范写法，读者无法判断上游阈值究竟是多少，而这直接决定哪些核进入分析。此外 "max 50,000 counts"（细胞）与 "400,00 counts"（核）并列，同一个参数在两种模态间差了不止一个数量级，若核的上限确实低一个量级，核数据的复杂度与检出基因数都会受影响。`## Extended data` 标题在文末出现两次，说明排版或结构化导出时未去重。

### 术语与缩写：TNF+ 其实不是 TNF

Fig. 2 与正文反复使用 "TNFRSF12A+ (TNF+) and ICAM1+ (ICA+) MuSCs"，把 TNFRSF12A 简称为 TNF。TNFRSF12A 编码的是 Fn14/TWEAK 受体，与肿瘤坏死因子 TNF 本身不是同一个分子；把受体简称成配体家族名，在肌肉与免疫交叉领域极易误读。同理，FACS 门控写作 "TNF + MuSCs (CD31−CD82+CD56+TNFRSF12A+) and ICA + MuSCs (CD31−CD82+CD56+ICAM1+)"，用两个不同命名系统描述同一群体。其余缩写如 I-FAM、II-OTU、II-TNF、MF-Isn、MF-IIsn 只在图注与补充表中出现，正文未给全称或定义（FAM、OTU 分别指什么，读者需自行猜测），而全文没有 Abbreviations 小节。

### 图注的自明性

Fig. 4 与 Extended Data Fig. 6 的肌纤维分型依赖一套自动化流程（Cellpose 分割 + ilastik 分类），图注只写 "automatic image analysis" 与 "manually trained an object classifier"，没有给出分类器的准确率、训练集与验证集如何划分、由谁标注、是否盲法。对一张以"分型比例随年龄变化"为核心读数的图，分类器的错误率直接进入效应量。Fig. 2d 的统计写 "P value: two-tailed Mann–Whitney–Wilcoxon test. *P < 0.05"，n = 5 与 7，单个星号是全文 MuSC 结论唯一的显著性标记，图注没有给效应量与置信区间。相比之下，`## Statistics and reproducibility` 一节主动写出"未做盲法"（"data collection and analysis were not blinded to the conditions of the experiments"）与"未预先估算样本量"（"No statistical methods were used to pre-determine sample sizes"），这种坦白值得肯定，但它也意味着图注里不应再出现任何暗示"盲法客观"的措辞。

### 报告规范与伦理

人类组织部分交代完整：英国 `REC ref. 15/EE/0152`，中国 `no. 2018-048`（肋间肌活检）、`no. 2019-075` 与 `no. 2022-050A01`（胚胎与肌母细胞），并写明"both the mother and the embryo were diagnosed as healthy with no underlying diseases"、"Participants were not financially compensated"，以及人类遗传资源审批 `2023BAT0735`、登记号 `PRJCA014979`。小鼠部分给了establishment licence "X3A0ED725" 与饲养条件（"20–23 °C and humidity of 40–60%"、"07:00 to 19:00"），但没有声明遵循 ARRIVE，也没有动物伦理批号。对一篇以人为主要对象、动物为对照的研究，这样的落差可以理解，但既然小鼠数据进入了人鼠整合图谱的结论，ARRIVE 的关键项（样本量依据、排除标准、盲法）仍应交代。

### 数据与代码：本批中做得最好的一篇

`## Data availability` 写 "Raw sequencing data for the newly generated libraries have been deposited to ArrayExpress (E-MTAB-13874)"，并给出去标识数据的浏览站点 https://www.muscleageingcellatlas.org 与全部公开数据集的 GSE/DRYAD 编号；`## Code availability` 写 "All custom notebooks and scripts used in this study have been deposited to the https://github.com/Teichlab/SKM_ageing_atlas repository"。数据、代码、可视化三件齐备，且 `## Source data` 与 Supplementary Tables 1–11 覆盖了从供体元数据到 marker 基因、从 IHC 计数到 DEG 结果的整条链条。这是本文最扎实的部分，也是它比同类图谱更值得被使用的原因。唯一缺口是 "All other data supporting the findings of this study are available from the corresponding authors upon reasonable request" 一句，把未进入上述仓库的中间结果归入弱承诺。

### 补充材料的清单自身不完整

`## Supplementary information` 只列 "Supplementary Notes 1–4, Supplementary Methods, Supplementary References, Supplementary Figs. 1–4 and Supplementary Tables 9–11"。但正文反复指向 Supplementary Tables 1、2、5、6、7、8（"Full metadata information for the organ donors is provided in Supplementary Table 1"、"Supplementary Table 2"、"Supplementary Table 5"、"Supplementary Table 6"、"Supplementary Table 7"、"Supplementary Table 8"），这些表并未出现在该清单里。清单从表 9 起算，使表 1–8 的存在只能靠正文引用推断。对一篇宣称"comprehensive resource"的文章，补充材料的目录本身就是资源的一部分，这种缺漏会让使用者找不到关键的供体元数据表。

### 无法核实（需补充材料）

供体层面的完整元数据（正文称见 Supplementary Table 1，本批判无法核对表内容）；5 与 7 位供体与 8 与 9 位供体之间的差额；"400,00 counts" 的确切阈值；ilastik 分类器的准确率与训练细节；I-FAM、II-OTU 等缩写的全称；小鼠实验的伦理批号与 ARRIVE 清单——正文与图注均未提供，本批判无法核实。

## 版本与同行评审状态

本文所据文本为 PMC 正文 HTML，不是出版方 PDF 排版版，故无页码、无期刊页眉页脚，无法据版式判断所读是出版方定稿还是接收稿。元数据中没有 peer_reviewed 字段，不能据此确认评审状态；但正文设有 `## Peer review information`，写 "Nature Aging thanks Vittorio Sartorelli and the other, anonymous, reviewer(s) for their contribution to the peer review of this work"，可确认稿件经过至少两位审稿人评审，其中一位署名、其余匿名，期刊的具体评审类型（开放评审、单盲或未声明）在文本中未交代。全文未提及预印本、勘误、更正或版本更新；可确认的只有 DOI 10.1038/s43587-024-00613-3 与 2024 年的出版信息，是否存在后续更正无法核实。

DeepSeek
