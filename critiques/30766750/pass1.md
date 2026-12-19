# Flotillin1 经 TGF-β 信号通路促进人小细胞肺癌上皮—间质转化（*Cancer Biology & Medicine*，2018）
证据基础：**非全文批判（仅摘要+元数据）**（DOI: 10.20892/j.issn.2095-3941.2018.0053）

## 第一遍：研究方法与统计

### 摘要通篇没有一个样本量
这是最基础的一处缺口。摘要所述的临床部分只有 "Flot1 expression level in the tissue of SCLC and other tissue of lung disease was detected using immunohistochemical staining"，小细胞肺癌组织多少例、对照的"其他肺病组织"多少例、包含哪些病种、是否癌旁正常肺，一个数字也没有。细胞实验部分只在动物那一段出现了一个细胞系名 NCI-H446，其余实验用的什么细胞、几株、几次重复同样缺失；裸鼠实验的只数、分组、观察天数也未交代。没有 n，任何"高表达""相关"的判断都无法评估其稳定性。

### 生存与分期的关联没有任何统计量
摘要写 "its expression correlates strongly with clinical stage, distant metastasis, and poor survival"，使用的是 "correlates strongly" 这一无量化标准的措辞，却没有给相关系数、风险比、置信区间、P 值、随访时长与事件数，也没有说明用的是 Kaplan-Meier 还是 Cox、单因素还是多因素。小细胞肺癌的分期与远处转移本身就高度共线，若不校正分期，"与生存相关"很可能只是"与分期相关"的转述。摘要没有提供任何可核算的数字。

### 通路结论来自表达谱富集，而不是通路阻断
标题承诺 "via TGF-β signaling pathway"。摘要给出的支撑是两句：一是 "Gene expression profile analysis demonstrated that Flot1-regulated genes frequently mapped to the AKT and TGF-β-Smad2/3 pathways"，二是 Western blot 检测了 "TGF-β-Smad2/3, and p-AKT"。前者是富集分析，只能说明差异基因在注释上集中于某些通路；后者只是蛋白水平变化。全文摘要没有出现任何通路抑制剂、siRNA 敲低 Smad2/3、或组成性激活/显性负性构建体的字样，因此"经由该通路"仍是推断而非干预验证。更值得注意的是，富集结果同时指向 AKT 与 TGF-β 两条通路，结论只保留了 TGF-β，另一条被静默丢弃。

### 把 cyclinD1 列进"EMT 标志物"是概念错误
摘要原句为 "epithelial-mesenchymal transition (EMT) marker E-cadherin, vimentin, cyclinD1, TGF-β-Smad2/3, and p-AKT"，把一个细胞周期蛋白与两个通路蛋白一起称作 EMT 标志物。E-cadherin 与 vimentin 是公认的上皮/间质标志，cyclinD1 反映的是增殖，TGF-β-Smad2/3 与 p-AKT 是信号分子。这五者被并称为"EMT 标志"，说明指标选择没有围绕 EMT 的定义展开；真正能支撑 EMT 的转录因子（Snail、Slug、ZEB1、Twist）与形态学证据在摘要中均未出现。

### 体内实验承担了它承担不了的"转移"结论
摘要写 "xenograft tumor in nude mice was used to evaluate the growth and metastasis of NCI-H446 cells in vivo"，并称敲低 Flot1 后 "reversed EMT phenotype in vitro and in vivo"。裸鼠皮下异种移植的远处转移率在多数实体瘤细胞系中极低，小细胞肺癌细胞系尤其如此；摘要没有说明接种部位（皮下还是尾静脉）、转移灶的检出方法（H&E 连续切片、生物发光还是仅肉眼）、转移灶数目与发生比例。"体内逆转 EMT"这一句如果只依据移植瘤的 E-cadherin/vimentin 染色，则它检验的是"移植瘤里的标志物表达"，不是"转移能力"。

### 敲低与过表达两侧的对照设计未被说明
摘要提到 "the knockdown of Flot1 decreased ... while enhanced Flot1 expression exhibited the opposite behavior"，即敲低与过表达都做了。小细胞肺癌中 Flot1 本就高表达，在此基础上再做外源过表达，其表型可能来自蛋白总量超出生理范围的应激，而非 Flot1 的生理功能；摘要未提过表达用的是野生型还是标签融合体、表达量高出内源几倍、是否设空载体对照。同样，敲低用的是 siRNA 还是 shRNA、是否有回复实验（rescue），摘要均未交代。

### 无法核实（需补充材料）

- 小细胞肺癌组织例数、对照组织例数与病种构成；
- 免疫组化抗体克隆号、稀释度、评分体系（H-score 或 IRS）与判读者盲法；
- 生存分析的随访时长、事件数、切点与是否多因素校正；
- 细胞系清单、STR 鉴定与支原体检测；
- 迁移/侵袭实验的重复次数、每孔细胞数与统计方法；
- 流式凋亡的染料组合与象限划分；
- xCELLigence 的归一化方式与时间窗；
- 基因表达谱的平台（芯片或测序）、差异阈值与 FDR；
- 裸鼠只数、接种部位、转移灶检测方法与计数；
- 通路抑制剂或 Smad2/3 干预实验是否存在。

DeepSeek
