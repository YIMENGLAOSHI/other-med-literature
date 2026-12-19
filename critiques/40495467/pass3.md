# 扩散张量成像用于勾画胶质母细胞瘤放疗靶区边界的探索（*Journal of Medical Imaging and Radiation Oncology*，2025）
证据基础：全文（*Journal of Medical Imaging and Radiation Oncology*，2025；DOI: 10.1111/1754-9485.13873，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 表 1 里 MGMT/TERT 的例数在正文是 32、在表里是 31

`## General Information` 写「a total of 32 individuals had available information on both MGMT promoter methylation and TERT mutation」，表 1 的对应行却是「MGMT/TERT n = 31」，其下两行「UmMGMT & TERT‐mt 14 (45.2%)」与「Else 17 (54.8)」相加为 31。同一段前面还写「MGMT promoter methylation status was observed in 32 patients. Similarly, TERT mutation status was identified in another set of 32 patients」，两个 32 与交集 31 之间的关系没有解释：是有 1 例 MGMT 与 TERT 各自可查但无法配对，还是单纯写错？

表 1 另有几处格式问题会妨碍阅读：「Else 17 (54.8)」缺少百分号；「Ki‐67 (%) 30 (20.50)」只有一个括号内数字，既不像「中位数（四分位间距）」的两个数，也不像极差，而正文写「The median value for Ki‐67 was determined to be 30%」，括号里的 20.50 因此没有定义；「UmMGMT」是全文唯一一次出现的缩写，没有展开。这些数字是分子亚组分析的基础，亚组人数从 31 变成 32 会改变后面每一个 P 值的分母。

### 图注缺样本量、缺误差定义，还有一处子图编号写错

Figure 2 的图注是「Variation of DTI and DWI parameters at different distances from the margin of the surgical cavity. (A) ADC, (B) rADC, (C) FA, (D) rFA. STR vs. GTR: (E) ADC, (F) rADC, (G) FA, (H) rFA. Statistical significance was denoted by *」。它没有给出每个子图的 n，没有说明误差棒是标准差还是标准误，也没有说明星号对应的检验与校正方式。Figure 3 与 Figure 4 同样只写「ns, no statistical significance」与「*, statistical significance」。

Figure 4 的图注写「no statistically significant differences were observed for other comparisons (Figure 4B–DF)」，子图编号应为 4B–4D 与 4F，写成「B–DF」是明显的笔误，而这一处正是用来指认「其余比较均不显著」的，编号错了读者无法确认到底排除了哪几个子图。

Figure 1 的图注有一句「The small words on the figure are the actual measurements.」这在方法学图注里几乎不提供信息：读者需要知道的是每个 ROI 的面积、扩张方向、对照点的位置，而不是「图上的小字是实测值」。Figure 5F 的说明是「the green circle represents the initial radiotherapy target volume and the red circle indicates the location of recurrence」，这是全文唯一一处把靶区与复发灶画在同一张图上的地方，却没有给出两者的空间距离。

### 统计段列出的方法与实际做的分析不一致

`## Statistical Analysis` 列了四类检验与两个软件包：「the 'stats' package, 'car' package, and 'cmprsk' package for statistical analysis as well as the 'ggplot2' package for visualisation」。其中 cmprsk 是竞争风险分析的专用包，而全文没有任何竞争风险模型，也没有生存分析；本研究既没有报告随访时间，也没有报告死亡或删失。

同一段还列出「independent samples and paired samples t-tests」。配对 t 检验在本文中应当用于「同一患者的 ROI 与其对侧对照」或「同一患者的相邻距离」，但正文从未说明哪一组比较用的是配对、哪一组用的是独立样本。0 至 3 cm 的四个距离来自同一患者，若四个距离分别与同一个对照比较，应使用配对设计并做多重比较校正；若按 STR/GTR 分组比较，则是独立样本。两种设计在文中被同一种「p < 0.05」的写法覆盖。

`## Statistical Analysis` 开头写「the Shapiro–Wilk normality test to assess normal distribution」，但后文没有一处说明哪些变量通过了、哪些未通过，也没有说明「根据分布选择检验」的具体对应关系，读者无法复现每一次检验的选择。

### 影像采集与后处理的参数够写方法，但关键的一步只写了一个动词

`## DTI Data Processing and Measurement` 的采集参数相当完整：Philips 3.0 T、单次激发 EPI、13 个扩散方向、TR 2776 ms、TE 60 ms、矩阵 128×128、FOV 224 mm、NEX 1、b 值 0 与 1000 s/mm²、ROI 面积 20±2 mm²、排除囊变出血坏死钙化与解剖屏障。这一段在同类文章中属于写得好的。

但从「测量」到「靶区」之间最关键的一步只写了一个动词：「ROI 被均匀外扩 1 cm」。用什么工具外扩（工作站自带、MIM、还是手工描画）、外扩的三维还是二维（只在轴位层面内扩张，还是包含 Z 轴）、遇到脑室与颅骨时是否截断、不同患者的手术腔形状差异如何处理，全部没有说。以 Figure 1 为例，图注说「the small words on the figure are the actual measurements」，说明作者是在图上手工标注距离的，这种做法的重复性（同一患者两次测量的一致性、两位测量者之间的一致性）没有任何报告。

13 个扩散方向这一参数也值得单列。FA 图与纤维束方向的可靠性随方向数增加而提高，沿纤维束方向扩张 ROI 这一操作依赖的正是纤维束走向的准确性。文中没有报告该序列在各向异性区域的信噪比，也没有报告纤维束追踪是否成功（是否出现中断、是否在瘤周水肿区失效）。

### 伦理、样本量与随访三项在方法段都没有落点

`## Ethics Statement` 写「The study was approved by the Ethics Committee of the Second Hospital of Hebei Medical University and conducted in accordance with the ethical standards specified in the Helsinki Declaration (2013 revision in Brazil)」，没有批准号，也没有说明回顾性使用影像与病理资料时是否豁免知情同意。

全文没有样本量估算。41 例是「能收集到的例数」，不是「为检验某个效应量所需的例数」；而文章的核心比较（STR 17 例对 GTR 24 例、MGMT 14 例对 18 例、复发 10 例的对侧对照）都在小样本区间。没有样本量依据，就无法判断「不显著」是「没有差异」还是「没有把握」。

随访信息同样缺失。`## General Information` 只写纳入时间为 2017 年 8 月至 2022 年 6 月，没有写随访截止时间、中位随访时长、41 例中 8 例未复发者的随访是否足以排除复发。`## Data Availability Statement` 写「available on request from the corresponding author. The data are not publicly available due to privacy or ethical restrictions」，这一表述在规范上可以接受，但没有说明共享的是 ROI 坐标、测量值还是原始 DICOM。

### 术语与拼写：几处出现在关键位置

`## General Information` 列举影像序列为「T1WI, T2WI/Fliar, T1‐weighted, and DTI」：T1WI 与 T1‐weighted 是同一序列的两种写法，被并列成两项；「Fliar」应为 FLAIR。`## Discussion` 写「fluorine‐18‐fluoroethyltyrosine positron emission tomography (FET‐PET)」，同位素与示踪剂名称的连写方式不规范。

Figure 2 与 Figure 3 的图注标题都是「Variation of DTI and DWI parameters...」，而全文测的是 DTI 衍生的 ADC 与 FA，DWI 只在引言里作为 DTI 的前身出现一次。把 DTI 与 DWI 并列写进图注，会让读者以为另有一组 DWI 数据。

全文的拼写体系混用英式与美式：「tumour」「tumoural」与「tumor」并存（`## General Information` 写「Tumour Recurrence」，`## Discussion` 写「tumor infiltration」），「haemorrhage」与「hemorrhage」并存。这类差异本身不影响结论，但与「Fliar」「B–DF」放在一起，反映的是校对环节的缺失。

参考文献在文本中仅存标题，没有作者、期刊与年份；正文提到「Fei et al. conducted a retrospective analysis」，没有编号，读者无法定位到具体条目。这段对他研究的描述长达十余行（GTV、CTV1、CTV2、60 Gy/30 fx、CTV2 剂量未说明），篇幅超过本文对自己的方法描述，且没有一句说明该研究的结论与本研究的关系。

## 版本与同行评审状态

所据文本为 PMC 正文 HTML，不是出版方 PDF 排版版，没有页码也没有期刊页眉页脚，因此无法从版式判断这是出版方定稿还是接收后尚未排版的稿件。正文没有交代期刊采用何种同行评审类型（开放评审、单盲或双盲），也没有致谢审稿人的段落，评审方式无法核实。全文未见预印本标识，未见勘误、更正或版本更新的说明；伦理声明未给批准号，无法据此核对版本。参考文献仅存标题，也无法据以判断是否存在后续更正。上述各项均无法核实。

DeepSeek
