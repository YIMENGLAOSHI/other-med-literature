# EGCG 通过阻断淀粉样 β-折叠结构转化抑制脂褐素形成（*PLOS ONE*，2016）
证据基础：全文（*PLOS ONE*，2016；DOI: 10.1371/journal.pone.0152064）

## 第三遍：写作、报告规范与可复现性

### 蛋白羰基的单位在这个量级上不成立

Results 写 "Protein carbonyl content of D-gal-induced brain aging cortex was 107.1 nmol/ng prot, which was 5.7 times higher than that of the negative control group"。羰基含量通常以 nmol/mg 蛋白表示，nmol/ng 相当于每纳克蛋白含上百纳摩尔羰基，换算立即可见荒谬：1 g 蛋白将携带 10⁸ 摩尔量级的羰基。对照组的推算值（107.1 ÷ 5.7 ≈ 18.8）同样带着这个错误单位。单位错了三个数量级，读者无法把本文数值与文献中的羰基水平作任何比较，也无法据此判断 5.7 倍这一倍数是否可信。这一处本可由编辑或审稿人在校样阶段发现，却留在了正式版本里。同一段还把"5.7 倍"写成不带置信区间的点估计，读者无法判断这一倍数的稳定性。同样，Fig. 3C 的柱状图没有标出每组的散点，n = 3 的分布若有一个极值，读者在图上完全看不出来。

### "SD of the mean" 把两种离散度混成一个词

Statistical analysis 写 "All data were expressed as mean ± standard deviation (SD) of the mean from three independent experiments"。"standard deviation of the mean" 在统计上没有定义：要么是标准差（SD），要么是均值标准误（SEM），两者相差 √n 倍。此处把 SD 与 "of the mean" 拼在一起，读者无法判断误差线到底是哪一种。Fig. 1 图注又写 "Data are expressed as means ± SD, n = 3"，Fig. 3 只写 "n = 3" 而不说误差类型。在一篇用误差线长度支撑"显著"判断的文章里，这个混淆直接影响读者对效应量的估计，也让第三方无法在复算时选择正确的检验。若误差线是 SEM，n = 3 时真实离散度约为图示的三倍，肉眼所见的"分离"会明显缩小。误差类型的混用还会影响图间比较：同一篇文章里不同图若分别用 SD 与 SEM，误差线长度不可直接对比。

### 术语与拼写错误密集，且集中在核心概念上

全文反复出现 "biomacrolecules"，正确拼写应为 biomacromolecules，而它恰好出现在"羰基-氨基交联与生物大分子结合"这一核心机理句里（"crosslinks with biomacrolecules"、"binding with biomacrolecules"、"native state of biomacrolecules"）。试剂名把 Pierce 写成 "Piece"（"BCA protein assay reagent (Piece)"），干燥设备写作 "sirocco-blasting drying trunk"，"tea EGCG (98%)" 缺了纯度符号前的"≥"。单看每一处都是笔误，但集中出现在方法节与机理陈述里，会让复现者难以确定试剂型号与操作条件，也使"98%"究竟是纯度下限还是实测值无法判断。方法节另写 "All surgery was performed under sodium pentobarbital anesthesia"，而全文没有任何手术操作，这句显然是沿用其他稿件的模板文字。同类模板残留还有"All efforts were made to minimize suffering"在伦理与方法两节重复出现，属于复制粘贴未清理。

### 同一批数据的统计标注在两处不一致

Fig. 3 的图注给出两套符号："##P<0.01 represents the statistical significance vs. control group; **P<0.01 represents statistical significance vs. D-gal-treated group, n = 3"，属于较规范的标注。但正文对该图的描述只有一句 "EGCG-treated groups exhibited high inhibitory activity (Fig 3C)"，没有抑制率、没有剂量间的比较结果，也没有说明 10 与 20 两个剂量是否彼此不同。相对地，Fig. 1B 写 "with a significant reduction in fluorescence signal (~10%)"，却既未给 P 值也未给符号。同一篇文章里，统计标注的密度与正文叙述的密度彼此错位，读者只能自行在图与文之间做拼接。图注用"##"与"**"两套符号，却未说明同样是 0.01 为何要区分，读者无法判断两组比较是否经过同一套校正。更规范的做法是直接给出精确 P 值与检验名称，让读者自行判断是否需要在多终点下做校正。

### 数据可得性声明与实际提交内容不匹配

本文的 Data Availability Statement 是 "All relevant data are within the paper"。但正文的多处关键证据以图像形式存在而无原始数据：Fig. 1C 与 Fig. 3E 的电镜图只有代表性视野，没有颗粒计数；Fig. 2 的 FTIR 只有归一化后的拟合曲线，没有原始吸光度；Fig. 3B、3D 的 Western blot 只有裁剪后的条带，未提供未裁剪原图。以"数据都在文内"回应可得性要求，实际上使第三方无法复核任何一条定量结论。作者贡献部分也值得注意："Performed the experiments" 与 "Analyzed the data" 列的是同一批人（SC、JZ、NZ、HY），数据独立分析这一环节在署名上没有体现。数据可得性声明本应指明哪些数据可应要求提供，本文选了最省事的一种写法，实际上关闭了复核通道。

### 摘要的分段方式掩盖了方法学信息

摘要把内容拆成 Background、Methods and Results、Conclusions 三段，其中 "Methods and Results" 一段写 "We explored the mechanism of the neutralization process from protein, cell, and animal levels using spectrofluorometry, infrared spectroscopy, conformation antibodies, and electron microscopy"，用一串技术名替代了剂量、样本量与终点。读者从摘要中得不到任何可用于判断证据强度的数字：没有 EGCG 浓度、没有动物只数、没有给药时长、没有效应大小。这与期刊对结构化摘要的要求并不冲突，但对一篇结论跨度很大的文章，摘要层的信息缺失放大了后文的过度概括，也使只读摘要的读者无从发现体内剂量的矛盾。摘要还把"protein, cell, and animal levels"三个层次并列，暗示三层证据等强，而三层各自的样本量与终点并不对等。摘要层若不写清剂量与只数，读者几乎必然会按"体内外一致"来理解，而本文体内部分恰恰是最薄弱的一环。

### 无法核实（需补充材料）

蛋白羰基的原始单位与标准曲线；误差线是 SD 还是 SEM；每组用于 Western blot 的小鼠编号与笼号；Pierce BCA 试剂盒货号；EGCG 纯度证书；FTIR 原始吸光度与拟合参数；电镜颗粒计数；未裁剪 Western 原图；评审记录——以上均无法核实。

## 版本与同行评审状态

元数据没有 peer_reviewed 字段，本批判不把"已经同行评审"当作来自元数据的事实。所据文本是 PLOS 排版 PDF 的抽取形态：页脚保留 "PLOS ONE | DOI:10.1371/journal.pone.0152064 March 31, 2016" 与 "1 / 13" 至 "13 / 13" 的页码，左侧栏保留 Citation、Editor、Received、Accepted、Published、Copyright、Data Availability、Funding、Competing Interests 等元数据块，正文含摘要、引言、Materials and Methods、Results、Discussion 与 39 条参考文献，结构完整，但表格与图注在抽取后被拉成单列，个别上标与希腊字母已失真。文本明确给出 "Editor: Jie Zheng, University of Akron, UNITED STATES" 与 "Received: December 6, 2015 / Accepted: March 8, 2016 / Published: March 31, 2016"，可确认经过编辑流程；但正文不含评审意见、决定信或评审人名单，评审深度无法确认。是否存在预印本、勘误或更正，文本未提及，无法确认。

DeepSeek
