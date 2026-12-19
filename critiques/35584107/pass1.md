# iNOS 对维持大鼠抗日本血吸虫感染的 Th1/Th2 应答与细胞因子/趋化因子产生是必需的（*PLoS Neglected Tropical Diseases*，2022）
证据基础：全文（*PLoS Neglected Tropical Diseases*，2022；DOI: 10.1371/journal.pntd.0010403，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 全文测的是 iNOS 基因型，没有一次一氧化氮的实测

标题、摘要与讨论的落点都是"iNOS-derived NO"，但方法一节从头到尾没有出现任何 NO 定量：没有 Griess 法测血清亚硝酸盐/硝酸盐，没有 NO 荧光探针，没有 iNOS 蛋白 Western blot，也没有精氨酸酶活性的对照。全文能证明的只有"iNOS 基因被 TALENs 敲除的 SD 大鼠与野生型不同"，而"iNOS 缺失导致 NO 减少"这一步是靠前作（"In previous studies, we have confirmed that the expression of iNOS and the levels of NO induced by stimulation of macrophages of rats are significantly higher than those in mice"）承接的。对一篇以 NO 为因果变量的文章，这等于把最关键的中间量留在了引文里。更实际的问题是：iNOS 缺失后，其他 NOS 亚型与精氨酸酶通路都可能代偿，没有 NO 与精氨酸酶的实测，就无法排除"表型来自精氨酸代谢重分配"这一替代解释。作者在末尾承认"using the systemic knockout iNOS gene rat model ... we cannot determine which iNOS-expressing tissues or cell subsets are the primary drivers"，却没有承认连 NO 本身也未被测过。

### 每组 5 只、4 只、9 只交替出现，"repeated twice"与 n 混在一起

各图的分母写法不一致：Fig 1A 与 1D 是"The data are expressed as the mean ± SEM of 5 rats per group"；Fig 1E 的生存是"n = 9 per group"；Fig 2 的图注写"Data shown are means ± SEM and repeated twice with similar results, n = 5 rats per group"；Fig 4G–4H 是"4–5 rats per group"；Fig 6 是"4 rats per group"。这里有两处实质问题。其一，"repeated twice with similar results, n = 5"到底指 5 只还是两次共 10 只，读者无法判断，而这两者的统计功效不同；若每次 5 只、两次结果"similar"，就应当把重复作为随机效应纳入模型，而不是把两次拼成一个 n。其二，蠕虫负荷在 1、4、7 周三个时间点分别比较（Fig 1A），每组 5 只是指每个时间点 5 只还是同一批 5 只反复取材，正文没有写；若是同一批动物，纵向数据就不能用独立样本 t 检验。

### 统计方法与数据结构的匹配问题

方法一节的全部交代只有一句："Significant differences between the two groups were determined using a student's unpaired T-test with Welch's correction or one-way ANOVA or the F-test."这句话同时暴露三个问题。第一，三个检验被并列成"或"，读者不知道哪张图用了哪一个；"F-test"在两组比较里通常指方差齐性检验，把它与 ANOVA 并列成差异检验，术语上不成立。第二，全文的核心设计是"基因型 × 时间"两因素结构（0、1、4、7、12 周 × WT/KO），正确做法是两因素方差分析或混合效应模型加交互项，而本文对每个时间点单独做两组检验，既无法检验"iNOS 缺失是否改变了时间曲线"这一真正的问题，也让时间点数的多重比较完全失控。第三，血清用"rat 14 plex cytokine kit"一次测了 TNF-α、IL-1β、IL-6、IFN-γ、IL-4、IL-5、IL-2、IL-13、IL-10 等九个可检出指标，五个时间点各比较一次，累计四十余次检验，正文没有做任何多重比较校正，也没有说明哪些是预设的主要终点。

### 蠕虫负荷用"百分比"表示，分母从未交代

Fig 1A 的纵轴与图注都写"Percentage worm load collected from hepatic portal vein infusion"，正文写"was greater by about 1.5-fold at week 1 (P<0.05) and 3-fold at week 7 post-infection (P<0.01)"。"百分比"的分母是什么——灌注回收率（回收虫数/感染尾蚴数）还是相对 WT 的比值——正文没有定义；两种分母下"1.5 倍"的含义完全不同。以 200 条尾蚴感染计，若百分比指回收率，则 3 倍差意味着绝对虫数差了数十条，这是可以讨论生物学意义的量；若指相对 WT 的归一化值，则绝对负荷被隐藏，读者无法判断 KO 组究竟回收了多少条虫。同一段的第 4 周比较还给出"no significant difference (P>0.05)"，随后却写"The results suggest that iNOS in rats promotes the elimination of S. japonicum, particularly after 4 weeks post-infection"——用一次不显著的比较来支撑"4 周后尤其明显"，方向上是把阴性结果当成了支持性证据。

### 生存曲线只画了，没有检验

Fig 1E 给的是"Percentage survival of WT and iNOS-KO rats following a high dose (1000 cercariae) infection of S. japonicum. n = 9 per group"，正文写"100% of animals succumbed between days 11–34 post-infection, while no mortality was observed in the WT control group during this period"。两组生存曲线完全分离、每组 9 只，这是全文最强的表型，但正文与图注都没有给出 log-rank 或 Cox 检验的 P 值，也没有中位生存时间。既然方法一节声称用了 SPSS 19，这类检验是现成的；缺一个 P 值，读者只能凭肉眼判断分离程度。此外，生存实验用的是 1000 条尾蚴，而免疫学指标几乎都用 200 条尾蚴，两条剂量线之间的表型是否同源，正文没有讨论。

### 肺肉芽肿模型用"既往已描述"替代了本应展示的数据

`iNOS also participates in promoting pulmonary granuloma associated fibrotic processes, but not inflammation, in wild type rats` 一节写"We have described previously that there were no significant differences in granuloma size in both genotypes of animals on days 7 and 14 post-challenge, although the KO rats displayed a non-significant, slight decrease."肉芽肿大小是本模型的核心表型之一，"无显著差异"这一结论却只以自引支撑，没有给出本文的测量值、测量方法与 n。同一节把 15,000 枚虫卵经尾静脉注入肺部，只取第 7 与第 14 天两个时点、每组 4 只，却要据此判断"iNOS 在急性期抑制纤维化、在慢性期促进纤维化"这一双向结论；两个时点、每组 4 只，不足以刻画一条双向曲线。

### 无法核实（需补充材料）

iNOS 敲除的基因型鉴定与蛋白/NO 缺失验证；血清亚硝酸盐与精氨酸酶活性；每图每组的实际动物数与"repeated twice"的具体含义；蠕虫负荷百分比的分母；生存曲线的检验方法与中位生存时间；肺肉芽肿大小的实测数据；组织学定量（IOD）是否盲法、由几人判读；虫卵产量与活力的计数；SWA 刺激的阳性对照。以上信息在正文与可见补充材料中均未给出。

DeepSeek
