# 抗疟药与缓激肽被鉴定为恶性疟原虫膜蛋白 PfSR10 的配体（*iScience*，2025）
证据基础：全文（*iScience*，2025；DOI: 10.1016/j.isci.2025.113807）

## 第三遍：写作、报告规范与可复现性

### STAR Methods 齐全，但"数据可得性"一栏实际上什么也没给

该刊要求 STAR★Methods 的四个标准小节，本文的 Key resources table 逐项列出抗体、试剂、细胞系、虫株（3D7，BEI Resources MRA-102）、软件与 RRID，规范程度高于平均水平。问题出在 Deposited data 一行："Cryo-EM map of PfSR10-Gi-scFv16 complex — This paper — N/A"，即作者自认有一份冷冻电镜图却未给 EMDB 编号；Data and code availability 只写"All data supporting the findings of this study are available within the paper and its supplemental information"，外加"available from the lead contact upon request"。对一篇包含质谱互作组（82 与 243 个蛋白）、三十余个突变体的剂量—效应曲线、以及电镜数据的论文，这意味着第三方无法复核任何原始数值。

### 基金编号在文本中缺失

Acknowledgments 的句式是"supported by ( to J.-P.S., to X.Y., and to H.L.); grant ( to J.-P.S. and to X.Y.)"——括号内的编号全部为空，只留下受资助人。这可能是 PDF/HTML 抽取时编号被剥离，也可能是排版遗漏；无论哪种，读者无法据此核对资助来源与利益关系。考虑到通讯作者同时承担多项国家级项目，编号缺失是报告层面的实质缺口，不能以抽取问题一笔带过。

### 图注承担了过多方法学信息

每个面板的图注都写"mean ± SEM from three independent experiments (n = 3)"，但处理浓度、处理时长、细胞系、统计检验却分散在正文与图注之间：Fig. 2A–2C 的 10 μM 初筛剂量只出现在图注，Fig. 2H、2I 的"10 μM DHA"与 t 检验说明只出现在图注，正文 Results 反而没有。读者若只读正文，无法知道筛选用的是单浓度还是浓度梯度。这种"方法藏在图注"的写法在该刊常见，但本文的面板密度（单图十余个面板）使问题被放大。

### 命名与缩写前后不统一

受体名在文中交替写作 PfSR10、SR10、PfSR10-Δ375；G 蛋白写作"Gi1""Gq""GqiN"三种；"PIP-TT"（哌喹四磷酸四水合物）与"PQ"（伯氨喹）在同一段里既用缩写也用全称。对结构类论文，缩写不统一会直接影响读者判断"哪一个构建体用于哪一组实验"——而本文的关键构建恰恰有三个版本（全长、Δ375、带 BRIL 的结晶用版本）。

### 伦理与样本来源写得简短但可核

人体血样来自山东大学齐鲁医院，全文实验经山东大学伦理委员会批准（ECSBMSSDU2024-1-006），这一段是明确可核的。缺的是：血样来自健康供者还是患者、是否取得知情同意、供者数量与采集量。对仅用血清与红细胞裂解液做互作组的研究，这些信息决定了"82 与 243 个候选蛋白"是否来自单一个体。

### 报告规范：领域惯例执行得尚可，量化不足

结构—药理类论文没有 CONSORT/STROBE 可套，通行做法是给出构建体清单、表达与纯化流程、以及每个功能实验的 n 与检验。本文前两项做得好，第三项只到"n = 3 + 检验名"；EC50 给的是均值 ± SEM，未给 95% 置信区间，也未说明曲线拟合模型（四参数 Logistics？固定斜率？）。Limitations 一节写得诚实，明确列出两点：无高分辨结构、无虫体敲除验证——这一点值得肯定。

## 版本与同行评审状态

所据文本为 PMC 全文 HTML，对应 *iScience* 的期刊版本，含 Summary、Introduction、Results、Discussion、Limitations of the study、Acknowledgments、Author contributions、Method details、References 各节。文本中未见 peer review 栏目、审稿人致谢或评审文件链接，因此该刊是否公开评审记录、评审轮次与审稿人身份均无法核实；亦未见预印本声明、更正或撤稿记录，这些状态无法从本文本确认。文中引用的 Table 1（电镜数据收集与处理参数）在本文本中只有正文提及，表格本体未随文本出现，相关分辨率和颗粒数无法核实。期刊分区与影响因子不在批判范围，无法核实。

DeepSeek
