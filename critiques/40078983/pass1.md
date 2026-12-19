# ICA-qPCR 与 PMA-qPCR 用于完整感染性 H1N1 病毒的快速定量（*Biosafety and Health*，2024）
证据基础：全文（*Biosafety and Health*，2024；DOI: 10.1016/j.bsheal.2024.11.004，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 显著性符号的定义与判定阈值互相拆台

「Statistical analysis」一节写的是：「ANOVA analysis was used to determine statistical significance, with significance levels denoted as * (P < 0.1), ** (P < 0.01), *** (P < 0.005), and **** (P < 0.0001). Results with P values <0.05 were considered significant.」同一段之内，单星号被定义为 P < 0.1，紧接着又宣布只有 P < 0.05 才算显著。于是 Fig. 2A 里标一颗星的比较究竟算不算显著，读者无从判断；如果按前一句执行，那么 0.05 到 0.1 之间的差异被画上了星号，属于把不显著的结果标注成显著。星号体系本身也不标准：三颗星写成 P < 0.005，四颗星写成 P < 0.0001，中间跳过了 0.001 这一最常用的档位，而 0.005 与 0.001 之间恰好是多数读者判断强度的区间。

更麻烦的是检验方法与数据结构不匹配。「ANOVA analysis was used」是全文唯一交代的检验，但本文的比较几乎全是两组之间（感染组对未感染对照、处理组对未处理组），两组比较用方差分析再做事后检验，既没有说明是否校正，也没有说明方差齐性与正态性是否检查过。对于 Ct 值与 GCs 这类计数型数据，方差随均值增大是常态，直接做等方差假设的 ANOVA 会把高滴度组的差异系统性地压低。文中没有出现任何一处非参数检验，也没有出现任何一处对多重比较的处理，而 Fig. 2A、Fig. 3A、Fig. 5 都属于同一批实验内的多组多时间点比较。

### 检出限与定量限被当成同一个量，2.51 GCs 与 10¹–10⁹ 的定量区间无法并存

「RT-qPCR assay demonstrates respectable levels of specificity, sensitivity, and repeatability for H1N1 HA」一节的原句是「The range of quantification was between 101 and 109 GCs, with a detection limit of 2.51 GCs」。定量下限是 10 GCs，检出限却是 2.51 GCs，这在定义上不可能同时成立：低于定量下限的浓度只能报告「检出」，不能给出可信数值，而作者把两者并排写在一句里，说明这两个概念没有被区分。摘要与结论又把这个混淆推到方法学层面——「The quantification limit is 100 CCID50/mL in ICA-qPCR following a 1.5-hour cell absorption or 126 CCID50/mL after a 15-minute incubation」；而结果节「ICA-qPCR is able to quantify intact infectious H1N1 virus titers in a shorter time」里的原句是「The limit of detection for ICA-qPCR was determined to be 100 CCID50/mL after 1.5 h of cell absorption」，同一个 100，在摘要里叫定量限，在结果里叫检出限。

这个区别不是文字游戏。LOD 回答「有没有」，LOQ 回答「有多少」，两者之间通常相差三倍以上，而且 LOQ 必须附带精密度与正确度的实测约束。本文没有交代任何一条限值是如何算出来的：是空白均值加三倍标准差，还是最低可定量标准品反复测定的 RSD 门槛，抑或仅凭稀释系列中最后一次「能扩增出来」的浓度。缺少这一层定义，2,512 CCID50/mL 这个 PMA-qPCR 的定量限就无法与同类方法比较，也无法判断它能否覆盖污水与物体表面的实际浓度范围。

### ICA-qPCR 的读数分不清「吸附在表面」与「进入细胞并释放基因组」

「ICA-qPCR assay」一节的流程是：约 2 × 10⁵ 个 MDCK 细胞加入已感染的 H1N1 病毒，在不同时间点收集上清与细胞，「The entire monolayer of infected cells was washed three times with phosphate buffered saline (PBS) to remove any lingering virus particles」，随后提 RNA、取 500 ng 逆转录、用 HA 引物定量。问题在于，37 °C 下 15 分钟的孵育足以让病毒结合到细胞表面，但结合、内吞、膜融合、基因组释放是四个先后发生的步骤，PBS 洗三次只能去掉未结合的颗粒，去不掉已结合甚至已内吞但尚未融合的颗粒。因此「15 分钟即可定量完整感染性病毒」这一核心结论，实际测到的是「细胞相关病毒 RNA」，其中包含大量进入不了复制周期的死端颗粒。

这一点在数据上有痕迹可循。1.5 小时吸收的回归是 y = 1.047x − 1.471，斜率几乎为 1；15 分钟的回归是 y = 0.8164x − 1.752，斜率明显低于 1，作者只说「although it was weaker than that quantified at 1.5 h」。斜率随吸收时间缩短而下降，正是「结合但未进入」的比例在低滴度端被放大的表现——低滴度样本里能被洗脱的颗粒占比更高，读数被系统性压低。作者没有做任何一步来区分这两类颗粒，例如用酸性甘氨酸缓冲液洗去表面结合病毒、加融合抑制剂对照，或同时测病毒负链 RNA（只有进入并起始复制后才会出现）。没有这层区分，「intact infectious」这个定性就只能理解为「膜完整且能附着」，而不是「能建立感染」。

### 相关性分析的斜率已经偏离 1，却被当作「强相关即可换算」

「PMA-qPCR can be used for the rapid quantification of intact infectious H1N1 virus without cell absorption」一节给出 y = 1.916x − 6.635，r > 0.99；ICA 一侧是 y = 1.047x − 1.471。PMA 的斜率接近 2，意味着 CCID50 每升高一个数量级，qPCR 读数升高接近两个数量级，这是标准的比例偏差（proportional bias），在方法学上恰恰是「不可直接换算」的证据，而不是「相关很好」的证据。作者在讨论中已经意识到这一点：「the high slope value observed between the GCs quantified by PMA-qPCR and the infectious titer measured by CCID50 assay may be attributed to the presence of a greater number of noninfectious viruses that are not discernible through PMA treatment」。既然承认斜率来自 PMA 无法识别的非感染性颗粒，就不能再用 r > 0.99 去支撑「enabling the estimation of virus infectivity」——相关系数衡量的是散点贴合一条直线的程度，不衡量这条直线是否等于对角线。

第二个问题是样本量。全文没有一处给出回归的点数：标准曲线是十倍系列稀释，从 10¹⁰ 稀释到 10¹，可以推算为十个点，但 CCID50 与 GCs 的相关用了多少份独立病毒悬液、每份重复几次，正文与图注都没有写。r > 0.99 却只配一个「P < 0.05」的上限，也说明作者没有把自由度算清楚：在个位数样本下 P 值完全可以精确到具体数值，给出上限反而掩盖了 n 的大小。比较两种方法时用了「30 distinct viral samples」，但这 30 份若是同一株病毒的稀释系列，则它们并不独立，相关会被稀释梯度人为抬高。

### 重复性表里的 RSD 与「重复性好」的结论方向相反

「The repeatability assay result of ICA-qPCR and PMA-qPCR.」这张表是全文信息量最大、也最不利于作者的一张表：ICA-qPCR 在 2.0 log10 CCID50/mL 处 RSD 为 53.68 %，2.7 处 11.95 %，3.4 处 12.14 %；PMA-qPCR 在 3.4 处 78.35 %，4.1 处 29.83 %。而正文的叙述是「The coefficient of variation was weak over log10 4.1 CCID50/mL in the ICA-qPCR assays between groups ... and over log10 4.8 CCID50/mL in the PMA-qPCR assays」，即只在变异最小的区段里宣布「consistent and reliable」，把 53.68 % 与 78.35 % 两行留在表内不作解释。

表内还有两处不一致值得记下。其一是列名写作「GCsa (≥3)」，作者用脚注解释为「GCs average ± SD」，但这个「≥3」的门槛从何而来、为何 PMA 在 2.0 与 2.7 两行直接标「/」，正文没有任何说明。其二是该表与定量限的关系：PMA-qPCR 的可报告起点在 3.4 log10 CCID50/mL 附近，而定量限被写作 2,512 CCID50/mL（约 3.4 log10），两者勉强对得上，但这意味着 10³ 以下的样本全部落在不可定量区。环境污水与物体表面的实际污染浓度通常远低于此，方法定位为「environmental monitoring」与自身的定量区间存在结构性冲突，作者在讨论中没有触及。

### 「100 % 灵敏度与特异度」在 12 份样本上没有可核对的参照标准

「ICA-qPCR and PMA-qPCR are suitable for identifying intact infectious pathogens in wastewater and biological materials」一节写：「intact infectious H1N1 viruses were identified in 12 previously uncharacterized samples of allantoic fluid. The ICA-qPCR and PMA-qPCR methods exhibited 100 % sensitivity and specificity in identifying and quantifying intact H1N1 infectious viruses from these samples」。Fig. 6B 的图注进一步说明 12 份中 1–4 为人源 H1N1、5–8 为禽源 H1N1、9–11 分别为 H1N2、H1N8、H1N9、12 为阴性对照。也就是说，所谓「灵敏度与特异度」的分母只有 11 份阳性加 1 份阴性，而且判定「真值」的标准是什么，正文没有交代——是血凝试验、是测序、还是 CCID50？如果没有一个独立于待评方法的参照标准，灵敏度和特异度就无从计算，100 % 只是一个描述性观察。

即使按最宽松的读法接受这一表述，1 份阴性对照也不足以估计特异度：特异度 100 % 的 95 % 置信区间下限约为 2.5 %（1 份阴性全对时），换句话说这份数据对假阳性率几乎不提供任何约束。相反，H1N2、H1N8、H1N9 三份异亚型样本都被判为阳性，而引物是针对 H1 亚型 HA 保守区设计的，这三份恰好落在「同亚型内保守、跨亚型可能交叉」的灰区，作者却把它算作正确识别，没有讨论交叉反应。

### 无法核实（需补充材料）

十倍稀释标准曲线的实际点数与每点重复次数；CCID50 与 GCs 回归所用的独立病毒悬液份数；LOD 与 LOQ 各自的计算公式与置信水平；2.51 GCs 检出限所依据的空白信号分布；「30 distinct viral samples」是否为同一毒株的稀释系列；Table 1 中「GCsa (≥3)」门槛的定义；12 份尿囊液样本判定真值所用的参照方法；PMA 处理对病毒滴度无影响的原始数据（仅指向 Fig. S2C）；引物对 H1N2、H1N8、H1N9 的交叉扩增 Ct 值；每板扩增效率与熔解曲线单一峰的证据。以上信息在正文与可见补充材料中均未给出，本批判无法核实。
DeepSeek
