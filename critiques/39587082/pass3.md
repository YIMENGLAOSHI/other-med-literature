# 尿素转运蛋白的尿素渗透机制与三类抑制模式的结构解析（*Nature Communications*，2024）
证据基础：全文（*Nature Communications*，2024；DOI: 10.1038/s41467-024-54305-y）

## 第三遍：写作、报告规范与可复现性

### 结构论文该报的验证指标被推到补充材料

一套冷冻电镜结构工作的最低报告集包括：每张图整体与局部分辨率、方向 FSC、粒子筛选漏斗、模型与密度拟合统计、配体密度验证。本文正文给了分辨率（hUT-A2 与 zf-UT 复合物 2.6–3.3 Å、hUT-A3 2.3 Å、hUT-B 2.4 Å）和粒子数（apo-hUT-A2 自 2,530,038 颗筛至 183,080 颗），但局部分辨率、方向 FSC、模型质量统计全部落到 Supplementary Table 1、2 与 Supplementary Figs. 2–5，正文找不到一个模型质量的数字。只读正文的人无法判断 3.3 Å 的 ATB3 复合物在配体口袋处的实际可解释程度，也就无法自行校准文中 "unambiguous EM density" 的分量。

### 登录号与源数据比同类论文完整

11 套结构配齐 11 个 EMD 号（EMD-38270 起，25a-hUT-A2 为 EMD-38268）与 11 个 PDB 号（8XD9 起），MD 输入文件提供 figshare 链接，Source Data 覆盖 Fig. 1c、1e、1g、3g、3h、4i、6a、6i、6j、7a、7k、8a、9a 及 Supplementary Figs. 1f、7、9。这是全文最经得起核查的部分。仍缺的是：MD 轨迹本体未提供，metadynamics 的 PLUMED 输入与自由能面原始数据未提供，突变体 IC₅₀ 的逐点剂量数据是否进入 Source Data 需查源文件，本文本无法核实。

### 残基编号与图号的一致性

同一个脯氨酸残基在正文里既写作 P336^ECL2b（Fig. 6c 段、L-P 口袋定义处、Discussion），又写作 P336^ECL2a（比较 hUT-A2 与 hUT-B 的那段："P336ECL2a ... replaced by A337ECL2a"），对应的 A337 同样在 ECL2a 与 ECL2b 之间摇摆。二级结构归属命名不统一，按图索骥者会找不到该残基。另一处是 Fig. 6i、6j 图注列了 F120L、F120V、L202V 三个突变体，正文只讨论 L202V 与 F120L，F120V 的结果既未呈现也未说明为何略去。Fig. 2 的 a–d 被正文用来指代九套 hUT-A2 与 zf-UT 结构，图注只对应四个整体密度图，结构数与图号之间需要读者自行拼接。

### 一句话里的两个相反承诺

Data availability 先写 "All data produced or analyzed in this study are included in the main text or the supplementary materials"，紧接着写 "Data supporting the findings of this manuscript are available from the corresponding authors upon request"。前者声明全部可得，后者保留按需索取的口子，二者不能同时成立。对结构论文而言，第一句本应意味着全部 map、模型与源数据均已公开；实际仍有一句 "upon request"，读者无法判断哪些内容落在口子里。

### 伦理、资助与利益冲突

研究不涉及人或动物，无需伦理审批，文中亦无伦理声明，这不构成缺陷。利益冲突为 "The authors declare no competing interests"。但在本批判所据的 PMC 文本中检索不到资助（Funding）与致谢段落，故资助来源只能列为无法核实，不能判为未申报。细胞方面只写 HEK293 与 SF9，没有 STR 鉴定、支原体检测或传代上限的交代，对以瞬转表达量为前提的功能比较而言，这一项缺失会影响他人复现。

## 版本与同行评审状态

本文本取自 PMC 全文 HTML，对应 *Nature Communications* 的出版版本（DOI: 10.1038/s41467-024-54305-y），不是预印本排版。文中 Peer review 一节写明 "A peer review file is available"，并列出具名审稿人 Gamma Chi、Ming Han、Zhi-Jie Liu 及其余匿名审稿人；但评审意见正文、轮次与作者答复均不在本文本内，评审过程只能判为无法核实。是否存在更正、撤稿或版本更新，本文本无法判断；期刊分区与影响因子不属本文本信息，一律无法核实。

DeepSeek
