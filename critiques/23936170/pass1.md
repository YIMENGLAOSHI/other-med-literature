# 成骨细胞 miR-17 通过增强 HIF-1α 部分促进造血干祖细胞扩增（*PLoS ONE*，2013）
证据基础：全文（*PLoS ONE*，2013；DOI: 10.1371/journal.pone.0070232）

## 第一遍：研究方法与统计

### 六个复孔被当成六例生物学重复

Table 2 与 Fig. 2A 的每个数值后面都跟着 "n = 6"，但这六个数字来自同一批 FBMOB-hTERT 细胞与同一份脐血 CD34⁺ 细胞。全文没有一处交代用过几份脐血、几名供者；样本来源被一句 "Human CB samples were obtained as described previously" 推给了 2007 年的旧文。共培养体系里处理因素加在基质细胞层上，读数却取自造血细胞，真正独立的实验单位应是"一次脐血—一次转染—一次共培养"，而不是六孔板里的六个孔。以孔为 n 做 t 检验，标准误按根号六缩小，t 值被系统性放大。Table 2 中 17/OE 与 CTRL 的 CD34⁺CD38⁻ 扩增倍数为 24.21±3.05 对 18.45±2.31，差值 5.76、合并标准差约 2.7；若 n 实际只有一到两份脐血，这条差异立刻退回不显著。

### 四类终点乘四个时点却只做两两 t 检验

LTC-IC 一节在第 5、6、7、8 周各测一次，每次又分别统计 total CFC、CFU-Mix、CFU-E 与 BFU-E 四类集落，处理组还分 17/OE 与 17/KD 两支。全篇唯一的统计方法描述是 "Statistical comparisons were performed using a two-tailed Student's t-test"，没有方差分析，没有多重比较校正，也没有把时间当作重复测量处理。作者在讨论中自陈只有共培养满 8 周才达到显著，第 5 至 7 周只是 "a trend"，这恰好是反复检验后挑出显著时点的典型形态。八个时点与终点组合里出现一两个 P<0.05，在 α=0.05 下本身就在期望假阳性的范围内。

### 永生化的单克隆承担了全部结论

FBMOB-hTERT 是作者 2007 年用 hTERT 转导建立的一个克隆，本文所有"成骨细胞 miR-17"的命题都落在这一株细胞、四例肝血管瘤组织与若干份脐血上。单克隆意味着该株的 miR-17 基线、HIF-1α 反应性与成骨分化程度都是这一个克隆的属性，而不是"成骨细胞"这一类细胞的属性。作者确实补了原代 BMSC 的对照（Fig. 4D），但只报了 HIF-1α 转录上调，没有再重复扩增、LTC-IC 与移植三项主实验。因此摘要里的 "osteoblastic miR-17" 更准确的读法是"这一株成骨样细胞中的 miR-17"。

### 扩增倍数是相对值，缺绝对数与回收率

Table 2 的读数是 "fold increase compared with the initial number of cells (2.0×10⁴/well)"，即 14 天后各类细胞相对起始的倍数。倍数天然把分母消掉，读者看不到回收细胞总数、看不到流式采集的绝对事件数，也看不到 17/KD 组的总细胞数反而是三组最高（86.29 对 82.13）。总细胞不降而 CD34⁺ 降，说明处理改变的是群体构成而不是总产出；这与 "support hematopoietic expansion" 这一措辞的方向并不完全一致，作者没有对这处张力作任何说明。

### 二次移植的分组单位与统计对象错位

二次移植写 "The BMs of six mice from the two groups were transplanted into eight recipients"，六只原代小鼠的骨髓分给八只受体，随后以 P = 0.026 比较两组。文中既没说明一只供体对应几只受体，也没说明统计时以供体还是受体为单位：若以受体为 n，同源骨髓被重复计数，独立性不成立；若以供体为 n，则每组只有三只。作者在后文加了 "Although only a limited number of secondary recipients have been analyzed" 这一限定，但摘要与结论都没有把这条限定带上去。

### 3′UTR 报告基因的阴性结果被读成启动子无关

Fig. 4E 把 HIF-1α 的 3′UTR 接到 pGL3 上，结果是 "The luciferase activities were not significantly decreased in 17/OE cells compared with that in CTRL cells"。这是一个诚实的阴性结果，说明 miR-17 不经 3′UTR 直接压制 HIF-1α。但讨论据此写 "appears to be promoter-independent in FBMOB-hTERT"：3′UTR 报告载体既不含启动子，也不含内含子与远端增强子，它对"是否启动子依赖"作不出任何判断。阴性结果被赋予了一个它承载不了的推论，而真正需要的启动子—荧光素酶实验并未做。

### CD34⁺ 纯度只有八成到九成

Methods 写 "The purity of CD34+ cells was about 80%–90%, as determined by flow cytometry (FCM)"，即每孔 2.0×10⁴ 个"CD34⁺ 细胞"里有一到两成是其他细胞。这一句本身是诚实的，但它影响两处推论：其一，扩增倍数以这 2.0×10⁴ 为分母，若各次分选的纯度在 80% 与 90% 之间浮动，分母本身的变异就有十个百分点量级，而全文没有报告每次分选的实际纯度；其二，共培养中"CD34⁺ 细胞与基质细胞接触"这一机制解释，在含两成非 CD34⁺ 细胞（其中可能包括单核细胞与血小板碎片）的条件下不再纯粹。作者用 "about" 一词带过，未给分布，也未做纯度与扩增倍数的相关性分析。

### 移植实验的设计要素几乎全缺

Methods 给出 8 周龄 NOD/SCID、3.5 Gy 亚致死照射、静脉注射 5.0×10⁴ 个共培养后的 CD34⁺ 细胞、12 周取材，这些是可复现的骨架。缺的是动物性别、每组例数的依据、分组是否随机、流式分析是否盲法、饲养与感染监控，以及人源细胞植入判定阈值（"over 0.72%"）的来源。3.5 Gy 在不同批次 NOD/SCID 上的植入窗口差异很大，文中没有说明四组小鼠是否同批一次实验完成，跨批比较因此无法排除批次效应。

### 无法核实（需补充材料）

脐血供者数量与每份脐血对应的复孔数；17/OE 与 17/KD 的效率具体倍数；LTC-IC 各时点的原始集落计数；二次移植中供体与受体的对应关系；HIF1α/KD 的敲低效率定量；小鼠实验的伦理批号与分组记录；"MiR-17 is also endogenously expressed in cord blood (CB) CD34+ cells (data not shown)" 所指的原始图——正文与图注均未提供，本批判无法核实。

DeepSeek
