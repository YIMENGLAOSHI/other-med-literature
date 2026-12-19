# WDR45 经与 Caprin-1 相分离调控应激颗粒解聚（*Nature Communications*，2025）
证据基础：全文（*Nature Communications*，2025；DOI: 10.1038/s41467-025-60583-x）

## 第三遍：写作、报告规范与可复现性

### 抗体表里两个不同蛋白共用一个货号

Methods 的 Western blot 清单写 "WDR45 (Proteintech, 19194-1-AP, dilution: 1:1000), GAPDH (Proteintech, 19194-1-AP, dilution: 1:10000)"——WDR45 与 GAPDH 被标为同一货号。二者不可能共用同一支抗体，这是货号或名称的录入错误。问题不止于笔误：全文以 WDR45 的蛋白水平（包括患者突变蛋白是否表达）作为关键读数，而内参与目标蛋白共用货号会让读者无法确认哪一条带对应哪一个抗体，也就无法核对任何一张 WDR45 印迹的内参归一化。同一段落还有 "Santa Cru" 的拼写错误，以及 Caprin-1、G3BP1 各列两支不同克隆却未说明哪张图用哪一支。

### 图注内部自指

Fig. 6b 的图注写 "Statistical results of cells with SGs under different treatments as represented in (b)"，而它本身就是 b 面板，应为 (a)。同一图注组里 "Data were performed with three biological repeats" 与 "two-way ANOVA" 并列，却不说是哪一因素、几个水平。Fig. 6d 写 "n = 3 independent experiment"（单数）。这些是可以一眼改掉的小错，但它们在唯一一处直接来自患者的定量图旁边出现，会削弱该图的权威感。Fig. 5g 是一张"WDR45 及各突变体与 SG 定位关系"的汇总图，属于定性归纳，正文却把它当作结论表使用。

### 数据与材料的公开程度

做得好的是：质谱数据存入 ProteomeXchange（PXD062911），患者 iPSC 系登记于 hpscreg（CIPi005-A），Source Data 覆盖主要量化图，所有印迹的未裁剪扫描件随 Source Data 提供，并附 Nature Portfolio Reporting Summary。做得不够的是：SIM 重建参数只写"Airy-SIM 软件，预处理 Dark 或后处理 MRA/MLE"，未说明每张图用哪一模式；Fiji 手工勾画的颗粒阈值与 ROI 规则未给；成相实验的蛋白浓度、盐浓度梯度原始值只在 Supplementary Fig. 7a、b；质谱的差异分析脚本与分析参数未提供。

### 伦理与知情同意在文本中缺席

本研究使用了 BPAN 患者来源的 iPSC 系（c.827+1G > A）。在本文本中检索不到伦理审批、机构审查委员会编号或知情同意的任何表述：没有 "ethic"、没有 "approval"、没有 "informed consent"，也没有"该系由某机构在经批准的研究方案下建立"之类的转述。细胞系已在 hpscreg 登记，说明来源可追溯，但期刊层面的伦理声明缺失是硬性报告项。对人源诱导多能干细胞的再分发与使用，缺少审批信息也影响他人二次使用的合规判断。

### 资助与利益冲突

利益冲突声明为 "The authors declare no competing interests"。资助信息同样在本文本中检索不到（无 Funding、无 Acknowledgements、无基金编号），因此只能列为无法核实，不能判定为未申报。考虑到研究横跨蛋白组、结构域截短体、患者细胞系与成像，资助来源本应是可核对的一节。

## 版本与同行评审状态

本文本取自 PMC 全文 HTML，对应 *Nature Communications* 的出版版本（DOI: 10.1038/s41467-025-60583-x），非预印本排版；文末只有 Publisher's note，没有 Peer review 段落，因此评审是否公开、几轮、审稿人是谁，均无法从本文本核实。是否存在更正或版本更新无法核实；期刊分区与影响因子不属于本文本信息，一律无法核实。另需说明，本文的年份依 DOI 中的 2025 编号标注，本文本未给出独立的出版日期字段。

DeepSeek
