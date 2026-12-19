# Kindlin-2 缺失导致小鼠致死性肠梗阻（*Theranostics*，2020）
证据基础：全文（*Theranostics*，2020；DOI: 10.7150/thno.46553）

## 第三遍：写作、报告规范与可复现性

### 单位写错的密度已经影响可执行性

Methods 写 "Protein lysates (40 mg) was loaded in 10% sodium dodecyl sulphate-polyacrylamide gel electrophoresis"，40 毫克蛋白无法进入一张常规凝胶，应为微克级；钙成像写 "loaded with 4 mM Fluo3-AM" 与 "100 mM Angiotensin"，两者都高出常规用量三到六个数量级；张力实验写 "precontracted with KCL (60mM)"，同一句里 KCL 与 KCl 混用，浓度-反应曲线的范围又写作 "from 3 nM to 10 mΜ"，把微摩尔的希腊字母 Μ 误作拉丁字母。单个笔误可以归给校对，但四处关键数值连错，读者按字面复现会得不到任何结果，而这份文本已经被后续引用，错误会随之扩散。同类问题还有 myograph 的气体设置："bubbled with 21% O2: 5% CO2"，常规 Krebs 灌流用 95% O2 与 5% CO2，若真按 21% 氧执行，血管环处于常氧而非高氧状态，张力基线与最大收缩都会不同；这究竟是笔误还是实际条件，方法部分无法判断。

### 图注没有作为独立文本存在，图的读数全部无法核对

本文的图注没有随结构化文本一起抽出，正文只留下 "Figure 3A"、"Figure 5B" 这类指引，[FIG] 条目一条也没有。后果不只是少了几行说明：坐标轴的量纲（收缩力用 mN 还是 ΔE/Emax）、误差棒是 SEM 还是 s.d.、每个面板的 n、显著性符号对应的检验，全都只能从正文句子反推。作者在 Methods 里明确承诺 "The details ... are presented in the corresponding figure legends"，而这份抽取形态恰好使该承诺无法被检查。对一篇图像密度极高的形态学论文，这是最要命的形式缺陷。正文里主图与补充图还常在同一句并列（如 "Figure S3 and Figure 2F"），两者没有视觉区分标记，核对一个数字要在两份文件之间来回跳。

### 基因型的写法在三种对照之间来回滑动

"WT" 在文中有三个所指：cKO 部分先写 "Littermate Kindlin-2fl/fl;SM22α-cre-, Kindlin-2wt/wt;SM22α-cre+, and Kindlin-2wt/wt mice were used as non-depletion controls"，随后写 "we spared the heterozygous group and used the WT littermates as the only control group"；到 iKO 部分又写 "we used iKO mice and their sibling age-matched Kindlin-2fl/fl;MYH-cre- controls (referred to as WT hereafter)"；而 Fig. 3H 又同时比较 "three different controls"。三处"WT"分别指不同基因型，读者若按后文的"WT"去回看前文的图，会得到不同的对照含义。fl、cre、cKO、iKO 四个缩写在首次出现处均未展开，iKO 的 "i"（inducible 还是 induced）也无定义。这一滑动会直接改变统计解释：若 Fig. 3H 的"三种对照"含杂合子，则对照侧混入了一个中间基因型，iKO 与对照的差异被摊薄；而正文又说 "we spared the heterozygous group"，两处说法互相矛盾，读者无法确定那个面板究竟比了几组、每组是谁。Cre 转基因本身的合子型（半合子还是纯合子）在方法里也从未说明，而 Cre 剂量会影响重组效率与敲除嵌合程度。

### 品系背景与繁殖细节缺失，实验无法照做

Methods 只写 Kindlin-2 floxed 小鼠 "were developed by our lab"、SM22α-cre "were bought from Nanjing Biomedical Research Institute of Nanjing University"、MYH-cre 由 "Wei Li lab" 提供，没有写遗传背景（C57BL/6 还是混合背景）、回交代数、饲养设施、每笼动物数。他莫昔芬给了浓度与天数（"1 mg/day; 5 consecutive days; 10 mg/ml of tamoxifen in corn oil"），却没有给注射体积，10 mg/ml 配 1 mg 意味着 100 μl/日，这个数字只能由读者自行推算。相对做得好的地方是抗体清单列了货号与稀释度（如 "Kindlin-2 (Sigma, K3269, 1:500 dilution)"）以及 qPCR 引物序列全部给出，这两项在同类论文中常被省略。缺口在别处：qPCR 只用 GAPDH 一个内参，而 iKO 组织的细胞组成与代谢状态都已改变，单内参最容易出现系统性偏移；张力实验也没有写归一化方式（按湿重、按环周长，还是按 KCl 最大收缩），而 "less sensitive response" 的幅度恰恰取决于这一选择。

### 若干描述性错误改变了段落的含义

Introduction 写 "SM22α is a putative calcium-binding protein that is expressed in cardiac, smooth, and skeletal muscle cell lineages"，SM22α 通常被描述为肌动蛋白结合蛋白（calponin 相关家族），把它说成钙结合蛋白会让后文"钙通路"的论证显得比实际更有铺垫。TUNEL 方法段开头写 "In belief, the embryos and adult tissues sections were hydrated"，应为 "Briefly"。MYH-cre 的定义写成 "MYH-cre mice, or synonym of MyH11-ERT-Cre mice"，而同一段的基因型鉴定引物里 ERT 与 Cre 的关系未交代。Fig. 6A 的描述把苯肾上腺素引起的收缩称作 "endothelium-dependent contraction"，苯肾上腺素作用于平滑肌 α1 受体，与内皮无关。引用层面也有一处可疑：Discussion 中同一个编号 (57) 先用于支持 "phosphorylation of Akt inhibits proliferation and promotes apoptosis in SMCs"，两句之后又用于支持 "LncRNA GAS5 inhibiting apoptosis of SMC" 这一方向相反的论断，同一文献同时承担相反论证，读者无法判断是编号错位还是转述失真。这些错误单看都不致命，合起来却会让读者对全篇数值的校对程度产生合理怀疑，而本文的说服力恰恰高度依赖数值。

### 报告规范：伦理、随机化与数据可得性同时缺席

伦理只有一句 "All animal experiments were approved by the Peking University Animal Care and Use Committee"，没有批号、没有批准日期。全文没有随机化、分组隐藏、测量盲法、样本量依据与排除标准的表述，也没有 ARRIVE 清单或等效声明；形态学与电镜读片这两处最需要盲法的环节尤其如此。文末只有 "## Supplementary Material" 下的 "[SUPPLEMENTARY] Supplementary figures and tables." 占位，Data availability、利益冲突、参考文献表一概没有，而正文引用编号已排到 58——Discussion 中关于 CIPO 与 MMIHS 流行病学（"One-third of congenital CIPO cases are due to smooth muscle myopathies"）的论断因此无法溯源。作者贡献段落逐一列了十一位参与者的具体分工（"Xiaokun He: Designs, performs experiments, data analyzing and paper writing" 等），这在同类论文中并不常见，值得记一分；但分工中没有统计负责人，也没有数据管理与分析代码的交代，而本文的定量恰恰集中在统计环节。

### 无法核实（需补充材料）

小鼠遗传背景与回交代数；他莫昔芬注射体积；Fig. 3A、3F、5A、5B、6A–6F 各面板的 n、误差棒定义与检验；Fig. 7C–7E 的差异基因阈值；Supplementary Figure S1–S5 与 Table S1–S3 的实体内容；参考文献表、数据可得性与利益冲突声明；动物伦理批号——所据文本均无，本批判无法核实。

## 版本与同行评审状态

元数据没有 peer_reviewed 字段，本批判不据此认定"已通过同行评审"。所据文本是 XML 抽取形态：含 ABSTRACT（按 Rationale/Methods/Results/Conclusion 四段式）、Introduction、Methods（九个小节）、Results（六个小节）、Discussion、Supplementary Material 与 ACKNOWLEDGEMENTS，段内保留了 Author Contributions 的人员分工（"Xiaokun He: Designs, performs experiments..."），说明它来自出版商的结构化全文而非 PDF 转换。抽取不完整的地方有三处：图注缺失、参考文献表为空、补充材料只剩占位符，因此无法判断当前文本与出版版本是否逐字一致。全文没有收稿/修回/接受日期，没有评审人致谢，也没有 "Peer review information" 一节，评审形式（单盲、双盲或公开）无法确认；是否存在预印本、勘误或后续更正，文本内没有线索，同样无法确认。可以确认的只有期刊属性：*Theranostics* 为同行评审期刊，这属于期刊层面的事实，不能替代对本文具体评审过程的核实。

DeepSeek
