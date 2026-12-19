# U1 反义吗啉代寡核苷酸（AMO）破坏 U1 snRNP 结构并促进前体 mRNA 内含子区 PCPA 修饰（*The Journal of biological chemistry*，2023）
证据基础：全文（*The Journal of biological chemistry*，2023；DOI: 10.1016/j.jbc.2023.104854，PMC 正文 HTML）

## 第一遍：证据强度与统计交代

### 全文没有统计方法一节，核心结论全靠"看图"

这篇论文的主线判断是"信号升高"与"信号降低"：Fig. 2D 写 "a sharp increase in RNAPII Ser2P signal, together with an apparent increase in RNAPII signal... was observed between the TSS and intronic PAS"，Fig. 3D 写 "CPSF160 showed the most striking change, and it appeared that U1 AMO activated CPSF160 association with genomic regions of both intronic PCPAed and remaining actively transcribed genes"。这些判断的对象是 metagene 曲线，而曲线是两次重复取平均后的轮廓。全文没有任何一处给出曲线间的差值、置信区间或检验结果，也没有把"升高"量化成倍数。读者能看到的只有一个视觉印象：某条线在某段区间比另一条高。对一个以"转录延伸被扰乱"为核心的机制研究，这意味着最重要的定量结论只有图形证据，没有数值证据。文中唯一明确出现统计检验的地方是 Fig. 2B 的图注："Student's t test was performed to examine the significance of the difference. ∗p < 0.05; ns, nonsignificant change."，仅此一处。

### 两次生物学重复，没有任何一致性指标

三套高通量数据都只做了两次重复：ChIP-Seq "two biological replicates for each sample"、iCLIP-Seq "two biological replicates for each sample"、3′-Seq 未说明重复数。两次重复无法计算组内方差，也无法做 IDR 或重复间相关系数，而文中确实没有报告任何一项：没有重复间的散点相关系数，没有 peak 的重叠率，没有说两次重复是否各自单独分析后取交集，还是直接合并。ENCODE 流程被引用为依据（"all ChIP-Seq data processing and analysis were performed according to the ENCODE ChIP-Seq pipeline"），而 ENCODE 对 ChIP-seq 的标准要求恰恰包含 IDR 与重复一致性评估。以两次重复加平均轮廓的方式呈现，读者无法判断曲线上的差异是两个样本都有的，还是一次重复的波动被平均后留下的形状。

### 把处理后的结果用来分组，再比较处理效应

分组方式是本文推理的骨架：先用处理组的 3′-seq 定义"内含子 PCPA 基因"与"非 PCPA 基因"，再比较这两组在处理前后的 ChIP-seq 变化。定义句为 "we found that the usage of 21,248 intronic PASs distributed among 5937 genes was significantly elevated upon U1 AMO treatment (Log2 [fold change] >1; p < 0.05) (Table S2)"。这里有两层问题。第一层是阈值：以 log2 倍数大于 1、p 小于 0.05 划线，既没有 FDR 校正，也没有说明 3′-seq 的重复数与检验方法，在两万余个 PAS 上做筛选，假阳性比例无法估计。第二层是结构性的：5937 个"响应基因"是按处理后的应答幅度挑出来的，随后再用这些基因去展示"处理在基因体内造成更强的信号变化"，属于按应答分层（responder stratification）。按应答分组会系统性放大组间差异，因为被分到"响应组"的基因本身就包含了测量噪声中偏高的那部分。要避免这一点，分组应基于独立数据（例如未经处理的细胞中内含子 PAS 的基线强度、基因长度、PAS 密度），而不是基于同一处理的效果。

### 抗体只写"购自 Abcam 或 Santa Cruz"

方法节对最关键的一类试剂是这样交代的："ChIP-Seq libraries were prepared using the ChIP-IT Express Enzymatic Shearing (Active Motif) and ChIP-Seq library preparation (Vazyme) kits. Primary antibodies were purchased from Abcam or Santa Cruz Biotechnology."。本文 ChIP-seq 涉及 Ser2P、Ser5P、CPSF160、WDR33、CPSF30、CPSF100、FIP1、CSTF77、PCF11 至少九种抗体，一种都没有给货号，只给了两家供应商。Western blotting 一节写得更直接："Other primary antibodies were purchased from Abcam or Santa Cruz Biotechnology (catalog number available on request)."。相比之下，iCLIP 一节反而给全了货号（"WDR33 [A301–152A] and CstF64 [A301–092A]"）。同一篇文章里，最依赖抗体特异性的部分（区分 Ser2P 与 Ser5P、区分 CPSF 各亚基）交代得最含糊，这是"无法复现"的典型形态：读者即便拿到 GSE192943 的原始数据，也无法知道这些峰是用哪一个克隆、哪一批号做出来的。

### 免疫荧光定量把 20 个细胞当成 20 个独立观测

Fig. 2B 的图注写 "Graphs show the percentages of exported efficiencies (cytoplasm/total immunostaining signal) quantified using ImageJ software. The results are from 20 different randomly selected cells from three independent microscope images. Data are shown as mean ± SEM. Student's t test was performed to examine the significance of the difference."。20 个细胞来自 3 张图像，也就是说每张图像贡献若干个细胞，同一张图像里的细胞共享同一次固定、同一次染色、同一批抗体与同一个激光功率，彼此并不独立。以细胞为单位的 t 检验会把 n 从 3 抬到 20，标准误随之缩小。此外，文中没有说明挑选细胞与勾画核质边界的人是否对分组知情；"randomly selected" 只说明随机，不说明盲法。

### 体外实验与报告基因的重复次数一句未提

方法节对三类实验的描述都没有提到重复："In vitro cleavage/polyadenylation and in vitro cleavage assays were performed using P32-radiolabeled RNA sequences and HeLa NEs following the standard protocol as described elsewhere"；"Luciferase activity was measured using Promega Dual-Luciferase Reporter kit and Berthold Sirius detection system"；"Gel shift assays were performed following the reported protocol"。图注里也没有补：Fig. 3A 只写 "Three repeats of MS2 sequences were added to the 5′ end of the PAS RNA to facilitate the process of protein purification"，说的是 RNA 上的 MS2 重复，不是实验重复。Fig. S5D 的荧光素酶报告实验是"突变 CPSF/CstF 结合位点后 PCPA 减少"这一结论的唯一定量支撑，全文却没有任何一处给出它的重复次数与误差。对体外剪切/加尾这类批间变异很大的放射性实验，缺重复说明等于把"可重复"留给读者去猜。

### 无法核实（需补充材料）

3′-seq 的重复数与差异检验方法；"21,248 个内含子 PAS"的 FDR 与效应量分布；ChIP-seq 与 iCLIP-seq 两次重复之间的一致性（相关系数、IDR、峰重叠率）；metagene 曲线差异的量化结果；九种 ChIP-seq 抗体的货号与批号；免疫荧光定量的盲法安排；Table S1–S4 的具体内容——正文与方法节均未提供上述内容，本批判无法核实。

DeepSeek
