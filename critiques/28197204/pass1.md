# 恩度与顺铂同时及序贯联合治疗对小鼠胃癌腹膜转移模型的影响（*Gastroenterology Research and Practice*，2017）
证据基础：全文（*Gastroenterology Research and Practice*，2017；DOI: 10.1155/2017/2920384，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 注射体积写成了 50 mL

`## 2.2. Ascites Tumor Model and Therapeutic Experiments` 写"cell suspension for ultimate collection was a total of 5 × 10 6 NUGC-4-luc cells in 50 mL of PBS. The cell suspension was injected into the abdominal cavities of 28 female nude mice"。一只 5–6 周龄裸鼠的腹腔容积以毫升计，注入 50 mL 液体在物理上不可能；同段的对照组又写"50 μ L of normal saline"，体积从 50 mL 跳到 50 μL。细胞量 5×10⁶ 若溶于 50 μL，浓度约 1×10⁸/mL，尚可注射；若真为 50 mL，浓度只有 1×10⁵/mL，成瘤效率完全不同。这一个单位错误直接决定模型能否被复现。

### 同一个微血管密度用了两个不同的抗体

`## 2.4. Immunohistochemical Staining and Evaluation` 开头写"Tissue sections were stained with anti-CD34 antibody (rabbit anti-mouse rat anti-mouse monoclonal antibody, 1 : 200; eBioscience, US) and anti-D2-40 antibody (rat anti-mouse monoclonal antibody, 1 : 200; Upstate, US)"，两句之后却写"Staining for CD31 was used to evaluate MVD, which were assessed by counting all stained vessels at 6,200x magnification."

CD34 与 CD31 是两个不同的内皮标记，前者也标记造血祖细胞，后者更常用于肿瘤微血管计数；文中先买 CD34、后用 CD31 计数，读者无法判断切片上到底染的是哪一个。同句的"rabbit anti-mouse rat anti-mouse monoclonal antibody"把兔源与鼠源混写在一起，抗体宿主与克隆号均不可考。计数倍数"6,200x"也不成立：光学显微镜下微血管计数通常在 100–400 倍视野内完成，6200 倍接近电子显微镜量级。

### 重复测量被写成"multivariate analysis"

`## 2.5. Statistical Analysis` 写"Bioluminescence imaging data from IVIS and weights of the nude mice were analyzed by repeated measurements. Analysis of variance in repeated measurement data and comparison of data between various groups were performed by multivariate analysis. One-way analysis of variance (ANOVA) was used to assess the statistical significant differences in MVD among groups. Comparisons of LVD among various groups were performed using a nonparametric Kruskal-Wallis test, followed by the Mann–Whitney test."

"multivariate analysis"不是重复测量方差分析的名称；四个时间点（第 1、8、15、21 天）× 四个组的组内与组间比较，应当报告球形性检验（Mauchly）与校正方式（Greenhouse–Geisser），并说明 post hoc 用的是 LSD、Bonferroni 还是 Tukey。这些全部缺失。Kruskal–Wallis 之后的 Mann–Whitney 也未提校正；每组 7 只（对照组死亡 1 只后为 6 只），6 次两两比较不做校正是会出假阳性的。

### 分组、给药与盲法只交代了一半

文中写"mice were randomly divided into four groups with seven mice each"，但没有说随机化的方法（随机数字表、区组、按体重分层），也没有说给药者、测量者、数据分析者是否知晓分组。`## 2.4.` 一节确实写了 IHC 判读"reviewed and scored independently by two investigators (Drs. Wu and Zhang), who were blinded to the slide identification and clinical data"，这是加分项；但 IVIS 光子数的采集与分析、腹水体积与结节计数是否盲法，全文未提。

给药方案本身也有缺口：组 1 为顺铂 d1–3 加恩度 d4–7，组 2 为恩度 d1–4 加顺铂 d5–7，组 3 为两药 d1、4、7，组 4 为生理盐水 d1–7，随后写"Each group was treated for two consecutive weeks"。两周如何重复、第二周是否重演同样的 d1–7 顺序、累计剂量是多少，均未说明；而累计剂量直接决定"同时"与"序贯"的对比是否公平。

### 光子数与细胞数的换算关系只是引用，没有在本模型里验证

全文把 IVIS 光子数当作"癌细胞数量"的代理。`## 4. Discussion` 写"this enzyme would only produce luminescence within living cells; and the emitted light intensity is linearly related to the number of labeled cells. By measuring the number of photons, the number of cancer cells can be calculated quantitatively"，依据是 [ 11 – 18 ] 八篇文献，而不是本模型里的实测标准曲线。

这在方法上留下两个洞。其一，腹腔内多发种植灶的发光强度受病灶深度、组织衰减与探头距离影响，光子数与细胞数在体内并非严格线性；本文没有做系列稀释接种的标准曲线，也没有用切除后称重或病理面积来校准。其二，`## 2.4.` 的 IHC 取材写"Tumor tissue samples were fixed with 10% buffered formalin"，但没有说明每只小鼠取几个结节、取哪个体积的结节、如何避免只取到最大的结节——而 MVD 与 LVD 的组间比较完全依赖取材的代表性。

三个终点的统计单位也不统一：腹水体积与结节数是每只小鼠一个值，光子数是每只小鼠每个时间点一个值，MVD 是每个视野一个值。文中从未说明 MVD 的"n"是视野数还是动物数，Table 与图注也没有标注，因此 `## 3.4.` 中"P < 0.01"的自由度无法还原。

### 模型成瘤率与"3–5 天"这一时间点没有数据

`## 2.2.` 写"cells were intraperitoneally injected into nude mice to produce the gastric cancer ascites tumor model in 3–5 days"，随后写"One week after NUGC-4-Luc cell injection, mice were randomly divided into four groups"。成瘤被描述为 3–5 天，分组却在第 7 天，中间的 2–4 天里肿瘤负荷已经增长，而基线的"背景光子数"是否在分组前测量、是否用于分层，文中没有说。`## 3.1.` 只写"The background number of cancer cell photons prior to treatment was not significantly different among the four groups (P > 0.05)"，没有给出四组的具体光子数或中位数。

如果 28 只中有个别小鼠未成瘤（腹腔种植的成功率通常不是 100%），它会被随机分到某一组并稀释该组疗效。全文没有报告成瘤率，也没有报告剔除标准。

### 统计软件版本给了，分析代码与数据没有

`## 2.5.` 写"Statistical analysis was performed using the SPSS software package (version 17.0; SPSS Inc., Chicago, IL, USA)"，版本交代清楚，但全文没有给出任何原始数据、组均值与标准差之外的个体值，也没有分析脚本。对本研究而言，最需要复算的是 MVD 与 LVD 的组间比较：文中给出"P < 0.01"与"P > 0.05"，却没有给 Kruskal–Wallis 的 H 值、自由度或各组的中位数与四分位。读者只能接受作者的结论，无法自行验证。

### 无法核实（需补充材料）

细胞接种的实际体积与浓度；两周给药的具体日程与累计剂量；随机化方法与分层因素；IVIS 采集与分析的盲法；每组进入 MVD/LVD 与腹水测量的实际动物数（对照组死亡 1 只后是否仍按 7 只统计）；MVD 抗体究竟是 CD34 还是 CD31；6200 倍的实际含义；恩度与顺铂的给药体积；是否做过剂量预实验——正文均未提供，本批判无法核实。

DeepSeek
