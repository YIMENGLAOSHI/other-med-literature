# 普通拟杆菌经丁酸–TGF-β1/MAPK 通路缓解心力衰竭（*Journal of Advanced Research*，2025）
证据基础：全文（*Journal of Advanced Research*，2025；DOI: 10.1016/j.jare.2025.09.057）

## 第一遍：研究方法与统计

### 入组标准用三个 "and/or" 连起来，队列构成无法确定

Materials and methods 写：HF 患者需满足 "(2) a diagnosis of myocardial infarction and/or angina pectoris, New York Heart Association (NYHA) functional class ≥ III, and/or left ventricular ejection fraction (LVEF) < 40 %"。三个 and/or 意味着只要满足其中任意一项即可入组，于是一个既往心梗但 NYHA I 级、LVEF 55% 的门诊病人与一个 LVEF 25%、NYHA IV 的终末期病人会被放进同一个"HF 组"。摘要与讨论中的结论（"HF 患者 B. vulgatus 降低""丁酸可预测全因死亡"）因此缺少明确的人群界定。对照组要求"normal electrocardiogram, negative coronary angiography"，冠脉造影是侵入性检查，作为健康志愿者的筛选手段既不合常规也未说明这些人的来源。

### 生存分析的 HR 与置信区间不可能是这份数据算出来的

末段写 60 例患者随访两年、21 例死亡；"patients with lower butyric acid levels had a significantly greater incidence of endpoint events [HR: 19.60 (95 % CI: 17.78–21.42), p = 0.000023]"。以 21 个事件估计一个 HR 约 20 的效应，其 95% 置信区间跨度通常要跨一个数量级（例如 3 到 100 量级）；17.78 到 21.42 这样窄的区间意味着标准误小到需要数百个事件。与此同时，"optimal cutoff" 的敏感度 57.1%（12/21）、特异度 17.9%（7/39）说明这个切点把八成以上的存活者也划入"低丁酸"组，判别力接近无用。HR 20、CI 宽 3.6、特异度 18% 三个数字无法共存于同一套 60 例数据中，而它们正是 Highlights 里"低丁酸患者终点事件更高"的全部依据。

### FMT 的给药频率在方法与结果里是两套说法

Methods 写 FHF-FMT 组"received a 200 μL oral dose of a FMT mixture ... over the course of four consecutive weeks"，FC-FMT 组"received a 200 μL oral dose ... once every four weeks"；Results 则写"transplanted ... through daily oral gavage administration over a 4-week period"。连续四周、每四周一次、每日一次是三种完全不同的暴露方案，供体菌群在受体肠道的定植量因此无法估计。此外，FMT 供体是 LADCA 结扎后的心衰小鼠而非患者粪便，这一点在摘要中被"患者与小鼠 B. vulgatus 均降低"的并列叙述掩盖了：人体数据是横断面关联，动物 FMT 用的是小鼠供体，两条证据链并未真正接上。

### 关键对照做了却没有报告

Methods 设了 inactivated B. vulgatus（ina-BV）组，用高温高压灭活菌液灌胃，这是判断"活菌定植是否必要"的核心对照。Results 从"the administration of B. vulgatus reduced the infiltration of fibroblasts..."一路写到小肠形态改善，全段没有一句交代 ina-BV 组的结果；Fig. 3 图注把 ina-BV 写成 "B. vulgatus treatment-treated mice"，等于把灭活组描述成治疗组。若 ina-BV 同样改善心功能，则效应来自菌体成分而非活菌代谢，全文"经丁酸"的解释将被推翻。这个组的缺席使最关键的特异性证据无法评估。

### 丁酸的给药方式没有剂量学支撑

丁酸组在饮水中给 100 mM 丁酸，持续四周。丁酸的水溶液酸性很强，会明显影响饮水量与摄食，而文中没有报告饮水量、体重、血丁酸浓度或饮水 pH 的对照；也没有低、中、高剂量梯度。既然全文的机制落点是"丁酸水平"，那么"灌胃/饮水给了多少、吸收入血多少、心脏局部达到多少"必须至少有一个测量值，否则无法判断起效的是丁酸本身还是饮水减少、肠道刺激等旁路效应。

### 组学部分的样本量与判定门槛

转录组每组 n = 3，差异基因只用 "adjusted p values less than 0.05"，没有倍数变化阈值，也没有说明是否做了批次校正；随后"209 genes were significantly restored"这一说法没有给出统计定义（是回到对照的置信区间内，还是与模型组比较不显著？）。蛋白验证 n = 4，用一元方差分析。以 n = 3 的转录组支撑"B. vulgatus 显著调控 MAPK 通路"，再以 KEGG 富集结果引导蛋白验证，属于假设生成流程，不是通路确认。

### pH 值、检验选择与多重比较

统计节声称 "A false discovery rate (FDR)-calibrated p value < 0.05 was considered significant"，但 Fig. 7A 对约十五个临床指标与两个暴露变量做 Spearman 相关（约三十次检验），未见任何校正后的标注；Fig. 1E、1F 用 Kruskal–Wallis 检验比较两组，Fig. 1H 又用 t 检验比较高度偏态的物种相对丰度，同类数据用了不同检验。16S 在物种水平区分 B. vulgatus 与同属近缘种的分辨率有限，作者用 species-specific qPCR 作了补充（Fig. S2），这是必要的补救，但正文的物种水平结论仍主要建立在 16S 注释上。

### 基线表里有一处数值不合常理

Table 1 报告糖化白蛋白 GA：健康对照 36.600 (33.3, 38.0) g/dL，HF 组 16.440 (13.9, 19.0) g/dL，p < 0.001。GA 的常规单位是百分比（正常约 11%–16%），以 g/dL 表示且高达 36 已超出可解释范围；同表 HbA1c 为 5.5% 与 6.9%，与 GA 的组间差异方向也不协调。这是全表唯一出现"单位—量纲"疑问的指标，而它在 Fig. 7A 中恰是被报告为"与 B. vulgatus、丁酸正相关"的两个指标之一。数值来源需要核对后再使用。

DeepSeek
