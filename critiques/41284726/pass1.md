# ORF45 诱导的细丝蛋白 A 磷酸化促进细胞运动与卡波西肉瘤相关疱疹病毒的接触依赖性感染（*PLoS Pathogens*，2025）
证据基础：全文（*PLoS Pathogens*，2025；DOI: 10.1371/journal.ppat.1013737，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 全文只有一种检验，且被用在多组、多时间点的比较上

「Statistical analysis」一节只有两句话：「Significant differences between experimental groups were determined by two-tailed unpaired Student's t-test. Values of p < 0.05 were considered statistically significant.」而实际的数据结构远比这复杂：Fig. 5 与 Fig. 6 是 WT、S2152A KI、KO 三组并列，Fig. 7 还叠加了未感染、Bac16、STOP45 三种状态与多个时间点，Fig. 1D 是五种重组病毒（Bac16、STOP45、ORF45F66A、RN、RC）并列。

三组以上的比较逐对做 t 检验，会使第一类错误率随比较次数累积上升；本文没有做方差分析，没有做多重比较校正，也没有说明哪些比较是预先设定的、哪些是事后挑选的。图注里的星号系统也只给符号不给数值（「*, p < 0.05; **, p < 0.01; ***, p < 0.001; ****, p < 0.0001, t test」），读者无法知道具体的 p 值与自由度。对于一份以「某基因敲除/敲入后表型改变」为核心证据的论文，这一点直接影响到每一个结论的强度判定。

### 敲除与敲入都是单克隆，却没有做敲除后的野生型回补

「Establishment of Filamin A knockout (KO) and S2152A knock-in cell lines」一节交代，KO 与 KI 都是在 HEK293-mCherry 背景上用 CRISPR-Cas9 加单克隆挑选建立的，KO 用抗 FLNA 抗体做 Western blot 验证，KI 用抗 pFLNA Ser-2152 抗体在 20 % FBS 刺激 0.5 h 后验证。验证方式本身是规范的。

缺的是回补。整个研究没有在 FLNA KO 细胞里重新表达野生型 FLNA 并观察表型是否恢复，因此「KO 细胞的表型差异来自 FLNA 缺失」这一步只依赖单克隆间的比较。单克隆细胞系在增殖速度、贴附能力、整合素表达、糖胺聚糖修饰上都可能有基线差异，而本文所有关键表型（2 h 入胞量、24 h GFP 阳性率、划痕愈合速度）恰恰都是这类容易受克隆背景影响的指标。缺少回补，就无法排除「选到的这个 KO 克隆本身贴附就差」这一解释。

### 敲除与敲入的表型幅度几乎相同，这既支持也削弱了「磷酸化依赖」的论断

Fig. 5C 的结果是「lower levels of intracellular viral DNA at 2 h post infection were observed in Filamin A KO and KI cells compared with WT cells」，Fig. 6A 写「Filamin A KO and S2152A KI similarly decreased the percentage of GFP-positive Bac16-infected cells」，Fig. 7A 写「both Filamin A KO and KI reduced cell migration」。

作者把这读作「磷酸化是必需的」：既然连蛋白都在、只是不能磷酸化的 KI 也出现缺陷，说明缺陷来自磷酸化而非蛋白缺失。这个推理有一半成立，另一半被忽略——KO 与 KI 幅度相同，同样可以解释为「S2152A 这个点突变破坏了 FLNA 的整体构象或二聚化，使其功能等同于缺失」。要区分这两种解释，需要第三个等位基因：S2152D 或 S2152E 的磷酸化模拟突变。若 S2152D 能恢复表型而 S2152A 不能，磷酸化依赖才算被证明；本文没有做这个对照，因此「磷酸化」与「该位点的结构完整性」在证据上仍然不可分。

### 过表达体系里 S2152A 是显性负性，作者却把它当作「磷酸化缺陷」来解读

「Filamin A phosphorylation is required for ORF45-induced cell detachment and migration」一节的做法是：在 HEK293 细胞里瞬时转染 FLNA WT 或 S2152A，再感染 ORF45 慢病毒，观察贴附与迁移。这里的内源 FLNA 并未被敲除，S2152A 是在野生型蛋白存在的背景下过量表达。

在这种设置下，S2152A 更可能以显性负性方式干扰 FLNA 二聚体（FLNA 以二聚体形式交联肌动蛋白），从而整体改变细胞骨架，而不只是「去掉一个磷酸化位点」。文中确实观察到「Filamin A-S2152A overexpression strongly recovered the spread and adhesion of the ORF45-expressing cells」——一个不能磷酸化的突变体反而「恢复」了贴附，这在机制上并不直观：若磷酸化促进脱附，阻止磷酸化应当维持贴附，这确实与观察一致；但同一段又写「Filamin A overexpression augmented it」（野生型 FLNA 过表达增强了 ORF45 引起的贴附下降），意味着野生型与突变体在同一实验里方向相反，而两者的表达量是否可比、转染效率是否一致，方法节没有给出任何定量。

### 接触传播实验的供体细胞按「是否脱落」来收集，而脱落本身正是被研究的表型

「Cell-free and cell contact-mediated viral infection」一节的流程是：供体细胞诱导 48 h 后洗两次、换液，「The detached cells were collected at 72 h and added directly to HEK293-mCherry or HEK293 cells at a 1:1 ratio」。

问题在于，脱落正是本文要研究的表型：Bac16 细胞在裂解晚期会脱附堆积（Fig 2D），而 STOP45 细胞不脱落。按「收集脱落的细胞」这一标准取材，WT 供体与 STOP45 供体、乃至 FLNA KO/KI 供体所能提供的细胞数从一开始就不相等，1:1 的比例只能靠补足体积或补足细胞数实现，而文中没有说明如何补足。若供体池大小随基因型系统变化，那么 Fig 6B 里 STOP45 组感染率极低就不能全部归因于「病毒产量低、运动性差」，也可能只是参与接触的供体细胞更少。这是一个与核心结论直接相关的取样偏倚。

### 接触传播没有排除游离病毒的贡献

Fig. 6B 的读数是在共培养 24 h 后数 mCherry 阳性细胞中的 GFP 阳性比例。共培养体系里有大量从供体细胞释放的游离病毒，而本文自己的数据显示游离病毒在 MOI = 10 时足以高效感染（Fig. 6A）。要证明这一读数是「接触依赖」的，常规做法是加抗 KSHV 中和抗体、或在 Transwell 小室中隔开细胞、或用不含细胞的供体上清作平行对照。

文中一项都没有。作者用「S5 Fig」做了反向验证（FLNA KO/KI 作为供体、正常 HEK293 作为受体时感染率「minimally affected」），这证明了供体侧 FLNA 不影响产毒，但不能证明受体侧的感染是经接触而非经上清发生的。

### 方法节把 HUVEC 写成上皮细胞，且列了一个从未使用的抗体

「Cell lines, reagents and plasmids」一节的原文是「Human umbilical vein epithelial cells (HUVECs) were purchased and cultured in complete endothelial cell medium supplemented with growth factors」——同一句里既称 epithelial 又称 endothelial cell medium，HUVEC 的标准全称是人脐静脉内皮细胞。这不是无关的笔误：本文的立论之一就是内皮细胞是 KSHV 裂解复制的天然支持细胞，把研究中最常用的原代细胞类型写错，会让读者怀疑实验记录与描述之间的一致性。

同样的问题出现在抗体清单：「Immunohistochemical phosphorylated FLNA Ser2152 antibody was obtained from Genetex, Inc.」，但全文没有免疫组化实验，只有免疫荧光与 Western blot；免疫荧光用的是「rabbit anti-p-Filamin A and mouse anti-ORF45 antibodies」，其来源与货号又与前面列的 CST 抗体不完全对应。抗体是这类论文最基础的可复现要素，清单与实际使用对不上，等于把复核成本转嫁给读者。

### 无法核实（需补充材料）

各组实验的 n 与独立重复次数（多数图注只写「three independent experiments」，未写每组细胞孔数）；误差棒代表 SD 还是 SEM；Western blot 的内参与定量方法；FLNA KO 细胞的野生型回补实验；S2152D 磷酸化模拟突变的结果；供体细胞共培养时如何保证 1:1 的细胞数；接触传播实验是否使用中和抗体或 Transwell 对照；HUVEC 的来源批次与鉴定证书；抗体货号、稀释比与 RRID；t 检验的具体 p 值与自由度。以上信息在正文与可见补充材料中均未给出，本批判无法核实。
DeepSeek
