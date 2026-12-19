# Lin28-TNFR2 信号在心脏干细胞激活与分化中的关键作用（*Journal of Cellular and Molecular Medicine*，2019）
证据基础：全文（*Journal of Cellular and Molecular Medicine*，2019；DOI: 10.1111/jcmm.14202，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 抗体与激动剂各只有一个浓度，且没有剂量—反应

Figure 4 的图注写 "hiPSC‐based cardiac differentiation was performed in the presence of isotype IgG or TNFR2 neutralization antibody (αTNFR2; 100 ng/ml)" 与 "in the presence of Saline or R2‐TNF (100 ng/ml)"。两个工具各用一个浓度，R2‐TNF 的对照是生理盐水而不是热变性蛋白或无关激动剂。抗体的"中和"作用与浓度强相关：低浓度可能只是部分占位，高浓度则可能因交联而激活受体（TNFR2 的抗体在文献中既有拮抗也有激动报道）。单一浓度下看到的"抑制分化"，无法区分"阻断信号"与"部分激动后脱敏"。同理，R2‐TNF 在 100 ng/ml 促分化，不能排除更高或更低浓度下无效甚至抑制。

### 培养体系里没有外源 TNF，"阻断 TNFR2"为何有效没有交代

αTNFR2 显著降低 GATA4 与 cTnT 的表达，说明在未加 TNF 的分化培养基中，TNFR2 处于被激活状态。这个"内源配体"是谁、浓度多少，全文没有测。可能来源是培养基中的血清成分、feeder 细胞或分化细胞自分泌的 TNF，但文中既没有测培养基中的 TNF，也没有用 TNFR1 拮抗剂作对照来确认效应确实经由 TNFR2 而非 TNFR1。这一点关系到整条逻辑链的起点：如果 αTNFR2 的效应来自抗体与受体结合后的空间位阻或受体内化，而不是"阻断配体"，那么"TNFR2 信号被激活"这一表述就缺乏直接证据。文中也没有测 TNFR2 下游的 NF-κB 或 Akt 在 αTNFR2 处理后的即时变化（只在 Figure 4G 给了 Akt/STAT3 磷酸化的 WB），时间分辨率不足以区分"阻断"与"下调受体"。

### 荧光素酶实验在异源细胞系里做，物种与质粒来源未说明

`RESULTS` 写 "Co‐expression of Lin28 increased activity of the Luc‐Tnfr2‐3'UTR reporter gene in H9C2 cardiomyoblast cells"。H9C2 是大鼠心肌成肌细胞系，而全文其余部分用的是人 iPSC 体系。"Tnfr2" 的 3'UTR 是大鼠的还是人的、Lin28 表达质粒是人源还是鼠源，文中都没有写；用大写 Tnfr2（小鼠/大鼠基因命名惯例）而不是 TNFRSF1B（人类基因命名），暗示用的是啮齿类序列。跨物种验证一个"保守基序"在原则上可行，但它必须明确写出物种，并说明所用人源与鼠源序列的同源性，否则读者无法判断这一结果能否外推到人 iPSC 体系。此外，报告基因只做了"删除任一结合位点即丧失 Lin28 效应"（"a deletion at any one of three conserved sites diminished the effect of Lin28"），三个位点各自必要这一结论相当强，却没有剂量—反应、没有单位点突变与双位点突变的系统比较。

### RIP 缺少对照区与归一化说明

`RESULTS` 写 "we further assessed the ability of Lin28 binds to the Tnfr2 3'‐UTR during CSC differentiation by an RNA‐binding protein immunoprecipitation (RIP) assay. ... An isotype IgG control was used as a control for anti‐Lin28"。RIP 的标准对照至少包括三类：IgG（有）、不含该基序的无关转录本（无）、以及 input 归一化（未提）。方法一节完全没有 RIP 的操作细节：抗体用量、裂解液、RNase 抑制剂、免疫沉淀后 RNA 的提取与检测引物。Table S1 列的是 qPCR 引物（NKX2.5、GATA4、TNFR2 等），没有列出 RIP 用的 3'UTR 引物。因此 Figure 5D 那条"第 3 天强、第 7 天弱"的结合曲线，无法被独立复核。更重要的是，RIP 只证明了"Lin28 与含该 3'UTR 的转录本结合"，没有用突变 3'UTR 的细胞做 RIP，因此无法区分"序列特异结合"与"Lin28 作为 RNA 结合蛋白与大量 mRNA 的非特异结合"。

### 分化群体未纯化，"TNFR2 先于 CSC 标志"是群体层面的时序

Figure 3 的时序结论是"TNFR2⁺ 细胞在第 3 天达峰，早于 TNFR2⁺GATA4⁺ 与 TNFR2⁺NKX2.5⁺ 细胞的出现"。这是在未分选的全培养物上做的免疫染色计数。TNFR2⁺ 细胞在第 3 天多，可能因为它们本来就是另一群细胞（例如残留的多能细胞或非心肌谱系），而不是"同一群细胞先表达 TNFR2 再表达 GATA4"。要证明时序，需要分选 TNFR2⁺ 细胞后单独培养、或用谱系追踪（如 TNFR2-CreERT2 报告系统）。文中没有分选，也没有追踪。同期数据还显示分化并不纯："more than 80% CSC/CMs expressed the cardiac‐specific myofilament cTnT, and among these cells 50% expressed NKX2.5 and 30% cells expressed Ki67"，即 cTnT⁺NKX2.5⁺ 双阳性约四成，其余六成是不表达 NKX2.5 的 cTnT⁺ 细胞或其他细胞。在这样的混合体系里谈"某群细胞的时序"，误差空间很大。

### 电生理的解读与"成熟心肌细胞"相反

`RESULTS` 写 "A typical Ca2+(but not K+ or Na+) action potential was observed in hiPS‐derived CMs (Figure 2A–D). These data suggest that differentiated CMs not only express correct cellular markers but also exhibit functional properties of mature CMs."。用 TTX（1 μmol/L）、Co²⁺（100 μmol/L）、Ba²⁺（20 μmol/L）分别阻断钠、钙、钾通道，得到"对 TTX 不敏感、对钙通道阻断剂敏感"的动作电位。这种以钙内流为上升支、钠通道不参与的动作电位，是起搏样（nodal-like）或未成熟心肌细胞的特征，而不是成熟心室肌细胞的特征——成熟心室肌的动作电位上升支由钠电流主导，对 TTX 敏感。作者用这组数据论证"功能上成熟"，方向正好相反。文中也没有给出动作电位时程、最大舒张电位、上升速率等定量参数，只有"代表 traces"。

### 统计与重复次数

统计一节写 "All figures are representative of at least three experiments unless otherwise noted. All graphs report mean ± SEM values of biological replicates"，个别图注写 "Experiments were repeated three times"、"Data are from three independent experiments"。问题有三：其一，"representative of at least three experiments" 与"三次独立实验"不是同一件事，前者可以是一次实验的代表图加两次重复；其二，每图的 n 从未写具体数字；其三，多个指标（TNFR2⁺、TNFR2⁺Ki67⁺、GATA4⁺、cTnT⁺、Akt、STAT3）共用同一批样本，未作多重比较校正。以 n=3 支撑"αTNFR2 使 cTnT 下降、R2‐TNF 使其上升"这样的双向变化，效应量必须很大才稳定，而文中只给 P 值分级，没有效应量。

### 无法核实（需补充材料）

分化培养基中内源 TNF 的浓度；αTNFR2 的克隆号、亚型与是否具有激动活性；R2‐TNF 的对照蛋白；荧光素酶实验所用 3'UTR 与 Lin28 的物种来源；三个 Lin28 结合位点各自的突变体数据；RIP 的抗体用量、input 归一化、阴性区引物与 RNase 对照；Lin28 抑制剂 "Lin28 1632" 的全名、选择性数据与对照；是否有 TNFR2 过表达挽救 Lin28 抑制的实验；动作电位的定量参数与细胞数；每组 n；多重比较校正；hiPSC/ hESC 的伦理审批与知情同意；Table S1、S2 的具体内容；`Data availability` 一节（正文中该标题下无内容）。

DeepSeek
