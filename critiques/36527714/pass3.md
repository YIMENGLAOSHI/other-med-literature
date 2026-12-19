# 以腺相关病毒递送工程化 tRNA–酶对至无义突变小鼠模型（*STAR Protocols*，2022）
证据基础：全文（*STAR Protocols*，2022；DOI: 10.1016/j.xpro.2022.101950）

## 第三遍：模板合规、图件来源与可复用性

### 模板要素基本齐备，缺一节法定内容

STAR Protocols 的固定骨架包括 Summary、Before you begin、Key resources table、Materials and equipment、Step-by-step method details（含 Timing、Note、CRITICAL、Pause point）、Expected outcomes、Quantification and statistical analysis、Limitations、Troubleshooting。本文除 "Quantification and statistical analysis" 外全部到位，且 Timing 标注（3 周、5 天、12 h、24 h）密度很高，Troubleshooting 五条都对应到具体步骤号，这是合格的协议写作。缺的那一节恰是读者最需要的：dystrophin 条带如何半定量（文中只在步骤里提到 ImagePro Plus version 6）、握力数据的检验方法与多重比较处理、以及 n 的构成。

### 图件的来源标识不足以支撑复用

Fig. 5A–B 与 Fig. 9A–F 的图注都带 "(Shi et al.)"，Fig. 9 的图注还写 "Data are mean ± s.d. (Shi et al.) (expected outcomes)"。这至少说明图件源自既往发表。但文中没有一句说明这些图是"经许可转载""改编重绘"还是"作者自有版权的再使用"，也没有在 Fig. 1–9 之间标出哪些为本次新制。对一份以"教别人做"为目的的文档，图件的可复用边界必须写清楚，否则使用者在汇报或教学中引用会踩到版权问题。

### 关键资源表的标识符大量为空

Key resources table 里，"This paper N/A" 出现多次——即质粒 pCMV-GFP-Y39TAG、pCMV-GFP-Y39TAA、pCMV-GFP-Y39TGA、AAV2/9-CMV-MmPylRS-(U6-tRNA-H1-tRNA)2、AAV2/9-CMV-mScarlet-3-Myc flag 等构建体，既没有 Addgene 编号，也没有 RRID 或序列文件链接。抗体与试剂多数给了货号（如 Proteintech Cat#12715-1-AP、Abcam Cat#ab91459），这部分规范；但本研究真正独有的资产——质粒与病毒——反而无法获取。tRNA 与 aaRS 的核苷酸序列虽然在正文以表格形式给出，却没有对应的 GenBank 登录号。

### 伦理与许可的表述停在机构名

"Institutional permissions (if applicable)" 一栏只写：动物实验"performed according to the Animal Protection Guidelines of Peking University"，并要求使用者自行向所在机构申请许可。没有动物伦理委员会名称、没有批号、没有实验动物使用协议的编号。这在小鼠 AAV 注射与长期给药的研究里属于应有而未有的信息。STAR Protocols 的 Publisher's note 已提示"protocol 需遵守所在机构的实验室安全与伦理规范"，但作者仍应给出自己的批准记录，否则读者无法判断该方案在其机构是否已被审查过。

### 重复段落与步骤编号在文本中的形态

Summary 第二段"we describe how to utilize the unnatural amino acid (UAA) incorporation system..."与紧接着 Publisher's note 之后的那一段几乎逐字相同，同一段落在开头出现两次，属模板填充后未清理的重复。正文对步骤的交叉引用（"step 1""steps 7–9""steps 15–34""step 14 in AAV titration"）依赖编号，而抽取文本中步骤序号本身并不完整，读者按交叉引用回查会落空；这多半是 HTML 抽取形态所致，但也提示该文档对编号体系的强依赖。

## 版本与同行评审状态

所据文本为 PMC 全文（HTML 抽取），对应 *STAR Protocols* 的在线版本，含 Summary 至 Troubleshooting 与 Key resources table，但没有卷期页码、没有收稿/接受日期、没有版权行，故无法确认具体版本号。元数据中 peer_reviewed 字段为空，本批判不把"已通过同行评审"当作事实。该刊是否随文公开评审意见与审稿人身份，在本批判可及的文本中无法核实；是否为预印本、有无更正或撤稿，同样无法核实。可确认的是：文首列有 "For complete details on the use and execution of this protocol, please refer to Shi et al. (2021)" 一句，说明本协议存在一份对应的原始研究论文。

DeepSeek
