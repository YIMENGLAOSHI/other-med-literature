# 前核心（precore）突变增强病毒复制、促进 HBeAg 阴性患者持续感染（*Virologica Sinica*，2024）
证据基础：全文（*Virologica Sinica*，2024；DOI: 10.1016/j.virs.2024.03.003）

## 第一遍：两套研究的设计与统计

### 检索式本身不可复现

Materials and methods 给出的检索串是"(hepatitis B OR HBV) AND ((precore OR pre-core) AND (mutant∗ OR variant∗ OR mutation∗) OR G1896A)"。按括号配对读，G1896A 这一支落在外层 AND 组之内、却游离于 precore 词根之外，且整串右括号数目不足。这意味着：读者按原样输入无法得到与作者相同的命中集，而 Supplementary Table S1 又不在本批判可读范围。检索只覆盖 PubMed、Embase、Cochrane 三个库，未说明语言限制、未检索中文库、未做灰色文献与引文追溯（仅一句"manual search"）。对一项以"解决长期矛盾"为目标的 meta 分析，检索的可复现性是第一道门槛。

### "样本量大于 30"这条纳入标准没有依据

Selection criteria 写"sample size of each study was expected to exceed 30"。这个阈值既无文献依据，也无敏感性分析支撑。它的实际后果是：小样本但设计更严的研究（例如按基因型配对、按 1858 位点分层的队列）被系统性排除，留下的多是大型横断面，而这类研究往往缺少基因型与 HBeAg 状态的完整分层。排除标准与效应估计之间的这层关联，文中未讨论。

### 效应量的方向写法让结果无法直接核对

结果给出三个数：合并 WMD=−0.24（P=0.421）、HBeAg 阴性亚组 WMD=−0.87（P=0.014，"高 0.87 log10，即 7.41 倍"）、HBeAg 阳性亚组 WMD=+0.37（P=0.012，"低 0.37 log10，即 0.43 倍"）。同一套 WMD 符号在不同亚组里对应相反方向的解读，说明作者采用的是"突变型减野生型"或相反的顺序，但正文从未说明谁减谁。读者无法在不猜的前提下复算。10^0.87≈7.41、10^−0.37≈0.43 的换算本身是对的，问题在符号约定。

### 该做的亚组没做

作者自己写道"substantial heterogeneity was not reduced even after considering of HBeAg status, and it might be caused by variations in HBV genotype"。G1896A 的生物学效应依赖 1896 与 1858 位点的碱基配对：在 1858 为 C 的基因型（如 A）中该突变破坏茎环稳定性，在 1858 为 T 的基因型（如 B、C、D）中则稳定茎环。因此基因型不是"可能的异质性来源"，而是必须先分层的效应修饰因子。数据提取表里明明收了 genotype 一栏（Data extraction 一节列了"HBV genotype"），却没有按它做亚组或 meta 回归。这是本文最实质的方法学遗漏。

### 异质性模型的选择规则与报告不一致

Statistical analysis 写"I²>50% suggested high heterogeneity and the random-effect model was chosen"，但正文只说异质性"未因分层而降低"，从未给出任何一个亚组的 I² 数值，也没说关键估计用的是固定还是随机效应模型。两个亚组的合并值究竟出自哪个模型，读者无从判断，而这直接决定置信区间宽度。

### 发表偏倚的检验功效不足

Egger 检验 P=0.331，被写成"publication bias was not significant"（原文误作"publication of bias"）。漏斗图不对称检验在 7 项研究时功效很低，P>0.05 几乎不构成"无偏倚"的证据。文中也没有留一法（leave-one-out）或剪补法，无法判断 7.41 倍是否由单项研究驱动。

### 实验部分的 n 全部缺席

全文没有任何一处报告样本量。细胞转染（HepG2、Huh7、HepG2-NTCP）、流体动力注射（HDI）小鼠、人肝细胞嵌合鼠（Hu-URG）三套体系的重复数、每组动物数、独立实验次数，一个都没有。统计一节只写"unpaired two-tailed student's t-test and one-way ANOVA"，数据以 mean±SD 呈现。没有 n，SD 与 P 值都失去解释基础。

### 两个动物模型的混杂没有被处理

HDI 用免疫健全的 C57BL/6J：质粒转染的肝细胞会迅速被固有免疫与适应性免疫清除，而 HBeAg 缺失的突变体改变了抗原暴露谱，其被清除的速度本就可能不同。在这种体系里读到"血清 HBV DNA 更高"，既可以解释为复制增强，也可以解释为清除延迟，本文没有设计区分二者的实验（例如免疫缺陷背景的平行 HDI）。

Hu-URG 嵌合鼠的关键变量是人肝细胞替代率。作者用种属特异引物（RNase P）在 ddPCR 中把 cccDNA 与 repDNA 归一化到人肝细胞数，这一步做得对；但没有报告各组小鼠的替代率区间，也没有把它作为协变量。替代率在个体间的差异通常远大于处理效应。

### 转录组只用了未校正的 P

RNA sequencing analysis 写"P<0.05 was used for filtering differentially expressed genes"。没有 FDR，也没有效应量阈值。以此为基础得出的"ER 应激与 TNF 通路被激活"（Figure 7B、7E）属于富集层面的提示，不能当作通路被证实的证据；在人/鼠双基因组比对中，reads 如何在两个基因组间分配、比例多少，也未报告。

DeepSeek
