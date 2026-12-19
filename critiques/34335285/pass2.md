# 雷帕霉素靶蛋白信号通路调控小鼠棕色脂肪细胞的线粒体质量控制（*Frontiers in Physiology*，2021）
证据基础：全文（*Frontiers in Physiology*，2021；DOI: 10.3389/fphys.2021.638352）

## 第二遍：证据强度、偏倚与结论边界

### "棕色转白色"这个表型从头到尾没有被测量

摘要与讨论反复使用 "phenotypic transformation of brown to white adipocytes"、"conversion"、"whitening" 三种说法，但实验结果里没有任何一项是对该表型的直接测量。缺的清单很具体：脂滴形态与直径分布（多房 vs 单房）的定量、脂滴面积占比、甘油三酯含量、UCP1 蛋白的产热功能（而非仅仅是表达量）、去甲肾上腺素或冷刺激下的耗氧、以及米色脂肪标志物。全文唯一涉及脂滴的是 Oil Red O 染色，且只出现在 Supplementary Figure 1D，用途是证明分化成功，不是比较各组。也就是说，本文测到的是"线粒体相关基因与蛋白的丰度变化"，结论却写成了"细胞表型的转化"。这两者之间隔着一整层功能验证。

### 那个表型其实是继承来的，不是本研究的发现

Introduction 与 Discussion 都明确写到，本组此前的报道已显示肥胖状态下 mTORC1 被激活、激活 mTORC1 促进棕色向白色转化、rapamycin 可逆转该转化。也就是说，"mTOR 激活导致棕色脂肪白化"这一命题在本文之前已经成立，本文新增的是"线粒体质量控制标志物随之改变"这一层中介证据。讨论的措辞却把两件事合并："Changes in mitochondrial quality and function upon activation or inhibition of mTOR are likely to be the main cause of brown adipocyte/white adipocyte transformation"——用 "likely" 把中介关系升级为因果关系，而检验这一因果所需的"阻断线粒体质量控制后表型转化是否被取消"的实验并未做。当前证据支持的只是三者相关，而不是三者串联。

### 线粒体"生成"缺了最基础的一个指标

本文用 PGC1α、NRF1、NRF2、Tfam、COX4、COX8B、ATP5B、ELOVL3 这一组转录因子与亚基的表达量代表"线粒体生物合成"。这些都是核编码基因的 mRNA 或蛋白，反映的是转录程序的强弱，不是线粒体数量的增加。衡量生物合成最直接的指标是 mtDNA 拷贝数（mtDNA/nDNA 比值），以及柠檬酸合酶活性或 MitoTracker 定量；三者本文均无。缺少这些，PGC1α 下降只能说明转录程序被压制，不能说明线粒体变少。而"质量控制"这一概念在本文引言里被明确拆成四项，其中生物合成、动力学、自噬三项被"测量"，第四项线粒体通透性转换孔（MPTP）全文一次也没有测。四项里测了三项的替代指标、漏了一项，却仍以"mitochondrial quality control"统称，这是标题层面的越界。

### 一个 p-S6 不足以锚定 mTORC1，leucine 也不是特异激动剂

两条"激活"路径的验证都只用一个下游读数：p-mTOR (ser2448) 与 p-S6 (ser235/236)。问题在于 p-S6 并非 mTORC1 专属——Ras-MAPK 通路经 p90RSK 同样可以磷酸化 S6，而 S6K 的 Thr389 才是更常用的 mTORC1 特异性位点，本文未测。若 leucine 组同时激活了 MAPK，p-S6 升高就不能单独归因于 mTORC1。更根本的是 leucine 的药理属性：15 mmol/l 的亮氨酸是营养物质而非特异激动剂，它既提供碳氮源、也影响一般性蛋白合成与氨基酸感应，还改变培养基的渗透压与营养状态；用它作"mTOR activator"必须有等氮或等渗透压对照，正文没有。Cre 切除 Tsc1 这一条路径更干净，但 TSC1 缺失除激活 mTORC1 外也影响 mTORC2 与其他小 G 蛋白信号，本文未测 p-AKT (ser473) 以作区分。

### 自噬只有三个 mRNA，通量无从判断

线粒体自噬的结论建立在 Beclin、Atg7、BNIP3 三个基因的 mRNA 上（Figure 5A–D）。三者都不是自噬通量的读数：Beclin 与 Atg7 是自噬机器组件，其转录水平与自噬活性可以脱钩；BNIP3 是线粒体自噬的受体之一，其升高既可能表示自噬被启动，也可能表示转录代偿。判定通量需要 LC3-II/LC3-I 比值加溶酶体抑制剂（巴弗洛霉素 A1 或氯喹）下的差值，需要 mito-Keima 或 LC3 与线粒体的共定位，本文一项都没有。用三个 mRNA 支撑 "mTOR signaling pathways change mitochondrial autophagy" 这一小节标题，是本篇证据与措辞落差最大的一处。

### 融合与裂变同向下调，被读成"动力学受抑"

激活 mTOR 时，融合相关蛋白 Mfn2 与 OPA1 下降，裂变相关蛋白 Drp1 也下降；抑制 mTOR 时三者同时上升。作者把这组同向变化解释为"线粒体动力学受抑"与"动力学增强"。但融合与裂变是方向相反的两个过程，两者同步下降更可能意味着整个重塑机器（remodeling machinery）的表达被统一压低，而不是动力学被"抑制"——后者在形态上应表现为线粒体拉长（融合占优）或碎片化（裂变占优），两者都需要形态学证据来区分。全文没有一张线粒体形态图，没有长度或长宽比的定量，也没有 MitoTracker 或电镜。把"两种相反过程的标志物同向变化"写成"动力学受抑"，读者会误以为作者观察到了形态学改变。

### 无法核实（需补充材料）

脂滴形态、甘油三酯含量、耗氧率与 UCP1 功能测定；mtDNA 拷贝数与柠檬酸合酶活性；MPTP 相关测量；p-S6K (Thr389)、p-4EBP1、p-AKT (ser473)；LC3-II/LC3-I 与溶酶体抑制剂实验；线粒体形态图与定量；leucine 的等氮/等渗对照；TSC1 与 mTOR 的蛋白水平验证——正文与可见图注均未提供，本批判无法核实。

DeepSeek
