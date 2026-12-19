# CTSD 的 N-糖基化修饰影响结直肠癌肝转移（*Advanced Science*，2025）
证据基础：全文（*Advanced Science*，2025；DOI: 10.1002/advs.202411740）

## 第一遍：样本、对照与统计

### 配对设计用了非配对检验

糖蛋白质组的主比较是 14 例原发灶与 14 例配对肝转移灶，"paired"在摘要与结果中反复出现。Statistical Analysis 一节写的是 "Mann-Whitney test was performed to identify differential expression glycopeptide"，Mann-Whitney 是非配对秩和检验；如果确实按病人配对，应使用 Wilcoxon 符号秩检验。配对信息的价值在于消掉病人间差异，一旦改用非配对检验，同一病人两处病灶的相关性被丢弃，检验功效下降，且病人的个体差异（糖基化背景、肿瘤分期）被混入组间比较。Methods 里"先做正态性与方差齐性检验，满足则 t 检验，否则非参数检验"的流程，也没有为配对结构留出位置。

### 阈值在同一张图里换了两次

差异糖肽的界值是 |log2 fold change| > .585 且 p < .05（"Identification of Differential Expression N-glycopeptides"一节）。到了 Figure 6，蛋白组 DEP 的界值在 6B 写作 "|log2 fold change| > .585, p < .05"，在 6C 的维恩图里变成 "|log2 fold change| > 0.263, p <0.05"，同时 Methods 说 DEP 用 BH 校正后的 P。三个不同的界值出现在同一张图的相邻两个子图里，候选蛋白的数量与交集因此可以在很宽范围内滑动。作者没有解释 0.263 的来源，也没有给出两套阈值下候选名单的差异。

### 185 个位点里只有 13 个变化，却要支撑一条通路

结果首段给出：139 个 N-糖蛋白、185 个位点、490 条完整糖肽、71 种糖基，其中 46 个位点此前未被 UniProt 收录；相比原发灶，配对肝转移灶中有 13 个位点的修饰水平变化超过 1.5 倍。13/185 是一个很小的比例，且 1.5 倍是作者自定的界值。用一个位点（CTSD N263）从 13 个里被挑出来继续做，选择过程没有说明是先验假设还是数据驱动；若是后者，后续所有功能实验都属于"同一批数据选靶再验证"，需要独立的糖蛋白质组队列才能确认 N263 不是 13 个候选里的偶然胜出者。

### 组织队列与细胞实验之间缺一个 n 的说明

IHC 部分用 "90 CRC tissues and corresponding adjacent normal tissues" 做 CTSD 与 ACADM 评分的 Spearman 相关（Figure 6H）。这 90 例与糖蛋白质组的 14 例是什么关系，文中没有交代：是同一批病人的扩展，还是另一批独立病例？临床特征全部收在 Table S4，正文没有分期、分化、随访信息。细胞与动物实验则只有一句 "Each group underwent 3 independent experiments"，没有说明三次是三次独立转染（生物学重复）还是同一次实验的三个孔（技术重复）。对划痕、Transwell、CCK-8 这类终点，二者的差别决定 P 值的含义。

### 动物分组写了"随机"，但分配由细胞类型决定

Methods 写 "female Balb/c nude mice, aged 4–6 weeks, were randomly assigned to one of 2 groups—CTSD WT group and the CTSD N263Q group—based on the types of implanted cells"。按植入细胞类型分组不是随机化，随机化应发生在"哪只小鼠接受哪种细胞"这一层；这句话的实际意思是"哪组打哪种细胞"是固定的，小鼠被分到哪一组才是随机的。文中没有给每组小鼠数、没有给盲法（肿瘤测量由谁做、是否知道分组），也没有给剔除标准。脾内注射 1×10⁶ 细胞、4 周后计数转移灶，这一模型反映的是门脉播散后的定植，与"肝转移"的完整过程（原发灶侵袭、入血管、定植、生长）不是同一件事。

### 公共数据库分析用错了检验的名字

GEPIA 部分写 "used One–way analysis of variance (ANOVA) to calculating differential expression between tumor (COAD and READ) and normal control"，两组比较却称 one-way ANOVA；GraphPad 部分同样写 "One-way analysis of variance (ANOVA) was used to evaluate the differences in gene expression between the 2 groups"。这可能是笔误，但在方法学描述里，检验名称与比较结构不匹配会让读者无法判断是否做了多重比较校正。生存分析用 GEPIA 的中位数二分与 log-rank，181 例，没有多因素校正，也没有报告 HR 的置信区间。

### 无法核实

14 例配对样本的临床分期与随访；糖肽定量的技术重复次数与缺失值处理；90 例 IHC 队列与 14 例的关系；每组小鼠数；图像采集与评分是否盲法；质谱原始文件（未见于任何公共库）——本文本均无法核实。

DeepSeek
