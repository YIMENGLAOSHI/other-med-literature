# 靶向七肽重复序列与融合肽的纳米颗粒疫苗经鼻内免疫诱导抗 SARS-CoV-2 变异株的黏膜免疫（*Journal of Nanobiotechnology*，2025）
证据基础：全文（*Journal of Nanobiotechnology*，2025；DOI: 10.1186/s12951-025-03582-w，PMC 正文 HTML）

## 第一遍：实验设计与统计

### 途径与佐剂同时改变，黏膜优势无法归因

正文写鼻内组"intranasally immunized with a 10 µg dose of FP-HR5-NP or the molar equivalent of Gv-Ferritin formulated with c-di-GMP"，皮下组写"subcutaneously immunized with a 10 µg dose of FP-HR5-NP with Sigma Adjuvant System (SAS) adjuvant"。这两句放在一起，等于让"给药途径"与"佐剂种类"同时变化：鼻内用 c-di-GMP，皮下用 SAS。全文随后把 BALF 中 sIgA 与 IgG 的升高、肺内 BRM 与 TRM 的增加全部归因于"intranasal immunization"，可是任何一个读过方法的人都无法排除另一种解释——c-di-GMP 本身是 STING 激动剂，单独鼻内给药就能改变局部细胞因子环境与驻留记忆细胞的分化。要拆开这两个因素，至少需要一组"FP-HR5-NP + SAS 鼻内"或"FP-HR5-NP + c-di-GMP 皮下"，而全文一组都没有。

### 二乘二设计缺一格，纳米颗粒平台的价值没有被检验

`Fig. 2A` 的图注列出四组："immunized with either 10 µg FP-HR5-NP intranasally or subcutaneously, while the control group received an intranasal immunization with a molar equivalent of HPF"，正文另补一句"The control group received equivalent dosages of FP-HR5 via subcutaneous immunization"。合起来是：纳米颗粒鼻内、纳米颗粒皮下、游离 FP-HR5 皮下、铁蛋白鼻内。缺的恰恰是最关键的一格——游离 FP-HR5 鼻内。缺了这一格，"24 聚体铁蛋白把可溶性抗原变成颗粒因此能跨越黏膜屏障"这一核心主张就没有对照：读者无法判断鼻内给游离抗原是否同样能诱导 BALF 中的 sIgA。同理，铁蛋白皮下组也缺失，因此"颗粒化只在黏膜途径起作用"同样无从检验。论文的标题落在 nanoparticle 上，而实验设计并没有把 nanoparticle 单独隔离成一个变量。

### 每组三到五只，没有任何功效估算

`Fig. 2A` 写"Five mice per group were prime-boost vaccinated at weeks 0, 3, and 6"；`Fig. 3C-D` 的图注写"in BALF live cells (n = 4)"；`Fig. 4E` 写"10 µg FP-HR5-NP vaccine (n = 4) or the molar equivalent of HPF (n = 3)"。攻毒实验的对照组只有 3 只动物，而结论要落在"no pathological changes observed"这样全或无的判读上。三只动物在 HE 切片上未见病变，与"该疫苗能阻止肺部病理"之间隔着一整个置信区间：若真实保护率为 80%，三只全部无恙的概率约为二分之一；若要排除 50% 的病变率，需要远多于三只。全文没有样本量估算，也没有说明为何各组动物数不同（4 与 5 与 3 并存）。

### 把两组的 t 检验写成"adjusted p"

`Fig. 1`、`Fig. 2`、`Fig. 4` 的三条统计脚注分别写"Adjusted p-values were calculated using Student's t-test"、"Adjusted p values were calculated by one-way ANOVA with Tukey's multiple comparison test"。两组的 t 检验不存在"校正"这一动作，Tukey 校正是 ANOVA 之后的多重比较，本身也不产生"adjusted p"以外的信息；把两者都用同一个词盖住，会让读者以为所有比较都做了多重性处理。实际上，`Fig. 2J-M` 的四个抗原特异性 BRM 亚群、`Fig. 2N-Q` 的四个脾脏 MBC 亚群、`Fig. 3F-H` 的多个 TRM 亚群各自单独检验，同一张图内的比较数在十个以上，而脚注只说明用了 Tukey，没有说明比较族是如何界定的。

### 中和试验只覆盖一个毒株，Delta 的保护缺少免疫学解释

方法部分写明"five hundred FFU of authentic Omicron BA.5 viruses were mixed with the diluted serum"，即 FRNT 只对 BA.5 做。摘要却写"comparisons of neutralizing capacities against authentic Omicron strains"，`Fig. 2G` 的图注也写"FRNT50 of neutralizing antibodies (nAbs) for each vaccine group"，读者容易读成对多个 Omicron 亚系都测过。更关键的是攻毒实验同时用了 Delta：`Fig. 4G` 给出 Delta 的肺部 RNA 拷贝数，`Fig. 4I` 给出 Delta 攻毒后的 HE。既然血清中和只对 BA.5 有数据，Delta 攻毒后的保护就只能靠"保守区"这一设计假设来解释，而不能靠实测的中和滴度。论文没有对 Delta 做 FRNT，也没有做交叉结合实验。

### 保护终点只有攻毒后第三天的 RNA 与一张 HE

方法写"the lungs were collected at 3 days post-infection (d.p.i.)"，`Fig. 4F-G` 是肺组织 RNA 拷贝数，`Fig. 4H-I` 是 HE。没有体重曲线、没有存活曲线、没有 TCID50 或空斑滴定、没有上呼吸道（鼻甲）的载量、没有炎症评分量表。三个剂次、两周等待、三天取材，这个窗口足以看到病毒复制的抑制，但不足以区分"疫苗阻止了感染"与"疫苗让病毒复制慢了三天"。`Fig. 4H-I` 的病理描述是"alveolar collapse and immune cell infiltration"，属于定性描述，没有切片数、没有视野数、没有判读者间一致性。

### 检测限只有一条虚线，没有数值

`Fig. 4F-G` 的图注写"The dotted line indicates the limit of detection (LOD). Each dot represents a tissue sample from one animal"。全文没有给出 LOD 对应的拷贝数，也没有说明低于 LOD 的样本在作图和统计中如何处理（记为 LOD、记为 LOD/2、还是剔除）。疫苗组与阳性对照组的点都落在 LOD 之下，于是"undetectable"成为两组的共同结局，而两组之间不存在可比较的数值。在这种情况下写出"protection comparable to systemic Bivalent-RBD-NP immunization"，实际含义只是"两组都没有测到病毒"，与"两组保护力相当"不是同一件事。

### 免疫原性在一批小鼠做，保护在另一批小鼠做

体液与细胞免疫的全部数据来自 C57BL/6："Specific-pathogen-free (SPF) female C57BL/6 mice, aged 5–6 weeks"；攻毒则在"hACE2 Transgenic mice (C57BL/6 background, Strain ID: T037659)"上完成。两类动物的品系背景相同但转入了人 ACE2，黏膜免疫的基线、病毒受体表达量与肺内驻留细胞组成都可能不同。论文因此无法回答一个最基本的问题：在真正被攻毒的那批小鼠身上，BALF 的 sIgA、肺内 BRM 与 TRM 究竟升高了多少。文中把 C57BL/6 的免疫学结果与 hACE2 的保护结果并列陈述，用前者的强免疫应答解释后者的完全保护，中间缺一座桥——既没有在 hACE2 小鼠上测抗体滴度，也没有把两批动物的数据放在同一张图上。

DeepSeek
