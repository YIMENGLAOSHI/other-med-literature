# IL25 通过上调转录因子 GLI1 增强小鼠结肠炎相关肿瘤发生（*Frontiers in Immunology*，2022）
证据基础：全文（*Frontiers in Immunology*，2022；DOI: 10.3389/fimmu.2022.837262，PMC 正文 HTML）

## 第一遍：研究方法与统计

### AOM/DSS 造模方案在方法与图注之间有三处不一致

Methods 的 "Animals and Models for AOM-DSS-Induced CRC" 一节写 "Colorectal cancer (CRC) was induced by intraperitoneal injection of AOM (10 mg/kg; Sigma, A5486) … After injection of AOM on day 0, mice were given three rounds of a 2% DSS solution in their drinking water for 7 days starting on days 7, 28, and 49"。Fig. 2 的图注写的是 "IL25KO or WT control mice were given an intraperitoneal injection of AOM on day 1, 2.5% DSS in drinking water for 7 days starting on days 7, 28, and 42, and euthanized on days 70 and 112"。

三处差异：AOM 给药日（第 0 天对第 1 天）、DSS 浓度（2% 对 2.5%）、第三轮 DSS 起始日（第 49 天对第 42 天）。第一处是无害的计数起点差异，第二、三处不是。DSS 浓度是决定结肠炎严重度的首要变量，2% 与 2.5% 在 C57BL/6J 上足以把炎症从可逆的浅表损伤推到透壁溃疡；第三轮起始时间提前一周，则改变了三轮损伤之间的修复窗口。

这两个参数直接决定 Fig. 2A 的体重曲线、Fig. 2B 的生存曲线与后续所有肿瘤计数。读者若按 Methods 复现，得到的疾病负荷与文中不同；若按图注复现，又与 Methods 冲突。造模方案是这个模型里唯一真正需要精确到天的部分，却恰恰是两份文本互相矛盾的部分。

### 队列分母出现三个数字，其中 123 从未在方法节定义

Methods 的 "Human Samples" 一节只给了两个来源：中山大学肿瘤防治中心的 "49 cases of CRC tissue samples with survival information"，以及购自上海芯超的 "CRC tissue microarray (HColA150CS02, 74 cases)"。两个数字相加正好 123。

但正文的用法不是相加。Results 写 "we analyzed the protein level of IL25 by CRC Tissue Microarray … compared with adjacent specimens (IHC-Score = 1.810), the expression of IL25 was remarkably elevated in CRC specimens (IHC-Score = 4.608)"，用 74 例；紧接着写 "Meanwhile, we retrospectively studied the medical records of 123 CRC patients and identified that IL25 expression increased along with the progression of CRC clinical stages (Figure 1C)"，突然变成 123 例；Fig. 1D 的生存曲线又回到 49 例（低表达 34、高表达 15）。Fig. 1 图注只说 "a tissue microarray consisting of 74 CRC tumor tissues and adjacent colon tissues" 与 "49 CRC patients"，也没有解释 123。

三个分母对应三种不同的分析：74 例的组织芯片评分、123 例的病历回顾分期关联、49 例的生存分析。Methods 只描述了两批样本，没有说明第三批（123）是怎么来的、是否等于前两批合并、合并后去重与否。分级关联（Fig. 1C）用的是卡方检验，其自由度与样本量完全取决于 123 这个数字是否成立。这是全文人体部分最基础的一处不可复现。

### 用甘油三酯试剂盒测胆固醇

Methods 的 "Measurement of Free Fatty Acids and Cholesterol" 一节原文是 "Cholesterol (CHO) and free fatty acids (FFA) in plasma were measured by the TG assay kit (A111-1-1) and FFA assay kit (EFFA-100)"。

TG 试剂盒是甘油三酯试剂盒，其酶学反应（甘油激酶-甘油-3-磷酸氧化酶偶联）不产生可与胆固醇交叉的信号，无法用于胆固醇定量。人为把 TG 试剂盒当 CHO 试剂盒写，只有两种可能：一是笔误，实际用的是胆固醇试剂盒，那么货号 A111-1-1 应更正；二是确实用了 TG 试剂盒，那么这组"胆固醇"数据无效。

这组数据不是可有可无的背景。Discussion 里"oxaliplatin 通过脂质增加 DCLK1+ 干细胞"这条推论，以及 Fig. S5B–D 里 "IL25 upregulated HMGCR expression and cholesterol" 那一环（SHH 的胆固醇化修饰需要胆固醇供给），都建立在血浆与组织的胆固醇读数上。一个用错试剂盒的量，会把这两条推论一起带倒。

### 全文没有一个生物信息学方法节

本文的计算分析至少有五类：GSE17258 的生存分析（Fig. S1A、B）、GSE17538 的干细胞特征相关性与 GSEA（Fig. S1D、5A）、GSE41258 的 GSEA（Fig. 5A 图注明确写 "from GSE41258"）、GSE17538 与 GSE41258 的 "IL25-high 对 IL25-low" 分组（Fig. 5A）、以及 ABCC2/ABCC5 的 GSEA 富集（Fig. S1C、D）。

Methods 从 "Human Samples" 到 "Statistical Analysis" 共十四节，没有一节涉及这些分析。缺失的信息包括：三个 GEO 数据集各自用什么平台、多少样本、是否做了批次校正；IL25 高/低的分组依据是三分位、中位数还是某个 cutoff；GSEA 用的基因集库与版本、置换次数、归一化方式、FDR 还是 nominal p；以及是否对多次 GSEA 做了多重比较校正。

Fig. 5A 图注只写 "(A) GSEA for Hedgehog signaling pathway (nominal p < 0.05)"。nominal p 不做多重校正，在几千个基因集里挑出一个 nominal p < 0.05 的结果是常规操作而非发现。这一条不足以支撑"IL25 激活 Hedgehog 通路"，而它是整条机制链（GLI1、SMO、PTCH1、SHH）的入口。入口的证据强度没有被方法节交代，后面的所有实验就都建立在一个未定义的分组上。

### 动物实验的分配、样本量与盲法

AOM/DSS 实验的分组数字散落在图注里：Fig. 2D 是 "WT (n = 5) and IL25KO (n = 5)"，Fig. 2G 是 "WT treated with vehicle (n = 4) or oxaliplatin (n = 4) and IL25KO treated with vehicle (n = 7) or oxaliplatin (n = 7)"。同一批 10 周实验用 5 对 5，16 周加化疗的实验用 4、4、7、7，两组样本量相差近一倍，正文没有解释为什么化疗组要加到 7 只。

Methods 里没有任何一句涉及随机化、盲法与样本量依据。肿瘤计数（Fig. 2D、2H）与肿瘤大小分级（"diameters were smaller than 2 mm"）都是人工判读，判读者是否知晓基因型未写；TUNEL 与 Ki67 的视野选择、免疫荧光阳性细胞计数同样没有盲法说明。在 n = 4 与 n = 5 的规模上，非盲法的人工计数足以产生方向一致的偏差。

还有一处结构性的缺失：IL25KO 是全身敲除（"The IL25 gene knockout (IL25KO) mice with C57BL/6J genetic background were acquired from the model animal research center of Nanjing University"），而 AOM/DSS 是一个炎症驱动的模型。全身敲除同时去掉了肿瘤细胞内的 IL25 与肿瘤微环境（免疫细胞、上皮、基质）里的 IL25。本文所有在体结论都在这一个背景下取得，Methods 里没有骨髓嵌合、没有条件性敲除、也没有把 WT 与 KO 的骨髓互换。这一点在第一遍就该记下，因为它决定了后面"细胞自主"还是"微环境依赖"的归因是否可能。

### 生存分析只有单变量，且中位生存时间没有单位

Fig. 1D 的两个数字是全文人体部分的核心：IL25 高表达组 "n = 15; median = 19.76"，低表达组 "n = 34; median = 38.65; p = 0.0133"。Methods 的 "Statistical Analysis" 一节写 "Survival curves were plotted using the Kaplan–Meier method and compared using the log-rank test on GraphPad Prism 8.0 software"。

`median = 19.76` 的 19.76 是什么单位，图注与正文都没有写，从上下文推测应为月。全文没有报告风险比与 95% 置信区间，没有多变量 Cox，也没有交代这 49 例的分期构成——而正文明确写 "in Stage IV patients"，若 49 例全是 IV 期，与 Methods 里"49 例有生存信息的 CRC"这一更宽泛的表述不符；若只有部分为 IV 期，那么亚组分析的分母远小于 49，p = 0.0133 是在一个更小的样本上得到的，且没有任何多重比较校正。

同一节还写 "The relationships between IL25 expression and clinicopathological characteristics were determined using the chi-square test"。分期是有序变量（I 到 IV），用卡方检验处理有序分类会损失信息；同时连续变量（如年龄）如何二分、二分点在哪里，正文没有交代。

### 无法核实（需补充材料）

AOM 给药日、DSS 浓度与轮次间隔的最终版本；123 例与 74 例、49 例三者之间的关系与去重规则；组织芯片的临床注释来源、随访截尾日期与分期构成；高/低表达的 IHC 阈值（正文写 "IHC-Score >6"，而肿瘤组均值仅 4.608）如何与分组一致；胆固醇的实际检测试剂与方法；三个 GEO 数据集的分组规则、平台、样本量与 GSEA 参数；动物随机化、盲法与样本量依据；16 周化疗组扩增到 7 只的理由；是否有骨髓嵌合或条件性敲除；ABCC2/ABCC5 的外排功能实验。以上在正文与可见补充材料说明中均未给出，本批判无法核实。

DeepSeek
