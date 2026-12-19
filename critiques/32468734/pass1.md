# Gremlin1 对人尿源诱导多能干细胞向内皮祖细胞分化与扩增的阶段特异性调控（*Journal of Cellular and Molecular Medicine*，2020）
证据基础：全文（*Journal of Cellular and Molecular Medicine*，2020；DOI: 10.1111/jcmm.15433，PMC 正文 HTML）

## 第一遍：研究方法与统计

### Stage 2 的起止天数在三个地方写法不同

`INTRODUCTION` 写 "Stage 1 (Day 0‐2, mesoderm induction), Stage 2 (Day 2‐5, endothelial progenitors' induction) and Stage 3 (Day 5‐8, endothelial progenitors' expansion)"；`RESULTS` 开头写 "the cells were induced into endothelial progenitors by DMEM/F12 medium supplemented with ascorbic acid for 3 days (Day 2‐4; Stage 2). Finally, the cells were expanded (Day 5‐8; Stage 3)"。一处说 Stage 2 是第 2–5 天，一处说是第 2–4 天；而分化方案本身写 "On Day 5, hUiPSC/hESCs were successfully induced into endothelial progenitors"。三个说法并存，读者无法确定 siRNA 在第 2 天还是第 5 天加入属于 Stage 2，也无法确定"Stage 2 敲低"的窗口究竟是 3 天还是 2 天。阶段划分是全文"阶段特异性"结论的坐标系，坐标系本身不稳定，所有阶段间的比较都跟着失去基准。

### 第 1 阶段只敲低 8 小时，却在第 5 天测到 80% 的敲低

`RESULTS` 写 "At Day 2, the expression of GREM1 mRNA could be detected (Ct value was around 27), although the protein level of GREM1 protein was too low to be detected. Therefore, we proceeded to change the experimental design. siGREM1 was still added at Day 0 and removed 8 hours later. EP induction was kept on until Day 5. Cells were then harvested on Day 5. ... Knock‐down of GREM1 siGREM1 indicated ~ 80% silencing efficacy as determined by qRT‐PCR"。第 0 天一次性转染、8 小时后换液，到第 5 天仍报告 80% 的 mRNA 敲低，这在技术上难以成立：siRNA 在细胞内的半衰期通常为数十小时，且会随细胞分裂被稀释，而 hUiPSC 在这 5 天里经历了中胚层诱导后的快速增殖。除非反复转染或使用稳定表达系统，第 5 天的残余敲低通常在 20–40%。本文既没有描述重复转染，也没有给出第 2、3、4 天的连续敲低曲线，只在第 5 天给了一个点。若 80% 这个数字不成立，Stage 1 的全部结论（"敲低 GREM1 促进分化"）就失去了因果前提。

### 阶段间比较把"敲低时点"与"分化状态"绑在一起

三个阶段的实验结构是：Stage 1 在第 0 天转染、第 5 天收获；Stage 2 在第 2 天转染；Stage 3 在第 5 天转染，都在第 8 天收获。也就是说，"阶段"这一变量的操作化方式是"转染时点不同"，而转染时点同时决定了细胞处于何种分化状态、还剩余多少时间让敲低效应累积。Stage 1 的细胞在敲低后又培养了 5 天，Stage 2 是 3–6 天，Stage 3 是 3 天。因此三个阶段的效应差异，至少混入了"敲低持续时间"与"收获前剩余培养时间"两个因素，而文中没有用等时长的敲低去对照（例如在三个阶段都从转染后 24 h 开始计时比较）。"阶段特异性"这一标题级结论，需要在这种设计下才能成立，而本文的设计无法把它与时间因素分开。

### 重组蛋白的浓度、来源与对照一律缺失

`RESULTS` 写 "we used recombinant protein GREM1 during different stages, respectively"，随后给出 Stage 1、2、3 加入后的分化效率（2.24%、8.85%、34.52%），但全文没有写重组蛋白的供应商、货号、纯度、加入浓度与溶剂对照。`MATERIALS AND METHODS` 的试剂清单里也没有 GREM1 重组蛋白这一项。这是本文第二个核心实验（药理学添加）的最基本参数。没有浓度，"GREM1 的浓度必须精确以维持 BMP4 与 VEGFR2 之间的平衡"这一解释（"These suggested the concentration of GREM1 must be concise to regulate the balance between BMP4 and VEGFR2"）就无法被检验，因为读者不知道他们用的是哪一个浓度点。

### 敲低与添加在 Stage 2 给出相反方向，解释是事后补的

这是全文最需要解释的一处内部矛盾。Stage 2 敲低 GREM1：分化和扩增指标下降（Ac-LDL 阳性从 27.00% 降到 17.67%，管腔形成从 575.80 μm 降到 178.00 μm），结论是"内源性 GREM1 在 Stage 2 促进分化"。Stage 2 加入重组 GREM1：分化效率反而从对照组水平降到 8.85%，结论是"外源 GREM1 在 Stage 2 抑制分化"。同一个阶段、同一个分子，敲低有害、添加也有害。作者的解释是 "the concentration of GREM1 must be concise to regulate the balance between BMP4 and VEGFR2"。这个解释若要成立，必须有剂量—反应曲线：低浓度促进、高浓度抑制，且内源水平落在曲线的上升段、外源添加把它推过了峰值。文中没有任何剂量梯度，只有一个浓度点，因此"精确平衡"是一个无法证伪的说法。它把一个方向上的矛盾包装成了"双向调控"。

### 统计只有一个 n=3 与一个未指明的事后检验

`MATERIALS AND METHODS` 的统计段写 "All data are presented as the mean ± SEM obtained from at least three independent experiments. Comparisons between groups were performed with a one‐way analysis of variance (ANOVA). P < .05 was considered statistically significant."。三个问题：其一，方差分析之后的两两比较用什么方法、是否校正，完全没有写，而结果里报的全是成对的 P 值（"P < .05"）；其二，每张图有 4–6 个指标（Ac-LDL、管腔形成、Ki67、细胞周期、凋亡），全文十余个指标，没有任何多重比较校正；其三，n=3 的独立实验，且没有说明"独立实验"是指三次分别转染、还是同一批细胞的三次检测。以 n=3 去支撑"0.89% 到 7.58%"这样的凋亡差异（Figure 5E），方差估计的自由度只有 4，任何离群点都会主导结论。

### 四株细胞系，结果只标注 hUiPSC

`MATERIALS AND METHODS` 写 "Four pluripotent cell lines were used in this study"，包括两株 hUiPSC（U1、U5）与两株 hESC（H1、H9）。但从 Figure 3 起的所有功能实验，图注与正文都只写 "hUiPSC‐EPs" 或 "EPs"，没有说明用的是 U1 还是 U5、是否两株都做、hESC 是否也做了同样的敲低。若功能实验只在一株 hUiPSC 上完成，那么"人尿源 iPSC 可被 GREM1 调控"这一结论的普适性就只基于一个供体；若两株都做而未分别呈现，读者又无法判断株间差异。无论哪种情况，"四株细胞系"的方法描述与实际证据之间存在落差。

### 无法核实（需补充材料）

siGREM1 在第 2–5 天的连续敲低效率；转染试剂与 siRNA 的用量比（正文写 "siGREM1(20μM)"，量级可疑）；重组 GREM1 的供应商、纯度、浓度与溶剂对照；功能实验具体使用哪一株细胞系；hESC 是否做了同样的敲低与添加实验；管腔形成的定量方式（总长度还是分支数）与每孔视野数；Ac-LDL 阳性率的计数方法（流式还是计数视野）；凋亡实验中 H2O2 是否两组都加；VEGFR2、Akt、p42/44 抑制剂的名称核对（"ADJ6244" 不是常见的 Akt 抑制剂名称）与"部分逆转"的定量；细胞周期与 Ki67 的流式门控；所有指标的多重比较校正；hESC 与尿液供体的伦理审批与知情同意。

DeepSeek
