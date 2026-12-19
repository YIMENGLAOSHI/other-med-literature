# 扩散张量成像用于勾画胶质母细胞瘤放疗靶区边界的探索（*Journal of Medical Imaging and Radiation Oncology*，2025）
证据基础：全文（*Journal of Medical Imaging and Radiation Oncology*，2025；DOI: 10.1111/1754-9485.13873，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 核心结论「3 cm 处比值接近 1」在全文没有任何一个数值

摘要写「The rADC and rFA ratio approach 1 at a distance of 3 cm beyond the cavity」，`## Variation Trends of DTI Parameters at Different Distances From the Surgical Cavity` 写「There was no difference between ADC3cm and the control group, while rADC3cm was close to 1」「There was no difference between FA3cm and the control group, while rFA3cm was close to 1」。`## Discussion` 的总结句是「Both ADC and FA parameters deviate from those observed in normal tissue beyond 2 cm outside the surgical cavity but converge towards similarity with normal tissue at 3 cm」。

这些句子是全文论证的支点，但没有一句给出数字：rADC3cm 是 1.03 还是 1.28，rFA3cm 是 0.96 还是 0.82，ADC 与 FA 在 0、1、2 cm 处各是多少，全部不在正文里。Figure 2 的图注只写「Statistical significance was denoted by *」，没有坐标轴数值、没有 n、没有误差定义。读者既不能判断「接近 1」离 1 有多远，也不能判断 2 cm 与 3 cm 之间的差异有多大。

「no difference」这一表述也需要具体化。它在此处的含义是「检验未达显著」，而不是「差异小于某个预设界值」。以 41 例的样本量，若 rADC3cm 与 1 之差为 0.15 而标准差为 0.4，配对检验几乎不可能显著，但这个 0.15 在临床上恰好对应「仍有 15% 的信号异常」。把「不显著」写成「与正常组织无异」，再据此推出「浸润边界在 3 cm 处」，是拿阴性结果当阳性证据。

### ROI 外扩的几何定义不清，ADC 与 FA 测的不是同一块组织

`## DTI Data Processing and Measurement` 写「In ADC maps, each ROI was uniformly expanded by 1 cm to form ROI1cm, 2 cm for ROI2cm, and 3 cm for ROI3cm. Similarly, in FA maps, each ROI was expanded by 1 cm along the direction of white matter fibre tracts to create ROI1cm, 2 cm for ROI2cm, and 3 cm for ROI3cm」。

这里有两个未定义之处。第一，几何形式：「expanded by 1 cm」是把 ROI 放大为一个半径为原半径加 1 cm 的实心区域，还是生成一个宽 1 cm 的环形带？若是实心区域，则 ROI3cm 完整包含 ROI2cm 与 ROI1cm，三次测量的组织高度重叠，把三者当作三个独立观测做组间比较会低估方差；若是环形带，则应写明如何界定内外边界。第二，ADC 与 FA 的外扩方式不同：ADC 是「uniformly」全向扩张，FA 是「along the direction of white matter fibre tracts」沿纤维束方向扩张。两种扩张产生的采样体积在形状与组织构成上都不同，因此 rADC3cm 与 rFA3cm 所指的「3 cm 处」并不是同一个解剖位置。全文却把它们并列为「两者都在 3 cm 处趋近正常」。

### 「随机选取三个手术腔」与实际操作不符，层面位置也未交代

方法写「Randomly select three operative cavities from the axial ADC and FA maps. Subsequently, randomly select a ROI at the margin of each operative cavity ... to obtain a total of three ROIs」。每位患者只有一处手术腔，「三个手术腔」在解剖上不存在。后文又写「The ADC and FA values from the ROIs in the three different axial images are averaged」，说明实际做法是在三个轴位层面上各取一个 ROI，而非三个手术腔。

这一处用词混淆带来实际后果：三个轴位层面是如何选定的？是否穿过瘤床最大径？是否包含脑室旁或皮质下区域？「随机」在影像采样里通常意味着系统抽样或按固定解剖标志定位，而不是任意挑选。若三个层面在患者之间的位置不一致，则同一个「1 cm」在不同患者可能落在白质、皮质或脑室旁，而这些区域的 ADC 与 FA 正常值差别很大——作者自己也承认「the standard thresholds for ADC and FA values vary across different anatomical locations」。

### 同一患者的四个距离用独立样本检验，三个 ROI 平均后只算一个观测

每例患者在同一张 ADC 与 FA 图上测得 0、1、2、3 cm 四个距离的值，另加一个对侧正常对照，这五个数值来自同一人、同一次扫描，属于重复测量结构。`## Statistical Analysis` 列出的是「independent samples and paired samples t-tests, Mann–Whitney U test ... Kruskal–Wallis test」，没有重复测量方差分析、没有线性混合模型、也没有对四个距离的多重比较做校正。

后果有两层。其一是相关性被忽略：同一患者的 rADC0cm 与 rADC1cm 高度相关，把它们当作独立两组的观测做比较，标准误会低估，P 值会偏小。其二是三个 ROI 的处理：文中写「The average values of ADC and FA were measured across all ROIs」，即三个层面先平均再进入检验，这样做避免了伪重复，但也把层面内的变异抹掉了，无法判断「3 cm 处已正常」是三个层面都正常，还是两个正常一个异常被平均掉了。

`## Variation Trends of DTI Parameters at Different Distances From the Surgical Cavity` 写「Statistically significant differences were observed at different distances」，但用的是哪种检验、比的是哪几对、P 值是多少，一句都没有。这类「距离效应」的分析，正确做法是把距离作为组内因子做重复测量方差分析，并报告距离×分组的交互。

### 全切与次全切的比较没有校正任何与残留体积相关的因素

`## Variation Trends of DTI Parameters at Different Distances From the Surgical Cavity` 报告：手术腔边缘与 2 cm 处，STR 组的 ADC 与 rADC 高于 GTR 组；1 cm 与 2 cm 处，STR 组的 FA 与 rFA 低于 GTR 组（`## Results` 一律以 p < 0.05 表述，未给具体值）。结论是「patients with subtotal resection have more tumour infiltration in the corresponding location」。

这个推论至少有三个未处理的竞争者。第一，STR 组的定义就是有残留强化病灶，测量点若落在残留病灶或其周边，ADC 升高可以来自肿瘤本身，也可以来自术后囊变、坏死或水肿，而作者在选择 ROI 时只写了「avoiding evident cystic tissues, haemorrhage, necrosis, calcification, and anatomical barriers」，对「残留肿瘤」没有单独规定。第二，两组的手术腔体积必然不同，而「腔边缘外 1 cm」在不同大小的腔上落在不同解剖位置；腔体积未作为协变量。第三，术后时间未报告：术后早期的血液产物、含铁血黄素与血管源性水肿都会压低 FA、抬高 ADC，若两组的 MRI 距手术时间不同（GTR 与 STR 的手术时长与住院日通常不同），组间差异可以完全由时间差解释。

### 分子分型的亚组比较在十余次检验中取了两个阳性结果

`## Variation Trends of DTI Parameters at Different Distances From the Surgical Cavity for Distinct Molecular Fractions` 报告了两处显著：1 cm 处 rADC 在 MGMT 非甲基化组高于甲基化组（p = 0.027），1 cm 处 rADC 在「MGMT 非甲基化合并 TERT 突变」组高于其他组（p = 0.023）。同一节还写「no statistically significant differences were observed for other comparisons (Figure 4B–DF)」「there was no statistical difference in FA and rFA values among all groups (Figure 4G,H)」。

按图注，Figure 4 共八个子图，每个子图含四个距离与两组或三组的比较，比较次数在三十次以上。两次 p 值分别为 0.027 与 0.023 的结果，在这个规模下按 Bonferroni 校正（阈值约 0.0017）或 FDR 控制都不会保留。亚组人数也很小：MGMT 组 14 例对 18 例，MGMT/TERT 组 14 例对 17 例（表 1）。以这样的样本量，两个距离上的两个指标各出现一次边缘显著，更可能是多重比较的产物。

同一节还有一个内部矛盾需要指出：`## Discussion` 写「there is no statistically significant difference between different molecular subtypes and high/low Ki‐67 index groups」，紧接着又写这些亚型「demonstrate higher rADC ratios and lower rFA ratios across various ranges ... This suggests that tumours of these molecular subtypes have a greater extent of infiltration, necessitating a wider expansion」。前一句是对自己数据的否定，后一句仍以肯定语气给出临床建议。

### 无法核实（需补充材料）

rADC 与 rFA 在 0、1、2、3 cm 处的均值、标准差与例数；ADC 与 FA 的绝对值；STR 与 GTR 比较的具体 P 值与效应量；「距离效应」所用的检验与距离×分组交互；ROI 外扩的几何定义（实心或环形）与扩张工具；三个轴位层面的选取规则；每例手术腔体积；MRI 距手术的时间；两组术后放化疗开始时间；41 例中 8 例未复发者的随访时长；边缘与远隔复发 10 例的配对检验设计与每例 ROI 数；假性进展的判定与处理；DTI 的 13 个扩散方向如何支持沿纤维束扩张的可靠性。以上均无法从正文核实。

DeepSeek
