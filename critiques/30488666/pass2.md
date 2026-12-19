# FAM3B（PANDER）作为 FOXO1 共激活因子促进肝细胞糖异生（*Journal of Cellular and Molecular Medicine*，2019）
证据基础：全文（*Journal of Cellular and Molecular Medicine*，2019；DOI: 10.1111/jcmm.14073）

## 第二遍：证据强度与结论边界

### 免疫共沉淀只能证明"在同一团蛋白里"，不能证明"直接"

摘要与 Discussion 都用 "directly interacted" 描述 PANDER 与 FOXO1 的关系，依据是 Fig. 3C–E 的 Co-IP：用抗 PANDER 抗体拉下复合物，再检测 FOXO1。问题在于 Co-IP 在含去污剂的全细胞或肝组织裂解液中进行，任何共享同一大分子复合物的蛋白都会被一起拉下。要称"直接"，行业内的最低标准是重组蛋白或体外翻译产物的结合实验（GST pull-down、His-tag 纯化蛋白孵育、SPR/ITC 测亲和力），更高一级是结构解析或交联质谱定位界面。本文一项都没有；作者自己在讨论末尾也写 "the region in PANDER protein which directly interacts with FOXO1 still remains unknown"。既然结合区未知，"直接"这个词就没有实验支撑点。

### 同一张膜上的磷酸化条带被读成"PANDER 使 FOXO1 磷酸化"

Results 第一段写 "The results indicated that PANDER interacted with FOXO1 and phosphorylated FOXO1 in mouse livers (Figure 3C)"。Fig. 3C 是 Co-IP 后的免疫印迹，能说明的是"PANDER 的免疫复合物中含有磷酸化 FOXO1"，即磷酸化 FOXO1 与 PANDER 共存于同一复合物。它不能说明 PANDER 具有激酶活性，也不能说明磷酸化由 PANDER 引起。而且讨论的整体逻辑恰恰相反：PANDER 的作用被解释为"把 FOXO1 扣在核内、阻止胰岛素介导的出核"，也就是维持 FOXO1 的活性状态；胰岛素信号下 FOXO1 的失活依赖 Akt 介导的磷酸化。把"复合物中含磷酸化 FOXO1"当作"PANDER 使其磷酸化"，与全文的机制模型互相矛盾，这一句应删或改写。

### 体内数据是描述性的，因果全靠体外过表达

Fig. 2A、B 显示 db/db 与 HFD 小鼠肝内核内 PANDER 增加（n = 3–5），这是全文唯一的在体观察，属于"病理状态下分布改变"的描述。没有任何在体干预：没有肝特异性敲低或敲除后的糖异生表型，没有在 db/db 背景上做 PANDER 中和或基因删除的救援实验（作者既往工作有部分，但本文未重复）。于是从"核内 PANDER 升高"到"导致糖异生增加"的因果，全部由 HepG2 与原代小鼠肝细胞的腺病毒过表达承担，而在体那一端只提供相关性。

### AS1842856 的"失效"被解释成机制，但解释本身未被检验

Fig. 8A–D 的核心观察是：在 Ad-PANDER 细胞中，1 μmol/L 的 FOXO1 抑制剂 AS1842856 不再抑制 PEPCK/G6Pase 与葡萄糖生成。作者的解读是 "PANDER overexpression-triggered increase in PANDER-FOXO1 interaction induced FOXO1 structure change and interfered the binding of AS1842856 with FOXO1"。这是一个关于构象与竞争结合的假设，验证它只需要一个实验：在 PANDER 过表达细胞中测 AS1842856 与 FOXO1 的结合（如荧光偏振、细胞热位移或直接标记的抑制剂结合）。文中没有做，却把假设写成了结论。另一种同样合理的解释是：过表达体系下 FOXO1 总量与活性过高，1 μmol/L 的抑制在药理学上被"淹没"，与结合位点无关；文中提到的 EC50 为 0.03 μmol/L，用 1 μmol/L 已是 30 倍以上，若仍无效，更像是通路饱和而非结合受阻。

### 人体相关性建立在肝癌细胞系上

全文用 HepG2 代表"人肝细胞"，并在摘要写 "in both human and mouse hepatocytes"。HepG2 是肝癌细胞系，糖异生调控网络、FOXO1 表达水平与胰岛素反应性都与原代人肝细胞有差距（例如其葡萄糖输出主要依赖糖原分解与糖异生的混合），且培养在 25 mmol/L 高糖中。文中确有一处使用原代小鼠肝细胞（Fig. 7E、Fig. 8D），但没有原代人肝细胞或人肝组织的验证。于是"人"这一层的证据实际只有一株癌细胞系，摘要的措辞需要收窄。

### 与临床文献的衔接被写成了铺垫

Discussion 开篇引用了多项临床研究，说明循环 PANDER 在代谢综合征与 2 型糖尿病风险预测中的价值，随后转到本文的细胞机制。这条线索在逻辑上是"生物标志物 → 机制"，但本文测的是肝内 PANDER 的亚细胞分布，与血清 PANDER 浓度之间没有建立任何定量关系：没有测同一批动物的血清 PANDER，也没有讨论分泌型（22 kD）与全长（26 kD）之间的转换。读者若期待"血清 PANDER 高 → 肝内 PANDER 核转位 → 糖异生增加"这条链条，本文提供不了其中任何一环的实测连接。

### 效应量的缺失使"2–3 倍"成为唯一锚点

全文定量都以星号呈现，唯一的数值描述是"核内 PANDER 增加约 2–3 倍"与核质比 0.27/0.73 对 0.05/0.95。葡萄糖生成、PEPCK/G6Pase 的 mRNA 与蛋白变化幅度均未给数值。对一篇主张"新机制"的论文，读者最想知道的恰是幅度：PANDER 过表达使葡萄糖输出增加 30% 还是 3 倍，决定了它是主通路还是边缘调节。缺这一层，机制的重要性无法评估。

DeepSeek
