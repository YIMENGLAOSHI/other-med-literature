# BDNF 缓解强迫症模型小鼠的小胶质细胞抑制与刻板行为（*Frontiers in Molecular Neuroscience*，2022）
证据基础：全文（*Frontiers in Molecular Neuroscience*，2022；DOI: 10.3389/fnmol.2022.926572，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复核性

### 品系名称写错，且这一错误出现在方法的第一句

"Animals" 一节写 "In this experiment, two mouse strains, C57BJ6 and CX3CR1-GFP+/–, were used"。标准品系名是 C57BL/6，"BJ6" 不是任何已知品系；同一段后文又写 "CB57BL/6 WT"（出现在另一篇的相似句式中则更常见），本文虽未重复，但首句的错写足以让读者怀疑动物来源的准确性。对一篇以小鼠行为与小胶质细胞为核心的论文，品系背景直接影响行为基线（C57BL/6 亚系之间的焦虑与运动水平本就有差异），因此这不是无害的笔误。同样，"CX3CR1-GFP+/–" 用短破折号表示杂合，规范的写法是 "+/−" 或 "+/-"，在描述基因型时这种符号应当固定。

### 图注承担了过多正文功能，数字重复且不总一致

Frontiers 的体例把图注放在正文中，本文的图注因此极长：Figure 1 的图注列出了 9 个时间点、18 组均值与标准差、18 个 t 值与 P 值，Figure 4 的图注列出了 5 个时间点的 F 值与自由度。这些数字在结果句里又出现一次，例如 "the RU24969 group circled more times and for a longer total duration than the saline group" 与图注中的 "9.5 ± 1.74 vs. 52.7 ± 3.55, t18 = 10.93"。两处并列本身没有问题，但它把"结果叙述"压缩成了数字搬运，读者很难从正文看出哪些比较是预设的、哪些是事后补做的。更实际的风险是，一旦某处数字改动，另一处很容易漏改；本文 Figure 2B 与 Figure 5B 的同类指标绝对值相差约一倍（0.2636 与 0.1206），正说明跨图数字没有人统一核对。

### 统计量的报告详略不均

Figure 1 与 Figure 2B 给了完整的 t 值与自由度，Figure 2E 只给 P 值不给 t 值，Figure 5B、5C、5D 全部只给 P 值（"P < 0.001"、"P < 0.05"、"P < 0.0001"），没有检验统计量与自由度。Figure 4C 只给了 "F(2, 21) = 0.6426, P = 0.5360"，却没有列出三个处理组各自的总距离均值——而这正是"icv 注射不影响运动"这一结论所需的原始量。方法一节写 "P ≤ 0.05 was considered statistically significant"，图注一律写 "P < 0.05"，两处不等号方向不同，虽属细节，但在同一篇文章里应统一。

### 术语在五个词之间滑动

全文交替使用 "OCD-like behaviors"、"compulsive-like behavior"、"stereotyped behavior"、"stereotypic behaviors"、"rigid behaviors"（后者见于讨论："ultimately leading to the occurrence of rigid behaviors"）。这五个词在精神病理学里指向不同的构造：刻板（stereotypy）是重复运动，强迫（compulsion）是有目的性的仪式化行为，僵直（rigidity）是肌张力改变。RU24969 诱导的转圈在药理学上最接近刻板运动，而本文标题与摘要都用了 "OCD"，讨论中又出现"rigid"，读者难以判断作者主张的到底是哪一种行为表型。术语的滑动会连带影响模型效度的判断：如果只是刻板运动，那么与 OCD 的关联需要额外论证；如果主张是强迫，则需要目的性、抗焦虑性等特征的支持。

### 讨论中一处归因被一句话带过

讨论写 "Although BDNF in the brain is mainly released by neurons, microglia are also an essential source of BDNF. Decreased release of BDNF by microglia may result in decreased overall BDNF levels"。这里承认了脑内 BDNF 主要来自神经元，随后仍把 BDNF 下降归因于小胶质细胞。要支持这一归因，至少需要：小胶质细胞特异敲除 BDNF 后看行为、或测神经元来源 BDNF 是否也下降、或比较小胶质细胞与神经元对总 BDNF 的贡献。文中一项都没有，而摘要与标题都把 BDNF 与小胶质细胞绑定（"BDNF Alleviates Microglial Inhibition"）。这一句"mainly ... also"的让步写法，实际上把最需要论证的地方略过去了。

### 规范板块：有局限、有伦理，但都偏简

正面看，本文按 Frontiers 体例给齐了 Data Availability、Ethics Statement、Author Contributions（分工具体到设计与执行）、Funding（编号完整）、Conflict of Interest，并在讨论末尾单列 "There are some limitations of our study"，列出急性模型与 ICD-10 两周标准的落差、未探索小胶质细胞与神经元的相互作用、鼠与人差异三条。这三条都是真问题，写得也坦诚。

不足之处有三。其一，伦理声明只写 "The animal study was reviewed and approved by Animal Care and Use Committee of Sun Yat-sen University"，无批号。其二，Data Availability 写 "The original contributions presented in the study are included in the article/supplementary material"，未提供任何原始数据或分析代码，而本文的关键数字全部在长图注中，读者无法重算。其三，局限清单里没有本文最要紧的三条：组化与双光子数据的分析单位是切片/细胞而非动物、BDNF 是预处理而非治疗、小胶质细胞功能障碍的必要性从未被检验。作者列出的三条局限都指向"模型与人的差距"，而真正限制结论的是统计单位与实验设计。

### 文内引用只剩作者姓，无法溯源

正文的引用形态统一为 "(Abramowitz et al.,)"、"(Torres et al.,; Veale and Roberts,)" 这样只有作者而无年份的形式，参考文献表在抽取文本中也只剩题名。这几乎肯定是文本抽取丢失了年份与编号，不应算作作者的写作问题；但它带来一个实际后果：本批判无法核对某条论断对应的具体文献，例如"海藻糖促进脑内 BDNF 合成与释放"这一关键前提究竟出自哪一项研究、在什么剂量与给药途径下成立，都无法确认。任何要复用本文机制假设的读者，都必须回到出版方版本核对。

## 版本与同行评审状态

本文文本取自 PMC 正文 HTML，非出版方 PDF 排版版，故无页码、无期刊页眉页脚，无法凭版式判断所见是出版方定稿还是接收后未排版的稿件。正文没有交代该刊的同行评审模式（Frontiers 系列通常提供开放评审选项，但是否在本文采用、审稿人姓名与报告是否公开，文本中未见），评审过程无法核实。文中未见预印本声明、勘误或版本更新说明；检索范围内无法确认是否存在后续更正，此项无法核实。可确认的是文章带有"Publisher's Note"、伦理声明、作者贡献、基金与利益冲突声明，构成 Frontiers 正式发表版本的常规结构。

DeepSeek
