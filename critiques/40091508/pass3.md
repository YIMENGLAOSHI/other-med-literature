# IL-33 诱导的 TREM2⁺ 巨噬细胞经 CREG1-IGF2R 轴促进强直性脊柱炎的病理性新骨形成（*Advanced Science*，2025）
证据基础：全文（*Advanced Science*，2025；DOI: 10.1002/advs.202500952，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 图注里残留了中文，还写错了病毒名

`Figure 5` 的图注写"RT‐qPCR analysis and immunoblot analysis of the level of Runx2, Osx of LDPCs with 抑制剂 and treatment with CREG1."——"抑制剂"三个汉字直接留在了英文图注里，而同组的其他面板写的是"with MK2206"，读者无法确定这一组用的究竟是 MK2206 还是别的抑制剂。`Figure 4` 的图注写"administration of shCtrl or shILcreg1 for 4 weeks"，把 shCreg1 写成 shILcreg1，与前文的 shCreg1、shCREG1 三种写法并存。`Figure 6M` 的图注写"Quantitative analysis of TREM2+ macrophage cells in (J)"，而该定量对应的是 `Figure 6L` 的流式结果，J 是 BMDM 的流式图。这三处都出现在核心机制图上，会直接影响读者对"哪一张图对应哪一个实验"的判断。

### 单细胞质控那句话把保留与剔除写反了

单细胞分析一节的原句是"Cells for downstream processing and filtered out low‐quality cells and cell doublets were selected that had 1) a low number (<1000) of unique detected genes, and 2) a high mitochondrial content (10%) determined by the ratio of reads mapping to the mitochondria"。这句话的主语与谓语互相矛盾：题目是"filtered out low‐quality cells"，却用"were selected that had ... low number ... high mitochondrial content"来描述。读者如果照字面执行，会保留最差的细胞。同一节还把"normalized to 10000 transcripts"作为归一化描述（常规做法是按 counts 归一），并写"Merge, normalize data, and scale data were used in the Seurat package"，缺少版本号与关键参数。对一篇以单细胞注释为起点的论文，这段文字是无法复现的。

### 方法节缺少动物实验的基本报告项

`Mouse Strains and Model` 一节给了品系来源、周龄、性别与给药方案（"clodronate (200 µl i.v. every 2–3 days), AS1517499 (10 mg kg−1 i.p. daily), shIL‐33 and shCREG1 (100 µl i.v. twice a week)"），这些是可复现性的加分项。但全文没有声明遵循 ARRIVE，没有说明动物如何分配到各组、是否随机、行为与组织学判读是否设盲，也没有给出伦理批号（只写"The Institutional of Ethics Committee (IEC) for Clinical Research and Animal Trials of the First Affiliated Hospital of Sun Yat‐sen University approved all animal experiments"）。人的部分同样只写"Study procedures were followed in accordance with protocols approved by The Medical Ethics Committee of the First Affiliated Hospital of Sun Yat‐sen University"，没有批号；"Assent was obtained from patients"一句用词也不准确——assent 通常指未成年人的赞同，成年受试者应为 informed consent。

### 两套 CAIA 模型并存，读者不知道哪张图用哪一套

方法写了两套模型：DBA/1 小鼠用"Arthrogen‐CIA monoclonal antibody cocktail (1.5 mg/20 g)"，C57BL/6J 的 WT 与 Trem2-KO 用"4mg/20 g"。图注里从不注明某一面板来自哪一套模型，而两套模型的抗体剂量相差约 2.7 倍，关节炎严重度与新骨量都不同。`Figure 1` 到 `Figure 4` 的许多面板（如 `Figure 1N–P` 的氯膦酸实验、`Figure 3C–G` 的 Trem2-KO 实验）究竟在 DBA/1 还是 C57BL/6J 上完成，正文没有交代。这一项直接影响"巨噬细胞清除"与"Trem2 敲除"两个结论能否互相比照。

### 数据可得性只有一句"按要求提供"

`Data Availability Statement` 全文为"The data that support the findings of this study are available from the corresponding author upon reasonable request."。本文的核心数据是自产的 scRNA-seq（CAIA 与对照的附着点组织）与三批 bulk RNA-seq（AS 患者韧带、CREG1 刺激的 LDPC、IL-33 刺激的 BMDM），这些数据完全可以去标识后存入 GEO 或 OMIX，并给出登录号；文中却连一个编号都没有。相比之下，作者在方法里把抗体货号、稀释比（如"rabbit anti‐human CD68 (1:100, 76437T, CST)"）、shRNA 靶序列（"shIl33: CCATAAGAAAGGAGACTAGTT"）与 qPCR 引物都写得很细，可见并非不重视细节，而是数据共享这一环被省略了。全文也没有资助声明与致谢，正文从 `Author Contributions` 直接进入 `Supporting information`，对一项使用临床标本与多种基因编辑小鼠的研究，这一缺失会让人无法判断资助方是否参与设计。

### 数字精度与图示之间的落差

`TREM2+ Macrophages are the Predominant Subset` 一节写"flow cytometry data demonstrated a significant increase in the proportion of TREM2+ macrophages, from 1.50 ± 2.07% on Day 0 to 58.75 ± 7.35% on Day 15"。Day 0 的标准差（2.07）大于均值（1.50），说明该组数据严重偏态或存在负值区间，此时用 mean ± SD 与 t 检验都不合适，应改用中位数与四分位距或非参数检验。`Figure 2B` 的 58.96% 与流式的 58.75% 两个数字十分接近，容易被读成互相验证，但前者来自 scRNA-seq 的细胞比例、后者来自流式，两者的分母与抽样框完全不同。`Figure 1C` 说巨噬细胞"exhibiting the most pronounced deviation from the control group"，却没有给出偏离度的量化指标（如细胞比例差、富集分数）。

### 摘要与图注对"巨噬细胞来源"的表述强度不同

摘要写"TREM2+ macrophages promoted osteogenic differentiation of ligament‐derived progenitor cells (LDPCs) by secreting CREG1"，把分泌主体写得很确定；正文对应处则是"TREM2+ macrophages promote pathological new bone formation by secreted CREG1"，依据是 `Figure 4M–O` 的重组 CREG1 处理与 `Figure 4P–R` 的全身 shCreg1。重组蛋白实验证明的是"CREG1 能促骨"，全身敲低证明的是"CREG1 参与"，两者都不涉及"由谁分泌"。`Figure 4I–L` 的双重免疫荧光显示 CREG1 与 TREM2 共定位，这是唯一支持"巨噬细胞是来源"的证据，而共定位只能说明同一区域内两种蛋白同时存在，不能排除 CREG1 被邻近细胞分泌后吸附在巨噬细胞表面。图注对这几张图的定量只写"quantitative analysis"，没有给共定位系数或阳性细胞比例，读者无法判断共定位的强度。

## 版本与同行评审状态

本文文本取自 PMC 正文 HTML，没有页码、没有期刊页眉页脚，无法从版式判断它是出版方定稿还是接收稿。正文没有 `Peer review` 小节，只有 `Conflict of Interest`、`Author Contributions`、`Supporting information` 与 `Data Availability Statement`，因此期刊采用开放评审、单盲还是双盲，文本中没有任何交代。正文未见预印本、勘误或版本更新声明，`Conflict of Interest` 写"The authors declare no conflict of interest."。元数据没有 peer_reviewed 记录；`Data Availability Statement` 仅承诺"upon reasonable request"，既无数据登录号也无评审文件，故评审细节与原始数据可得性均无法核实。

DeepSeek
