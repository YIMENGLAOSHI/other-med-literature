# 整合网络分析鉴定 m6A 的细胞特异性反式调控因子（*Nucleic Acids Research*，2020）
证据基础：全文（*Nucleic Acids Research*，2020；DOI: 10.1093/nar/gkz1206，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 放线菌素 D 的浓度写成了 5 mg/ml

`## mRNA stability assay` 一节的原文是"treated with actinomycin D (5 mg/ml) for 4, 2 and 0 h after culturing for 12 h"。RNA 稳定性实验常用的放线菌素 D 浓度在微克每毫升级，5 mg/ml 等于常用量的千倍，细胞在这样的浓度下会在数小时内死亡，转录抑制也就无从谈起。这大概率是 mg 与 μg 的笔误，但它出现在方法的核心参数位置：同一段的其余细节（NucleoZOL、18S rRNA 作内参、ΔΔCT）都写得相当具体，唯独最关键的药物浓度差三个数量级。类似量级的问题还有一处顺序错误——时间点被写成"4, 2 and 0 h"，与实验的时间流向相反。方法部分的可复现性由这类数字决定，一个差千倍的浓度足以让复制者做出完全不同的实验。

### 计算框架没有代码，也没有中间结果

`## DATA AVAILABILITY` 只有一句："The raw data of the low-input m6A-seq data have been deposited in the Sequence Read Archive (SRA) database … under the accession number SRP211943"。这篇文章的主要产出是一个计算框架：峰合并规则、winscore 阈值、合并峰取最大窗口比值的做法、WGCNA 的软阈值幂 7、动态剪切得到的 41 个模块、jackknife 取最大 P 的策略、10 次置换定截断、CLIP 与 motif 的 χ² 富集、以及最终 32 个调控因子的判定。上述每一步都可以用代码表达，也都可以用一张表交付，而两者都没有公开：既无代码仓库，也无 25 个细胞系的峰表与 m6A ratio 矩阵，更无模块归属表（Supplementary Table S3 只在补充材料中）。结果是第三方无法重跑这条流水线，也无法核验 29,173 个可变峰的具体名单。对方法学论文，这比原始测序数据的可得性更关键。

### 图注给了 P 值，没给被检验的东西

Figure 6 的七格图注写得相当细致（每格说明比较的是哪些峰），但通篇只给"P-value of two-tailed Wilcoxon test is indicated"，没有给出每次检验的峰数，也没有说明误差或分布的形状。Wilcoxon 检验的 P 值随样本量单调下降，读者看到 1.6×10⁻¹³ 时无法判断这是几千个峰还是几万个峰的结果；而这直接决定该 P 值是否只是大样本的产物。Figure 5 的图注同样缺项：(A) 只说 Q-Q plot，没有给出检验数（59,122）与置换次数（10）；(C)(D) 给了百分比与 P 值，但没有给构成百分比的分母（多少对 RBP–模块）。相对而言 Figure 2 的图注是这一篇里最规范的，逐格写明了检验名（Wilcoxon）与"n.s."的含义，说明作者知道该怎么写，问题出在校对与统一。

### 32 与 33、50% 与 33–46%：两处口径没有对齐

高置信度名单的构造写"26 (52%) and 7 (27%) RBPs also showed significant co-localization"，随后是"We referred these 32 RBPs to high-confidence m6A regulators"；26 与 7 之和为 33，差的那个既未点名也未说明是否两类证据重叠。另一处是 `## Variable m6A sites are away from stop codons` 一节的推论："there were about 50% of stable peaks in each cell line … which was consistent with a recent report that cis-regulation account for 33–46% of the variability of m6A levels"。50% 落在 33–46% 之外，"consistent"一词在此没有依据；而且两者本不是同一个量（一个是稳定峰的比例，一个是 cis 调控解释的变异比例），把比例相等当作机制一致，是写作层面的推论跳跃。

### 细胞系与数据版本的溯源只做了一半

`## Cell culture` 一节写明"All cells were tested for absence of mycoplasma contamination using Myo-Blue Mycoplasma Detector"，这一步值得肯定；但没有细胞系鉴定（STR 指纹）的记录，而 HEK293T 与 HepG2 都是高传代、易错认的常用系，敲低实验的全部结论都依赖这两个系的身份正确。抗体与试剂部分做得很好：METTL3（15073-1-AP, Proteintech, 1:2000）、METTL14（51104S, CST, 1:500）、anti-FLAG M2（F1804, Sigma）、ALKBH5（ab195377, abcam）、FTO（31687, CST）连同稀释比逐一列出，m6A 抗体（202003, Synaptic Systems, 5 μg）与 beads 货号也齐备，这部分的可复现性高于同类论文。测序深度给了"20–40 M strand-specific paired-end reads"。欠缺的是 TCGA 部分的版本：`## Analyses of the cancer module` 只说"downloaded from cBioPortal"，未说明用的是 PanCancer Atlas 还是 legacy 队列、下载日期与样本筛选规则，而 14 种肿瘤的生存分析结果会随队列版本改变。

### 术语与拼写

方法部分的若干专有名词存在明显笔误："HISTA2 (v2.1.0)"应为 HISAT2，"Couts per Million"应为 Counts per Million，"METT14"应为 METTL14，HOMER 那句里的"as the backgroup for RNAs"应为 background。这些不影响结论，但在方法节密集出现，会削弱读者对数值准确性的信任——尤其当同一篇里还有 26+7=33 与 32 的差、以及右上角标尺的单位问题时。术语使用上另有一处需统一：全文交替使用"m6A ratio"与"m6A level"，前者是 IP/input 富集比，后者是修饰水平，二者在文中被当作同义词使用。

## 版本与同行评审状态

本文元数据中没有 peer_reviewed 记录；所据文本是 PMC 正文 HTML（DOI 已回验与 metadata 一致），不是出版方 PDF 排版版，因此没有页码、没有期刊页眉页脚，也无法据版式判断其为出版方定稿还是接收稿。正文未交代期刊的同行评审类型（开放评审、单盲或未声明），文本中也没有审稿意见、作者答复或编辑决定记录。文中未见预印本、勘误、更正或版本更新的声明，是否存在这些记录无法核实。可以确认的只有：资助信息（2018YFA0107200、31771446、201904010181、18ykzd12）与利益冲突声明（None declared）完整，致谢中列出了两位提供建议的同行。

DeepSeek
