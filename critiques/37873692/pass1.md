# BTRC 作为 ATGL 的 E3 连接酶在肝脂肪变中的作用（*Journal of Molecular Cell Biology*，2024）
证据基础：全文（*Journal of Molecular Cell Biology*，2024；DOI: 10.1093/jmcb/mjad064，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 人体肝组织的"脂肪变"从头到尾没有定义

Figure 1 图注给出胆管癌患者「n = 3 samples/group」、肝癌患者「n = 11 samples/group」，分组标签只有"hepatic steatosis"与"non-hepatic steatosis"两档，但全文找不到任何一处交代脂肪变的判定依据：既没有组织学分级（大泡性/小泡性、受累面积百分比、NAS 评分），也没有影像或实验室依据，更没有说明是病理报告的原结论还是作者重新阅片。同一个自变量在三类样本里含义漂移得更厉害：胆管癌组取的是肿瘤组织本身，肝癌组取的是癌旁肝组织，而癌旁组织的水肿、炎症与受压程度与远端肝实质并不可比。合并症信息（BMI、糖尿病、饮酒、降脂药）一项未列，而这些恰恰是肝内甘油三酯含量最强的决定因素。在这套设计下，"脂肪变肝内 ATGL 蛋白降低"只能算一个未经混杂控制的观察，而摘要把它写成"ATGL protein levels were decreased in the liver tissues of … patients with hepatic steatosis"，把一个 n=3 的 IHC 观察升格为疾病相关的事实。

### "自然肥胖小鼠"是体重两端的极端表型对照，不是肥胖模型

正文写「The most obese mice were selected for the hepatic steatosis group (38.16 ± 0.12 g), while the mice with average body weight were selected for the control group (30.44 ± 0.44 g)」。这句话说明分组变量是体重排序的上下端，而非任何脂肪变指标；38.16 g 这一组是否真的存在肝脂肪变，全文没有任何组织学证据支持，Figure 1C 只展示了 ATGL 的 IHC 结果。"hepatic steatosis group"这个命名因此是先验假设，不是测量结论。极端表型取样还会系统性放大组间差异：既然挑的是最重与最平均的个体，任何与体重共变的指标（ATGL、BTRC、炎症、胰岛素敏感性）都会呈现夸大的落差，而 n=6 的样本量不足以分辨这种放大。作者用这批小鼠"排除高脂饮食本身的影响"，实际上换进来的混杂是肥胖程度与遗传背景的极端化。

### 三对 qRT-PCR 引物是同一对序列，BTRC/FBW5/FBW7 的 mRNA 数据不可解释

方法部分列出的引物为「BTRC, 5′-GGAGAAGACTTTGACCAGCG-3′ and 5′-CTTTGGAATTCGAGTCGAGC-3′; FB5, 5′-GGAGAAGACTTTGACCAGCG-3′ and 5′-CTTTGGAATTCGAGTCGAGC-3′; and FB7, 5′-GGAGAAGACTTTGACCAGCG-3′ and 5′-CTTTGGAATTCGAGTCGAGC-3′」——三个不同基因共用完全相同的上下游序列。这在物理上不可能同时对三个靶标特异，最可能的解释是排版时复制粘贴出错，但在错误被澄清之前，Figure 3D（FBW5）与 Figure 3E（BTRC）这两幅"BTRC 而非 FBW5 在脂肪变中上调"的关键筛选图就失去了可归属性，而"选 BTRC 而不是 FBW5"正是全文立论的第一个岔路口。同一段落还写「40 cycles of denaturation at 94°C for 5 min」：每循环 5 分钟变性在任何商品化聚合酶上都会导致失活，正确值应为数秒级；扩增程序亦未给退火温度的依据、未给熔解曲线、未给扩增效率。更根本的是，qRT-PCR 一节没有提内参基因，没有说明相对定量算法（2^-ΔΔCt 或标准曲线），因此 Figure 1E、Figure 1H、Figure 3D、Figure 3E 四组 mRNA 数据的归一化方式完全无法追溯。

### 泛素化"位点"的定位只用了蛋白丰度这一种读出

Figure 5I–K 的思路是：把 ATGL 切成 1–178 与 179–504 两段找泛素化区域，再把 patatin 结构域内及邻近的八个赖氨酸（Lys6、Lys68、Lys74、Lys78、Lys92、Lys100、Lys135、Lys179）逐一突变为精氨酸，看哪一个能抵抗 BTRC 引起的降解。Figure 5J 用 myc 标签 IP 后 blot 泛素，尚能说明片段被修饰；但 Figure 5K 的全部读出是 ATGL 的 western 条带强度，也就是蛋白丰度，而不是该位点上的泛素链。蛋白丰度回升可以由三种完全不同的原因造成：该赖氨酸确是受体位点、突变改变了蛋白构象使 BTRC 无法识别、或突变提高了蛋白本身的稳定性。三者用现有数据无法区分。要坐实"predominantly at the lysine 135 residue"，至少需要 K135-only（其余位点全部突变、只留 135）构建、K135R 背景下的泛素化 blot、以及质谱对泛素化肽段的直接鉴定，三者本文一项未做。八个单突变体也无重复次数标注，Figure 5K 图注只写"the indicated plasmids"。

### 在体敲低实验的终点太软，且没有把效应回接到 ATGL

Figure 6 的在体部分为：高脂饲料 6 周造成脂肪变，尾静脉注射 shAd-BTRC 或 shAd-Vector（1 × 10^9 pfu/只，n = 5），3 周后取材。结局只有三项——Oil Red O 染色的直观图、肝内 TAG 含量、ATGL 与 BTRC 的 western。缺的是：血清 ALT/AST 等肝损伤指标、脂肪变面积或 NAS 的定量评分、肝重/体重比、以及任何炎症或纤维化读数。Supplementary Figure S3 还显示「plasma FFA and TAG levels were not significantly changed」，即肝内 TAG 下降并未反映到循环脂质，这既可能说明效应局限在肝内，也可能说明 3 周的干预窗口太短。更关键的是因果链在体内没有闭合：体外用 BTRC 与 ATGL 共表达做了回补（Figure 6A–F），体内却未做"BTRC 敲低 + ATGL 同时敲低"的抵消实验，因此"BTRC 敲低改善脂肪变"这一表型是否经由 ATGL，在体内仍是推断。摘要写「adenovirus-mediated knockdown of BTRC ameliorated steatosis in HFD-fed mouse livers … via upregulating the ATGL level」，这个 via 在体内没有对应实验。

### 无法核实（需补充材料）

人体样本的脂肪变判定标准与阅片方式；胆管癌 3 例与肝癌 11 例的 BMI、糖尿病、饮酒与用药；"自然肥胖"组肝组织是否存在脂肪变的组织学证据；qRT-PCR 的内参基因、扩增效率与相对定量算法；三对引物是否为排版错误及更正后的序列；八个 ATGL 点突变体的独立实验次数；shAd-BTRC 的敲低效率验证（正文只写"在 Hepa1-6 细胞以 MOI 10 验证"，未给肝脏内的验证数据）；小鼠随机化、盲法、剔除标准与伦理批准编号；统计软件与版本。以上正文与可见补充材料均未提供，本批判无法核实。

DeepSeek
