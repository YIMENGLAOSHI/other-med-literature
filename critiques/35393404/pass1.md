# TMEM189 负向调控 ULK1 蛋白稳定性与细胞自噬（*Cell Death & Disease*，2022）
证据基础：全文（*Cell Death & Disease*，2022;13:316；DOI: 10.1038/s41419-022-04722-y）

## 第一遍：研究方法与统计

### "n" 在细胞数与实验次数之间滑动

Fig. 1c 图注写 "Data are means ± SD of at least 50 cells scored"，Fig. 1e 写 "Data are means ± SD of results from 3 experiments"，Fig. 1h 与 Fig. 1j 又回到 "at least 50 cells"，Fig. 2d 同样为 "at least 50 cells"。同一篇论文里，同一类结论（TMEM189 过表达减少自噬体）在点状计数上用细胞数当 n，在 LC3B-II 定量上用实验次数当 n。以 50 个细胞做两样本比较，等于把同一培养皿内的细胞当作彼此独立，标准误被系统性压低；若真实的独立单位是 3 次培养，则 Fig. 1c、1h、1j、2d 的星号需要在 n=3 的水平上重新检验。文中没有任何一处说明这 50 个细胞来自几次独立传代、几只培养皿，也没有用混合效应模型处理"细胞内嵌套于实验"的结构。统计节只写 "Statistical differences between groups were analyzed using Student's t test"，没有说明点状计数这类偏态计数资料为何仍用 t 检验。

### BafA1 的浓度在三处相差一千倍

Fig. 1b 图注写 "treated with or without BafA1 (10 nM) for the last 4 h"，Fig. 1g 图注写 "in the presence or absence of BafA1 (10 μM, 4 h)"，Methods 写 "treating cells with 10 μM of BafA1 or 50 μM of chloroquine (CQ)"。10 nM 与 10 μM 相差三个数量级，而 10 nM 远低于阻断 v-ATPase 所需浓度。本文判断"过表达 TMEM189 使自噬体生成减少"的核心推理正是：BafA1 阻断降解后，过表达组 LC3B-II 与点状仍低于对照，故缺陷在生成端。如果 Fig. 1b 的实验实际用的是 10 nM，则阻断不成立，该推理链条的第一环即失效。三处表述必须统一并给出处方式来源，否则读者无法判断这批图的解释力。

### 只报星号，检验方法与归一化基线都不统一

所有图注只给 "*P < 0.05, **P < 0.01, ***P < 0.001"，不写用了哪种检验（t 检验、Mann–Whitney 还是 ANOVA），正文也不复述。归一化基线同样在换：Fig. 1e 写 "Average value in sicontrol-transfected cells without BafA1 was normalized as 1"，Fig. 4b/d 写 "Average value in shcontrol-infected cells was normalized as 1"，Fig. 4f、4i 又各自以自己的对照为 1。基线不同的图并列在同一个结论句下（如"敲低 TMEM189 提高 ULK1 稳定性与激酶活性"），读者无法把 Fig. 4 各面板的效应量放在同一尺度上比较；文中也没有给出任何效应量或置信区间。

### CHX 实验只给"促进降解"，不给半衰期

Methods 写 "cycloheximide (CHX, 100 μg/mL)"，图注写 "for indicated time"，正文则只写 "overexpression of TMEM189 promoted the decay of the GFP-ULK1 and endogenous ULK1 protein" 与 "knockdown of TMEM189 increased the stability of ULK1 protein"。全文没有给出任何一个半衰期数值、没有说明拟合模型（单指数？线性回归于 log 强度？）、没有给出各时间点的定量值与重复次数对应的误差。以"目测条带随时间下降更快"支撑"稳定性下降"，属于定性判断被写成定量结论。

### 泛素化检测缺排除共沉淀的对照

Fig. 5g 图注写 "the cell lysates were immunoprecipitated with an anti-GFP, and the western blotting was probed with an anti-FLAG antibody to detect ubiquitinated GFP-ULK1"，而同一转染体系里同时存在 FLAG-TMEM189、FLAG-TRAF6 与 FLAG-UbK63 三种 FLAG 融合蛋白。用 anti-FLAG 检测 GFP 免疫沉淀的产物，无法区分信号来自 K63 泛素链，还是来自与 GFP-ULK1 共沉淀的 FLAG-TMEM189/FLAG-TRAF6。要排除这一点，需要 K63R 突变体、K48 链对照，或变性条件下的再免疫沉淀；三者都没有。Fig. 5h 的敲低组实验同样如此。

### 两个敲除细胞系的有效性没有展示

ULK1 敲除 HeLa 与 TRAF6 敲除 HEK293T 分别得自其他实验室（"ULK1 knockout HeLa cells were from Quan Chen ... TRAF6 knockout HEK293T cells were obtained from Zhengfan Jiang"）。这两株细胞承担了"TMEM189 与 ATG13/ATG101 的结合依赖 ULK1"（Fig. 3i）与"TMEM189–TRAF6 结合依赖 ULK1"（Fig. 5c）两个关键推断，但全文没有给出敲除验证的 Western（ULK1 与 TRAF6 蛋白缺失），也没有说明敲除策略与背景。若敲除不完全，"结合完全消失"这一表述就不能成立。

### "转录未变"只有一句未展示的数据

正文写 "the levels of ULK1 mRNA were not altered in TMEM189-overexpressing cells (data not shown)"。这句是"TMEM189 作用于蛋白稳定性而非转录"的唯一依据，也是把后续 CHX、MG132、BafA1 实验串起来的逻辑起点，却没有对应的图、没有引物、没有循环阈值，也没有说明测的是哪种细胞、几个重复。以未展示数据承担归因功能，使"蛋白层面调控"这一定位失去了可核性。

### 体内成瘤实验的设计信息几乎全缺

"Tumorigenicity in nude mice" 一节写 "4 × 106 cells/mouse, n = 6"，22 天后处死取材；没有随机化方法、没有盲法、没有样本量依据、没有肿瘤体积上限或人道终点、没有说明两组是否同期接种、也没有在瘤组织中验证 TMEM189 敲低是否维持以及 ULK1/LC3B 是否随之改变。统计仍为 t 检验，而生长曲线是重复测量资料。以每组 6 只、单终点、无瘤内机制读出，支撑"敲低 TMEM189 抑制致瘤性"这一句是可以的，支撑"通过自噬抑制肿瘤生长"则不足。

### KM Plotter 分析的切点与统计量缺失

"By conducting a search of the Kaplan-Meier Plotter online database ... we analyzed the correlation between the levels of TMEM189 mRNA and survival time in 631 gastric cancer patients"，随后按性别与 Lauren 分型做了四个亚组。文中没有给风险比、95% 置信区间、P 值、切点确定方式（自动、中位还是四分位），也没有说明是否校正分期与治疗。四个亚组各自检验而不校正，且 631 这个数字与数据库总样本量的关系未交代，读者无法复算任何一条生存曲线。

### 无法核实（需补充材料）

点状计数所依据的独立培养次数；BafA1 实际使用浓度与处方式；CHX 各时间点的定量值与半衰期拟合结果；泛素化实验是否做过变性 IP 或 K63R 对照；ULK1 与 TRAF6 敲除细胞系的验证性 Western；ULK1 mRNA 的 qPCR 数据；裸鼠实验的随机化、盲法与瘤内 TMEM189/ULK1/LC3B 检测；KM Plotter 的切点、HR 与校正变量——正文与可见补充材料均未提供，本批判无法核实。

DeepSeek
