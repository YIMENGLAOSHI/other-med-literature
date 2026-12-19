# 胰腺 LGR4 缺失减少 β 细胞质量（*Advanced Science*，2025）
证据基础：全文（*Advanced Science*，2025；DOI: 10.1002/advs.202508858）

## 第三遍：报告规范与可复现性

### 同一篇文章里有两份互相矛盾的数据声明

文末 "Data Availability" 写 "The raw data supporting the conclusions of this article will be made available by the authors without undue reservation"，紧接着的 "Data Availability Statement" 又写 "The data that support the findings of this study are available in the maintext and/or Supporting information ... Raw data ... are available from the corresponding authors upon reasonable request"。一份说"无保留地提供"，一份说"合理请求"，两种承诺的法律含义不同。更实际的问题是：本文没有产生需要新登录号的测序数据，所用公共数据只有 GSE107489（db/db 小鼠胰岛）与 GSE164416（人胰岛 RNA-seq），文中未给出任何本地生成的组学数据存放位置。对以图像定量为主的论文，读者最需要的是切片扫描图、TUNEL/Ki67 的计数原始表与胰岛面积测量脚本，这些一项未提供。

### 伦理批号齐全，但受试者信息不足

人体部分写 "Paraffin‐embedded human pancreas tissue sections ... obtained from non‐diabetic and T2DM donors at Shanghai Changzheng Hospital with informed consent of the deceased organ donor's families (Ethical Approval: 2018SL004F)"，并列出北京大学伦理批号 IRB00001052‐25034 与动物批号 BCJB0035。三个批号都给，这一点在同类论文中属于优等。缺的是：供者例数、年龄、性别、BMI、糖尿病病程与用药、取材后固定时间。没有这些，Figure S8 中"T2DM 胰岛 LGR4 较低"无法判断是疾病效应还是组织保存与病程差异。知情同意由"家属"代为给出，是否符合当地遗体/器官捐献法规，文本未作说明。

### ARRIVE 关键条目大面积缺失

动物部分给出了品系、来源（Jackson Laboratory、Helmholtz Zentrum、Stock No. 014647、008122、024968）、周龄（6–8 周）、饲料（10% kcal NCD 或 60% kcal HFD，16 周）、饲养温湿度（22±2 °C，50±15%）。缺的是：随机分组方法、分配隐藏、结局评估盲法、样本量依据、排除标准、Humane endpoint、麻醉与安乐死方式、 cage 密度。对"胰岛面积/β 细胞面积"这类需要人工圈选的终点，是否盲法直接决定测量偏倚的大小，而全文没有一处提到"blind"。

### 图注的 n 与统计写得比正文清楚

Figure 2–6 的图注逐面板给 n 与检验（如 "n = 6 and 5 for Lgr4fl/fl and Lgr4pko"、"Data in (A, I, K) were analyzed by One‐way ANOVA, data in J were analyzed by Two‐way ANOVA"），这在实验类论文中算规范。问题有两处：其一，"n = 1176 and 409 islets"只给胰岛数，不给小鼠数（见第一遍）；其二，均值 ± SEM 与 n = 4 同时出现时，SEM 会显得很小，读者容易把"误差棒短"误读为"个体差异小"。全文没有一处给出散点或个体值。

### 结果标题近乎同义反复

三个连续小节标题分别是 "Deficiency of Islet LGR4 is related with Metabolic Disorders"、"Deficiency of Pancreatic LGR4 Reduces Islet β Cell Mass, Rendering Mice Vulnerable to Glucose Dysfunctions Induced by HFD" 与 "Deficiency of LGR4 decreases islet β cell mass and subsequently disrupts glucose metabolism"。后两个标题在说同一件事，第二个还预设了"导致"（Rendering ... Vulnerable）的因果方向。小节标题本应帮助读者建立证据链（表达→模型建立→表型→机制→人类验证），这里却把结论提前写进标题，削弱了结果的层次。

### 讨论中的自我限定没有进入摘要

讨论承认三件事：Pdx1-Cre 的删除范围可能波及外分泌，"we could not rule out the possibility that there are alterations in the exocrine portions"；早期发育阶段的推断 "More evidence is needed to prove this hypothesis"；血脂表型"反直觉"，可能反映营养不良。这三条限定都合理，却只出现在讨论中段，摘要与结论仍是"LGR4 对 β 细胞质量至关重要"。全文没有独立的 Limitations 小节，读者若只读摘要，会得到比数据更强的结论。

## 版本与同行评审状态

所据文本为 PMC 全文，对应 *Advanced Science* 的期刊版本，含 Abstract、Introduction、Results、Discussion、Data Availability、Conflict of Interest、Author Contributions、Data Availability Statement 与 Experimental Section。文本中没有投稿、修回、接受日期，没有公开的评审意见或作者回复；Wiley 部分期刊提供 transparent peer review，但本文文本内未见相关文件，评审轮次与审稿人身份无法确认。文中未出现预印本声明，也未见更正或撤稿记录，相关状态无法核实。正文多处引文位置显示为空方括号（如 "a few mouse models ... have been reported to alter physiological phenotypes,[ ]"），属全文抽取时上标编号丢失，不宜据此判断原文缺引。DOI 为 10.1002/advs.202508858，与文本一致。

DeepSeek
