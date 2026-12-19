# 抗 HER2 scFv-CCL19-IL7 重组蛋白抑制胃癌体内生长（*Scientific Reports*，2022）
证据基础：全文（*Scientific Reports*，2022；DOI: 10.1038/s41598-022-14336-1）

## 第三遍：写作、报告规范与可复现性

### Methods 部分的关键实验参数大量缺失

全文 Methods 里有至少 10 个关键参数未报告：① 动物每组 n 值（xenograft model）；② 细胞毒性实验的独立生物重复数；③ HCI fusion protein 的表达水平（mg/L）和纯化效率；④ 给药途径（tail vein？IP？intratumoral？）；⑤ HCI fusion protein 的体内半衰期和 dose-response；⑥ 肿瘤浸润免疫细胞的具体分型方法（IHC primary antibody clone 和 dilution）；⑦ PBMC donor 数量和 HLA 配型；⑧ CCK-8 的读板时间点；⑨ ELISA（IL-2 和 IFN-gamma）的样本量和标准品信息；⑩ Flow cytometry 的具体 gating strategy（CD3/CD19/CD56 gates 是如何设定的？isotype control 的使用？）。这些参数的缺失使得任何试图独立复现该实验的实验室都需要猜测大量条件。

### Western blot 和 SDS-PAGE 图像的质量

Figure 2 的 Western blot（anti-His tag 检测 HCI fusion protein）和 SDS-PAGE 图像缺少：① molecular weight ladder；② 标注 HCI fusion protein 的预期分子量（scFv-CCL19-IL7 应为 ~61 kDa）；③ β-actin 作为 loading control（文中方法学写了 anti-β-actin 但图中只有 anti-His 的条带）；④ 对比 HEK-293T empty vector control（验证 His-tag 特异性）。这种图注的缺失使得读者无法判断 HCI fusion protein 是否真的表达成功、分子量是否正确。

### 伦理声明和数据可得性

Methods 开头写"All methods were carried out in accordance with relevant guidelines and regulations and all experimental protocols were approved by a Hebei Medical University"，重复了两次"All animal experiments were conducted under the approval of the Hebei Medical University Animal Care and Use Committee"——但没有给出具体的伦理批准号。Human blood donors 部分写"Informed consent was obtained from all donors"但同样没有伦理批号。全文没有 Data Availability Statement——所有 raw data（肿瘤生长曲线的 individual data points、流式细胞术的 FCS files、Western blot 原始图像）都没有公开承诺。

### 术语和命名的一致性

论文标题里用"HCI fusion protein"而 Methods 里大部分写"HIC fusion protein"（"HIC-fusion protein"、"HIC Fusion Protein group"）——HCI vs HIC 是两个不同的三字母缩写，前者是 anti-HER2 scFv-C-C-L-19-I-L-7（按顺序首字母），后者是 H-I-L-7-I-C-C-L-19（作者自己前后不一致）。这种命名混乱在正式发表的论文里不能出现，会让读者困惑"是不是两种不同的蛋白"。

### 无法核实（需补充材料）

动物实验的伦理批准号（同时给出动物和 human donor 两个）；全部实验的独立生物重复数和 n 值；Western blot 的 molecular weight ladder、loading control 和 empty vector control；HCI fusion protein 的表达水平、纯化效率和分子量验证；所有流式细胞术、ELISA、IHC 的具体抗体 clone、dilution 和 gating 参数；给药途径、体内半衰期和 dose-response 数据；全部原始数据的存放位置——这些决定独立复现能否实现的关键信息，正文均未提供，本批判无法核实。

## 版本与同行评审状态

本文元数据中未记录 peer_reviewed 字段。所据文本为出版方 PDF 抽取（含期刊排版页眉 "Scientific Reports (2022) 12:10461" 和 Received / Accepted 时间戳未在页眉明确显示但可从 Scientific Reports 的 online record 推断），可确认是最终出版版本。Scientific Reports 期刊的同行评审类型为开放评审（Open Peer Review），但正文中未明确声明。全文未提及预印本、勘误、更正或后续版本更新信息。

DeepSeek
