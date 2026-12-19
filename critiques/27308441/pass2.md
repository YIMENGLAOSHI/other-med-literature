# 致癌长链非编码 RNA FAL1 在人类癌症中的作用（*Molecular & cellular oncology*，2015）
证据基础：全文（*Molecular & cellular oncology*，2015；DOI: 10.4161/23723556.2014.977154，PMC 正文 HTML）

## 第二遍：机制链上的每一环

### 从"能结合"到"使其稳定"之间没有实验

机制段的写法是："we investigated proteins that associate with FAL1 using RNA pull-down technology. BMI1... was initially identified and validated as a FAL1-interacting partner."，随后一句跳到 "Further studies indicated that FAL1–BMI1 association significantly enhanced BMI1 protein stability as well as the level of ubH2AK119"。从"结合"到"稳定"是一次功能跃迁，中间至少需要三样东西：证明结合是直接的（紫外交联或纯化组分）、证明稳定性改变发生在蛋白层面（放线菌酮追踪测半衰期）、证明稳定性改变依赖结合（结合缺陷突变体）。这篇短文一样都没有交代。而"稳定"这个词本身也有歧义：它可以是降解变慢，也可以是翻译变快；若是后者，机制就与 RNA 结合蛋白的翻译调控有关，与"结合后保护蛋白"是两回事。评论体例允许省略细节，但当省略的恰好是因果链的第一环时，后面的 PRC1 活性、p21 抑制、肿瘤生长都悬在这一个未展开的动词上。

### RNA pull-down 的对照一句没提

"RNA pull-down technology" 是全文唯一的分子互作方法名。这类实验最常见的假阳性来源是 RNA 与蛋白的非特异静电结合，以及 beads 本身的吸附；标准对照包括反义序列 RNA、无关 RNA（如 poly(A) 或 GFP 片段）、以及 beads-only。短文没有提到其中任何一个，也没有说是否做了体内验证（RNA 免疫沉淀）。在一篇以"FAL1 结合 BMI1"为机制起点的评论里，这个方法的可靠性全靠读者对原始论文的信任，而正文并没有明确指向原始论文的哪一张图。

### 用 PRC1 的产物代替"活性"，却没有在靶启动子上测它

"the level of ubH2AK119, which is a product of histone modification by PRC1 and whose level in promoter regions directly affects gene expression in an epigenetic manner"。这句话有两个问题。第一，"the level of ubH2AK119" 是全局水平还是特定位点水平，未说明；若是全局（如 western blot），它只能说明 PRC1 的总产物量，不能说明靶基因启动子上的状态。第二，"whose level in promoter regions directly affects gene expression" 是一个中性表述，用 "affects" 绕开了方向；而本文的模型要求的是"p21 启动子上 ubH2AK119 升高导致 p21 被抑制"这一具体方向。缺了这一测，机制链在"PRC1 活性升高"与"p21 被抑制"之间只有一个概念连接词。更关键的是，PRC1 的催化活性是否必需，可以用催化失活的 BMI1 突变体做回补来检验；这个实验在文中不存在，于是"FAL1 通过增强 PRC1 酶活抑制 p21"与"FAL1 通过别的途径抑制 p21，而 BMI1 只是搭便车"两种解释无法区分。

### 只测了 BMI1 在启动子上的占位，没测 FAL1 自己

文中的空间证据是："BMI1 protein was found to be associated with the promoter regions of these target genes dependent on the presence of FAL1."。这句话说明 BMI1 的染色质结合需要 FAL1，但仍未回答 FAL1 自己在哪里。若 FAL1 是 scaffold（文中前面介绍 lncRNA 功能时明确列出 "acting as scaffolds or guides"），那么最低限度的证据是 FAL1 也出现在同一批启动子上（RNA ChIP、CHIRP 或 RNA FISH 加 DNA FISH）。没有这一测，"FAL1 把 BMI1 带到 p21 启动子"只是若干可能之一；另一种可能是 FAL1 在核内稳定 BMI1 蛋白池，BMI1 随后按自身亲和力分布到全基因组，p21 只是其中最敏感的一个。两种模型对治疗策略的含义完全不同：前者可以用靶向 FAL1 的寡核苷酸定位干预，后者则不能。

### 共同靶基因的"重叠"没有统计

"Gene expression microarray analysis showed that knocking down FAL1 or BMI1 induced expression changes of a large set of target genes in common, which included genes involved in cell-cycle control and apoptosis such as CDKN1A, FAS, BTG2, TP53I3, FBXW7, and CYFIP2."。"a large set of target genes in common" 是一个需要数字与检验的说法：两个基因敲低后的差异表达列表各有多大、交集有多大、交集是否超过随机期望（超几何检验或置换检验）、差异表达的阈值（倍数与 FDR）是什么。这些在短文里全无。列出的六个基因看起来是"举例"，但举例的方式会制造印象：六个基因全部指向细胞周期与凋亡，而交集里若还有大量与这两类无关的基因，读者是看不到的。

### "衰老"是一个词，不是一组判据

"Knocking down FAL1 in cancer cell lines from different tumor types retarded their proliferation rates and led to cellular senescence."。细胞衰老的判定在领域内有相对固定的组合：SA-β-半乳糖苷酶染色、p16 或 p21 的升高、细胞形态增大扁平、以及增殖标志物（如 EdU 掺入）下降；单凭增殖变慢不能称为衰老，因为增殖变慢也可以是凋亡增加、周期阻滞或毒性。本文后面把 p21 抑制当作 FAL1 致癌的核心，而 p21 升高本身就是 p53 通路的应激反应标志；于是"敲低 FAL1 → p21 升高 → 增殖变慢"这一条链，被同时叙述成"诱导衰老"和"抑制 p21 促癌"两个方向的故事。两个叙述并不矛盾，但需要分别给出判据，短文用"led to cellular senescence"一句把它们合并了。

### 无法核实（需补充材料）

FAL1 与 BMI1 的结合是否直接、是否有反义与无关 RNA 对照；BMI1 半衰期的测定；催化失活 BMI1 的回补实验；p21 启动子上 ubH2AK119 的 ChIP 结果；FAL1 自身在 p21 启动子上的占位；两个敲低实验差异表达列表的大小、阈值与交集显著性；衰老的判据组合；转化实验的灶数与重复数——正文均未提供，本批判无法核实。

DeepSeek
