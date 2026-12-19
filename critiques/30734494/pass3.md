# Lin28-TNFR2 信号在心脏干细胞激活与分化中的关键作用（*Journal of Cellular and Molecular Medicine*，2019）
证据基础：全文（*Journal of Cellular and Molecular Medicine*，2019；DOI: 10.1111/jcmm.14202，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复核性

### 摘要第一句同时有两处错误

摘要开头写 "Tumour necrotic factor receptor‐2 (TNFR2) has been to be cardiac‐protective and is expressed in cardiac progenitor cells"。第一个问题在术语：TNF 的规范全称是 tumour necrosis factor（肿瘤坏死因子），"necrotic factor" 不是这一细胞因子的名称；而本文研究的正是这个分子，把它在定义句里写错，读者对全文的术语严谨性会立即打折。第二个问题在语法："has been to be" 缺了 "shown" 或 "reported"，句子没有谓语。这两处都在摘要的首句里，属于最不该出错的位置。

### STAT3 被写成 STATA3，出现了不止一次

`RESULTS` 写 "the presence of anti‐TNFR2 antibody (αTNFR2) blocked phosphorylation of Akt and STATA3 (4g)"，讨论中又写 "anti‐TNFR2 antibody blocks activation of Akt and STATA3 during CSC differentiation"、"Bmx binds to the C-terminal 16 aa sequence of TNFR2 to mediate TNFR2‐induced Akt and STATA3‐dependent cell migration"。STAT3 是信号转导与转录激活因子 3，"STATA3" 不是任何已知蛋白。这个拼写错误在正文至少出现三次，而 STAT3 是本文机制链上的关键节点之一，读者在检索或引用时会被误导。

### 图注中的显著性标记被写成了 "Plt;"

本文几乎每一条图注都写 "*Plt;0.05; ***Plt;0.001" 或 "**Plt;0.01"。这是 HTML 实体 "&lt;" 未被正确渲染的结果，"Plt;" 并非任何统计符号。Frontiers 或 Wiley 的排版系统在转换时偶尔会出现这类问题，作者在校样阶段本应发现。对本批判而言，这意味着所据文本在符号层面并不可靠；对读者而言，十余处 "Plt;" 会让图注的可读性明显下降。

### 小标题承诺了 hESC，正文只有 hiPSC

`RESULTS` 的第一个小标题是 "Differentiation of hESCs and iPS cells into CSC and CMs"，而正文只写 "We employed the differentiation protocol from hiPSC into CSC/CMs"，并在 Figure S1 中提到 "hiPSCs, reprogrammed from human dermal fibroblasts"。全文没有出现任何 hESC 的分化数据、图或统计。摘要同样只写 hiPSC。一个小标题承诺了两类细胞、正文只给了一类，读者会以为 hESC 部分被省略在补充材料里，而文中并未指向任何补充图。这类"标题大于内容"的情况在方法学论文里会造成实质误导，因为 hESC 与 hiPSC 在分化效率与表观状态上并不等同。

### 化合物名称不规范

`RESULTS` 与图注反复出现 "Lin28 1632" 与 "a Lin28 inhibitor Lin28 1632"，没有给出化合物的化学名、供应商、货号或选择性数据。在文献中检索 "Lin28 1632" 很难定位到具体分子；若这是一个商品代号，应写出厂商与目录号。同类的还有 "R2‐TNF"（写作 "TNFR2‐specific ligand (R2‐TNF) with a site‐specific mutation (D143F)"，这一处解释得清楚，可以接受）与 "αTNFR2"（未给克隆号）。方法学的可复现性在很大程度上取决于这类标识是否完整。

### 重复次数有三种写法，n 从未给出具体数字

统计一节写 "All figures are representative of at least three experiments unless otherwise noted. All graphs report mean ± SEM values of biological replicates"；Figure 4 图注写 "Experiments were repeated three times"；Figure 4G 图注写 "Data are from three independent experiments"；Figure 1 图注则一个都没有。三种表述指向三种不同的重复结构："至少三次实验的代表图"可以是一次实验的代表图加两次未展示的重复；"重复三次"可能指三次技术重复；"三次独立实验"才是三次生物学重复。全文没有一处写出每组的 n，也没有说明"生物学重复"是三次独立分化还是同一次分化的三孔。

### 数据可得性一节是空的，伦理声明缺失

`Supporting information` 之后有一个 `Data availability` 标题，标题下没有任何内容。全文也没有 Ethics 声明。这一点在本文尤其要紧：hiPSC 由人真皮成纤维细胞重编程而来，其获取涉及供者知情同意与伦理审批；若使用了 hESC（小标题如此承诺），还涉及胚胎捐赠的审批。方法一节对细胞来源只写 "hiPSCs, reprogrammed from human dermal fibroblasts"，没有写哪一株、谁建立、批号与伦理批件。在当前的发表规范下，这是实质性的报告缺项，而不只是格式问题。

### 图注与正文的对应关系

Figure 2 的图注描述了三种阻断剂（TTX 1 μmol/L、Co²⁺ 100 μmol/L、Ba²⁺ 20 μmol/L）的"代表 traces"，但正文只写 "A typical Ca2+(but not K+ or Na+) action potential was observed"，没有给出任何定量参数（静息电位、动作电位时程、上升速率、最大舒张电位），也没有写记录了多少个细胞、来自几次独立分化。Figure 3 的图注列出了 "TNFR2+Ki67+, TNFR2+GATA4+ and GATA4+cTnT+" 三类计数，但正文在讨论时序时只用了前两类，第三类（GATA4⁺cTnT⁺）没有在正文中被解读，读者不知道它为何出现在图里。图与文之间的这种"部分对应"会让读者难以判断哪些数据支持了哪一句结论。

### 值得肯定的报告要素

本文在若干处写得比同类论文清楚：分化方案的关键节点（CHIR99021 两天、IWP2 至第 5 天、第 7 天起每两天换液、第 12 天出现自主收缩、30 天成熟）交代完整；qRT-PCR 的 RNA 用量（1000 ng）、内参（GAPDH）、试剂与仪器型号都给了；裂解液的配方精确到 mmol/L 与 μg/mL，连正钒酸钠、氟化钠、焦磷酸钠三种磷酸酶抑制剂都列了出来，这在方法复现上是加分项；抗体与引物指向 Table S1、S2；作者贡献与利益冲突声明齐全。这些细节说明作者具备写清方法的能力，问题集中在关键参数（浓度、n、伦理）与校对上。

## 版本与同行评审状态

本文文本取自 PMC 正文 HTML，非出版方 PDF 排版版，因此没有页码、没有期刊页眉页脚，无法凭版式判断所见是出版方定稿还是接收后未排版的稿件。正文未交代该刊的同行评审模式（开放评审、单盲或双盲），也未附评审历史或作者回复，评审过程无法核实。文中未见预印本声明、勘误或版本更新说明；考虑到文本中图注普遍出现 "Plt;" 这类实体未渲染的问题，所见版本更接近转换稿而非排版定稿，但这一点无法确证。可以确认的是文章带有摘要、方法、结果、讨论、作者贡献与利益冲突等常规板块，`Data availability` 一节虽有标题但内容为空。

DeepSeek
