# 青蒿琥酯通过 lncRNA TUG1/miR-145-5p/HOXA5 轴调控乳腺癌细胞恶性进展（*PLOS ONE*，2025）
证据基础：全文（*PLOS ONE*，2025；20(8): e0329490；DOI: 10.1371/journal.pone.0329490）

## 第三遍：写作、报告规范与可复现性

### Methods 章节的关键信息在摘要和 Introduction 里才交代

Methods 只列了试剂、仪器名称，没有说明实验设计的关键决策：为什么选 30/120/480 μmol/L 这三个浓度？为什么在 CCK-8 中选 24/48/72 h 三个时间点？为什么 HOXA5 是 TUG1/miR-145-5p 的下游？这些关键决策的逻辑在 Introduction 里有所暗示（引用 RNAInter、引用 HOXA5 与 tamoxifen 的文献），但 Methods 应该独立、完整地呈现实验设计的 rationale。

### 伦理声明的豁免解释

Methods 写"the requirement for ethical approval was waived. The experiment exclusively involved cell line-based research and did not include any animals or human subjects"——这个豁免解释对于纯细胞系研究是合理的。PLOS ONE 接受豁免，但需要作者给出豁免理由，本文做到了。

### 细胞系来源与验证

Methods 写"All cell cultures were purchased from Procell Life Science & Technology Co., Ltd. and had undergone Short Tandem Repeat (STR) identification"——STR 身份验证是 2020 年后生物医学论文的最低可复现性要求，本文报告了这一点。但没有给出具体的 STR 验证报告编号、验证时间或 Procell 的 STR 数据库 accession number，也没有说明细胞系的传代次数（是否早期传代、是否已传代到较高代数可能导致表型漂移）。

### PLOS ONE 的 Peer Review History

PLOS ONE 从 2021 年起公开所有论文的同行评审历史。摘要区有一段 "Peer Review History: PLOS recognizes the benefits of transparency... The editorial history of this article is available here: [DOI link]"——但当前 PDF 中只有 DOI 链接占位符，点击后跳转到的是 https://doi.org/10.1371/journal.pone.0329490 的 editorial history 页面，PDF 本身不包含评审报告全文。我们无法从当前 PDF 中看到审稿人提出了哪些问题、作者如何回复。

### 青蒿琥酯的来源与纯度

青蒿琥酯用的是 GLPBIO Catalog No: GC10889, Batch No: 1, CAS No: 88495-63-0——给出了 catalog number 和 batch number，这点比很多中药论文做得好。但没有报告 HPLC 纯度（通常 GLPBIO 的青蒿琥酯纯度 ≥98%，但应该由作者自己验证），也没有报告 DMSO 溶剂的最终浓度（如果 DMSO 浓度超过 0.1%，会对细胞产生毒性干扰）。

### Western blot 与 qPCR 的细节

Table 1 给出了 qPCR 引物序列（TUG1、miR-145-5p、HOXA5、WNT、β-catenin、Fizz1、Arg-1、GAPDH），但 Western blot 的抗体只给了品牌名称没有货号。对 WB 来说，抗体货号是判断是否可靠的最低信息。Methods 写"Relative quantification was performed using the 2⁻ΔΔCt method"——但没有说用的是哪个内参（GAPDH？β-actin？），Table 1 里引物有 GAPDH，应该是用 GAPDH，但 Methods 里没有明确说。

### 数据可得性

Methods 写"All relevant data are within the paper and its Supporting Information files"，但正文和当前 PDF 中没有看到任何 Supporting Information 文件，也没有给出原始数据的 repository 链接。所有定量数据（CCK-8 原始吸光度值、qPCR 原始 Ct 值、WB 光密度原始值）都没有公开。

### 版本与同行评审状态

本文元数据中无 peer_reviewed 字段记录。所据文本来自 PLOS ONE 出版方 PDF，页眉标注"Yang et al. PLOS ONE 20(8): e0329490"与 DOI 10.1371/journal.pone.0329490，可确认是最终出版版本而非接收稿。PLOS ONE 采用双盲评审，且公开编辑历史——本文的 editorial history 可通过 DOI 链接访问，但当前 PDF 中不包含评审报告全文。接收日期 2024 年 10 月 23 日、接受日期 2025 年 7 月 10 日、出版日期 2025 年 8 月 4 日，从接收到接受长达约 8.5 个月——这在 PLOS ONE 的正常接收周期（通常 3-5 个月）中偏长，可能经历了多轮大修；当前 PDF 中未见勘误、更正或版本更新的痕迹。

DeepSeek
