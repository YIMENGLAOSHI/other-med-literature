# U1 反义吗啉代寡核苷酸（AMO）破坏 U1 snRNP 结构并促进前体 mRNA 内含子区 PCPA 修饰（*The Journal of biological chemistry*，2023）
证据基础：全文（*The Journal of biological chemistry*，2023；DOI: 10.1016/j.jbc.2023.104854，PMC 正文 HTML）

## 第三遍：术语、方法命名与报告规范

### 叫"体外重构体系"，用的却是细胞核提取物

引言之后的论证里有一处关键措辞："we first utilized an in vitro reconstitution system previously applied to characterize the structure of U1-snRNP–RNAPII"，紧接着又自己交代 "Instead of using purified U1 snRNP and RNAPII components, we used HeLa NE for in vitro assay."。这两句互相取消："reconstitution" 在生物化学里的含义是用纯化的组分重建一个最小体系，而核提取物含上千种蛋白与内源 snRNP，不可能被称为重构。这不是术语洁癖：该实验的结论是"在 U1 AMO 存在时 RPB1 更容易从 DNA–pre-mRNA 杂合体上脱落"，而在核提取物里，任何影响 RNAPII 稳定性、磷酸化状态或降解的因素都会给出同样结果，作者无法把效应归给 U1 snRNP。同一段还写 "Mutation of U1 snRNA binding site apparently decreased the binding of both U1 snRNP and RPB1, indicating that U1 snRNP contributes to the association of RPB1 with DNA–pre-mRNA"——用突变 RNA 做因果推断，前提仍是体系里没有其他组分在起作用，而这个前提已被作者自己否掉。

### 同一个现象，先写"显著下降"，后写"轻度下降"

Results 开头描述形成假说的第一个观察："in the nuclear extract (NE) prepared from HeLa cells, coimmunoprecipitation (co-IP) analysis using anti-U1C antibody showed that U1-70K and U1A, two other U1 snRNP–specific proteins, were significantly downregulated in the IPed sample using U1 AMO–treated NE"。随后正式呈现的实验换成抗 U1A 抗体，结论变成 "we observed a mild decrease in U1-70K protein and an apparent reduction in U1-C protein in the IPed products for U1 AMO–treated samples (Fig. 1B)"。"significantly downregulated" 与 "a mild decrease" 描述的是同一现象在两个抗体下的表现，前者还用了"显著"这个词，却既没有 P 值也没有重复数。这类同一现象两种强度的表述在同一节内出现两次（体内实验处亦有 "It appeared that the U1 inhibitory effect is more pronounced than the results obtained in the aforementioned experiment"），会让读者无法确定作者自己认定的效应量级。

### 缩写与拼写层面的错误影响了关键词的可检索性

可逐条指出的有：摘要写 "the U1 snRNP–RNAP polymerase II interaction"，而 RNAP 已经是 RNA polymerase 的缩写，展开后成了"RNA 聚合酶聚合酶 II"；同一摘要另一处亦写 "RPB1, the largest subunit of RNAP polymerase II"。正文写 "ChIP-SSeq"（多一个 S）。方法节写 "in vitro mRNA 3′’ processing assays"（撇号与 prime 混用，同一小节里另有 "3′" 与 "3ʹ" 两种写法）。结果部分写 "the same aformentioned co-IP analysis"（aforementioned 拼错）。蛋白名在 "U1C"、"U1-C"、"U1-70K" 三种写法间摇摆，Fig. 1B 图注用 "U1C"，正文该段用 "U1-C"。AMO 的全称在同一篇文章里被定义两次（摘要一次、Fig. 1 图注一次："AMO, antisense morpholino oligonucleotide"）。这些单看都是小疵，但本文的核心检索词正是 "U1 AMO" 与 "PCPA"，缩写写法不统一会直接影响他人按关键词定位这篇论文。

### 抗体货号写成"应要求提供"

"Western blotting" 一节的原文是 "Other primary antibodies were purchased from Abcam or Santa Cruz Biotechnology (catalog number available on request)"。一篇 2023 年的 JBC 论文，在数据已经存入公共数据库（"GSE192943"、"PXD040405"）的前提下，把抗体货号设为"应要求提供"，与数据共享的方向相反。抗体是这类研究的判定工具：Ser2P 与 Ser5P 的区分、CPSF160 与 CPSF30 的区分，全部依赖克隆的特异性。货号不给，等于把可复现性留在作者手里。同一篇里 iCLIP 用的两个抗体反而给了完整货号（"WDR33 [A301–152A] and CstF64 [A301–092A]"），这种不一致说明缺货号不是期刊格式所限。

### 缺失的小节：资助、作者贡献、细胞系鉴定

全文有 `## References`、有 "Data availability"、有 "Conflict of interest"（"The authors declare that they have no conflicts of interest with the contents of this article."），但没有资助声明，没有作者贡献分工，也没有细胞系鉴定与支原体检测的说明。"Cell culture and oligonucleotide/plasmid transfection" 一节的全部内容是 "HeLa cells were cultured in Dulbecco's modified Eagle's medium supplemented with 10% fetal bovine serum."。HeLa 是出了名的交叉污染与基因组不稳定细胞系，至少应说明是否做过 STR 鉴定、是否定期检测支原体。此外，"HeLa NEs were purchased from IPRACELL" 没有给批号，而体外剪切/加尾实验的全部结果都建立在这批核提取物上。

### 参考文献只剩题目

`## References` 一节可数出约 40 条，全部只有题目，例如 "U1 snRNP protects pre-mRNAs from premature cleavage and polyadenylation"、"U1 snRNP telescripting: molecular mechanisms and beyond"，没有作者、期刊、年份与 DOI。这与正文中 "as previously described"、"previously reported"、"our recently published 3′-seq data and QuantifyPoly(A) pipeline" 等多处指向性引用形成冲突：读者知道作者指的是自己的工作，却无法定位是哪一篇。对一篇要与既有 U1-CPAF 模型对话的论文，对手方与自家前作都无法检索，学术脉络就被切断了。

### 版本与同行评审状态

本文所据文本为 PMC 正文 HTML，不是出版方 PDF 排版版，故无页码、无期刊页眉页脚，无法从版式判断所读是出版方定稿还是接收稿。元数据中没有 peer_reviewed 字段，不能据此确认评审状态。正文没有任何关于审稿流程、审稿人或编辑决定的说明，期刊采用何种评审类型（开放评审、单盲或未声明）在本篇文本中无从判断。全文未提及预印本、勘误、更正或版本更新；可确认的只有 DOI 10.1016/j.jbc.2023.104854 与 2023 年的出版信息，以及两类数据的存放编号 GSE192943 与 PXD040405。需要说明的是，参考文献只剩题目很可能来自抓取时的字段丢失；但抗体货号写成"应要求提供"、体外体系被称作"reconstitution"、缩写与拼写不统一三项属于正文内容本身，不因抓取方式而改变。是否存在后续更正，无法核实。

DeepSeek
