# TCDD 诱导型聚（ADP-核糖）聚合酶促进棕色与白色前脂肪细胞的成脂分化（*Journal of Translational Internal Medicine*，2021）
证据基础：全文（*Journal of Translational Internal Medicine*，2021；DOI: 10.2478/jtim-2021-0032）

## 第一遍：研究方法与统计

### 全文没有一项在体实验

标题与结论都指向肥胖，但实验材料只有两种体外体系：新生小鼠肩胛间 BAT 来源的原代前脂肪细胞与 3T3-L1 细胞。没有高脂饮食模型、没有 TCDD 或 BaP 暴露动物、没有 TiPARP 敲除或转基因鼠，也没有脂肪组织重量、体成分或能量代谢读数。以体外分化实验讨论"对抗肥胖的新策略"，中间缺少的全部是在体证据。这不是写作问题，而是设计覆盖不到结论的问题。

### n = 4 的单位与"随机"的含义

Methods 写 "PCR reactions were performed in duplicate, and each experiment was repeated four times"，图注统一标 "n = 4"。若这四次是四次独立取材与独立分化，n 的含义成立；若是同一批原代细胞的四个孔，则是技术复孔。原代棕色前脂肪细胞来自"neonatal mice"，每次用几只、是否多只混池，文中未写——而混池会把个体差异抹掉，使"四次重复"只反映同一混合细胞群的操作误差。Methods 另有 "Isolated cells were randomly plated"、"3T3-L1 cells were randomly plated" 的表述，对细胞接种而言"随机"没有实际含义，反而提示作者把动物实验的随机化语言套用到了细胞操作上。

### 分化鸡尾酒的浓度单位与常规方案差两个数量级

Methods 写分化诱导液含 "12.5 mmol/L indomethacin" 与 "2 mg/mL dexamethasone"。按字面换算，前者为 12.5 mM、后者约为 5 mM，而这类分化方案的常用浓度在 10⁻⁷–10⁻⁴ mol/L 量级。若单位无误，这样的浓度足以产生非特异毒性；若为排版错误（例如应为 12.5 μmol/L 与 2 μg/mL），则方法不可复现。地塞米松与吲哚美辛是分化方案里最敏感的两个变量，它们的浓度写错会直接影响"分化效率"这一全部结论的基础，作者需要给出明确更正。

### 敲低试剂用量在两处互相矛盾

Results 与四条图注都写 "transfected with 5 ng/mL shTiPARP for 48 h"，而 Methods 的转染步骤写 "Two micrograms of plasmid DNA was diluted with 100 μL DMEM" 后加入培养基。质粒转染按质量/体积表述为 ng/mL 在实验上说不通，且 5 ng/mL 与 2 μg/孔相差数个数量级。同一实验的试剂用量在两个位置不一致，读者无法判断实际加入量，也无法判断敲低效率（图 4B、4C 只给"decreased significantly"）是否来自真实的 shRNA 效应。此外只给了一条 shRNA 序列，没有第二条独立序列，也没有回补实验。

### 过表达与分化同时开始，时序无法拆分

腺病毒在"transfected with 10⁶ PFU ... for 48 h, and cultured for differentiation at the same time"的条件下加入，即病毒转染与分化诱导同步启动。这样设计只能回答"TiPARP 是否影响分化启动阶段的标记表达"，无法区分它作用于分化起始还是成熟维持。要回答后者，需在分化第 2–4 天再诱导 TiPARP。此外病毒量以 PFU 表示而无 MOI，感染效率只以 GFP 目测判断，未给阳性率。

### 脂质蓄积只有定性描述

Oil Red O 一节只写固定、染色、苏木素复染，没有任何定量步骤（无异丙醇洗脱测 OD、无图像面积分析）。结果与图注因此只能写 "a higher positive rate of Oil Red O staining"。全文的核心表型——脂质蓄积——因此停在"看图说话"的层面，这是本文最薄弱的一处测量。

### BaP 作为"TiPARP 激活剂"的混杂

用 10⁻⁸ mol/L 苯并[a]芘处理 8 h 后，TiPARP 与 UCP1、PGC1α、PRDM16 一同升高，作者据此写"激活 TiPARP 促进棕色分化"。但 BaP 是芳香烃受体配体，会同时改变成百上千个基因，其中就包括与产热、炎症和代谢相关的通路。要把它归因于 TiPARP，至少需要"BaP 处理 + TiPARP 敲低"这一交互实验，或 AhR 拮抗对照，文中都没有。

### 统计方法与比较结构不匹配

Methods 列了 one-way ANOVA、Student–Newman–Keuls 与未配对 t 检验三种，但五张主图绝大多数是两组比较，却没有任何一处说明某张图用了哪一种；图注一律只写 "*P < 0.05"，不给精确 P、不给检验名称、不给效应量。SNK 是用于多组两两比较的方法，被写进方法却没有对应的多组数据。数据以 mean ± SEM 呈现，n = 4 时未做正态性检验，也未在图上给出散点。

DeepSeek
