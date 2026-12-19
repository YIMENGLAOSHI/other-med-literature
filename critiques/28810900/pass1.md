# 无聚合物双药物洗脱支架的猪模型评价（*BMC Cardiovascular Disorders*，2017）
证据基础：全文（*BMC Cardiovascular Disorders*，2017；DOI: 10.1186/s12872-017-0654-7）

## 第一遍：研究方法与统计

### 160 支支架在 Table 1 里只剩 140 支

Methods 写 "A total 160 stents ... were randomly implanted ... in 80 pigs"，按 80 头猪、每头两支计正好 160。但 Table 1 逐格相加是：14 天 38 支（BMS 9、PrES 10、SES 9、DDES 10），28 天 34 支（9、9、8、8），90 天 32 支（各 8），191 天 36 支（各 9），合计 140。差的 20 支既未在正文交代去向，也未在 Table 1 的脚注说明是"未纳入分析"。这不是排版问题：每个时间点应 40 支、每型 10 支，表里却是 8–10 支不等，随后所有统计都以这些残缺的格为单位。

### 以支架而不是以猪为统计单位

Statistical analysis 明写 "N represents the number of stents of different types or samples"，Fig. 2 与 Table 3 的 n 也是支架数。每头猪植入两支不同类型支架，同一头猪的两条冠脉共享全身状态（血脂、血糖、炎症水平、抗血小板药物暴露），并不独立。把支架当独立样本，等于把生物学重复降级为技术重复；而且"同一头猪内两支不同支架"的设计本可以做配对比较，作者也确实用了 paired t 检验与 Wilcoxon 符号秩检验，却没有说明配对的是什么——若配对的是同一头猪的两支支架，那么 n 应当是猪数（约 20），不是支架数（约 38）。

### 随机化只有一句"randomly implanted"

分组是 "randomly implanted"，没有随机方法、没有分配隐藏、没有区组。从 Table 1 看，14 天组 SES 在 LAD 只有 2 支、RCA 有 2 支，而 BMS 在 RCA 为 0 支；不同冠脉的流速与管径差异会影响再狭窄，这种不均衡在 n 只有 8–10 支时足以影响结论。全文检索不到 blind/blinded：QCA、OCT、组织学与 SEM 的判读者是否知晓分组，一处也没有交代。

### 时间点在 191 天与 180 天之间摇摆

摘要与 Table 1 用 191 天，QCA 方法段写 "At 14, 28, 90 and 180 days"，组织病理学段写 "14, 28, 90 and 180-days"，分子生物学段也写 180 天，而结果表用 191 day。四舍五入解释不了 11 天的差：动物在 180 天与 191 天取材，内膜增生与内皮化的程度不同。同一篇论文里两个随访终点并存，读者无法确定 QCA 那一列的 n 对应哪一天。

### OCT 的样本量前后矛盾，SEM 每组只有 1 个样本

Methods 写 OCT "n = 7 in each group"，Table 3 的 14 天却是 BMS 8、PrES 9、SES 7、DDES 8，28 天又变成 7、7、7、6。SEM 一节直接写 "(n = 1 for each group)"——每个支架类型、每个时间点只有一条血管做扫描电镜。内皮覆盖是本文的核心命题之一，用 n = 1 的 SEM 图像作定性描述可以，但不能进入任何比较；文中也确实只用它做"可见内皮细胞"的举例，问题在于摘要未标明这一层的证据强度。

### 统计方法并列四种，没有说清用在哪

"one-way ANOVA ... or Kruskal-Wallis rank test"用于组间，"paired t test ... and Wilcoxon's signed-rank test"用于组内与组间，正态性如何判定、用哪种检验判定，均未说明。四个支架类型 × 两个时间点 × 四类终点（RVD、ER、LL、DS%）× 组织学 × 三个分子标志物，累积数十次比较，没有任何多重比较校正；Table 2、3 只逐格给 p 值。主结论所依赖的 p = 0.011 与 p = 0.002 正是这种未校正网格里的一格。

### 死亡动物的归属没有规则

Results 开头写 7 头动物死亡：2 头呼吸衰竭、3 头穿刺点出血、1 头肺炎（71 天）、1 头肠梗阻（180 天），随后一句 "The latter 2 animals were included in the histological analysis"。死于肺炎与肠梗阻的动物，其血管壁处于系统性炎症状态，纳入组织学分析会直接影响新生内膜面积；而死因与支架无关的 5 头被排除在外。纳入与排除的标准既非 ITT 也非 PP，且未说明这些动物的支架是否计入 Table 1 的分母。

DeepSeek
