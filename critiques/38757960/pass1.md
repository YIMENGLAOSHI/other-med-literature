# 应用改良微滴数字 PCR 在临床场景中可靠定量猴痘病毒（*Microbiology Spectrum*，2024）
证据基础：全文（*Microbiology Spectrum*，2024；DOI: 10.1128/spectrum.00018-24，PMC 正文 HTML）

## 第一遍：研究方法与统计

### "灵敏度"的分母不是金标准，而是"标本来自确诊患者"

Table 4 的灵敏度是这样算出来的：粪便 100.00%、肛拭子 100.00%、咽拭子 72.73%、精液 100.00%、全血 100.00%、痂皮 100.00%。分母是各标本类型的份数（Table 5：咽拭子 11、唾液 11、粪便 11、肛拭子 11、尿 7、精液 3、全血 7、渗出物 11、痂皮 10）。问题在于"真阳性"是怎么定的：方法是"Our study included 17 patients who were diagnosed with mpox by PCR test with Skin swab or fluid from blisters"，也就是说确诊依据是皮肤标本，而此后每一份来自确诊患者的标本（包括精液、全血、尿）都被当作"该检出阳性"的真值。这样一来，"灵敏度"测的其实是"该标本类型在该人群中的阳性率"，而不是"该检测方法在已知阳性标本上的检出能力"。一份来自确诊患者的精液如果确实不含病毒，ddPCR 报阴性会被记成"假阴性"，从而压低灵敏度；反过来，任何一份被 ddPCR 检出的标本都自动成为"真阳性"，方法本身永远不会错。真正的诊断准确性研究需要一份独立于待测方法的标准（例如临床+另一实验室的确认检测），本文没有。

### 两张 ROC 曲线的"真值"都是 ddPCR 自己

Fig 3E 报告"an area under the curve (AUC) of 0.939, compared with the non-optimized ddPCR with an AUC of 0.774"。优化前与优化后的 ddPCR 是同一种方法的两套流程，比较它们的 AUC 需要一个外部的二分类真值；正文没有说这个真值是什么。Fig 4C 又把 ddPCR 与 qPCR 的 ROC 放在一起，而前一段刚说两法"overall percent agreement of 78.05%"。若真值是"患者是否确诊"，那么所有来自确诊患者的标本都会被标为阳性，阴性对照只有 21 份健康志愿者标本，ROC 曲线实际上只反映"能否区分患者标本与健康人标本"——这几乎是一个恒真的问题，因为患者标本里本来就含病毒。在这样的真值下，AUC 0.939 与 0.774 的差别更可能反映标本预处理对抑制物的抵抗，而不是"诊断准确性"的差别。

### LOD 0.1 copies/μL 与 CV < 10% 在统计上不相容

方法一节对 LOD 的全部交代是"The LOD for MPXV was determined by a positive standard of F3L DNA fragmentation continuously at a 10-fold dilution"。没有说明每个浓度做了几个重复、用了 probit 还是经验判定、95% 检出率对应的浓度是多少。正文同时声称"limit of detection (LOD) was as low as 0.1 copies/μL, with a coefficient of variation (CV) of less than 10%"。0.1 copies/μL 在 20 μL 反应体系里约等于每孔 2 个拷贝，此时液滴分配带来的泊松变异本身就使 CV 远大于 10%（单个拷贝层面 CV 可达 70% 量级）。也就是说，"0.1 copies/μL"与"CV < 10%"这两个数不可能同时是对同一批数据的描述：要么 LOD 的实际定义是"能检出"而非"能定量"，要么 CV 是在更高的浓度区间算出来的。这两种情况都会改变摘要里"limit of detection of 0.1 copies/μL"这句的可引用性。

### qPCR 用的是 SYBR 与 60 °C，ddPCR 用的是 EvaGreen 与 58 °C

`Quantitative PCR` 一节写"2× MagicSYBR Mixture, the forward and reverse primer (used in the ddPCR assay above, 1 µM each)"，退火"60°C for 30 seconds for 40 cycles"，并做熔解曲线；`Droplet digital PCR` 一节写"2× QX200 ddPCR EvaGreen Supermix"，引物"100 nM each"，退火"58°C for 1 minute for 40 cycles"。两处差异不只是温度：引物浓度差 10 倍（100 nM 对 1 µM），荧光体系不同（EvaGreen 对 SYBR），且 qPCR 侧没有探针。以 SYBR 作为对照去论证"ddPCR 优于 qPCR"，对手并不是临床实际使用的探针法实时荧光 PCR（本文引言自己也把"RT-qPCR"列为常规方法）。在低拷贝区间，SYBR 的熔解曲线判读与引物二聚体会系统性地削弱检出，这会把 ddPCR 的相对优势放大。要支撑"优于 qPCR"这一结论，对照应当是同靶点、同引物、同退火温度的探针法或至少是同荧光体系的 qPCR。

### 每一类标本的份数都太小，特异性只有 3 份对照

Table 5 的分布是：11、11、11、11、7、3、7、11、10。精液只有 3 份，全血与尿各 7 份。Table 4 给出的 95% 置信区间已经暴露了这个问题："Semen 100.00%[29.24% to 100.00%]"、"Crust 100.00%[69.15% to 100.00%]"，而所有特异性都是"100.00%[29.24% to 100.00%]"——因为每类阴性对照只有 3 份。一个基于 3 份对照的"100% 特异性"，其区间下界只有 29%，在任何临床决策中都不构成证据。摘要写"The optimized ddPCR demonstrated greater detection accuracy compared with normal ddPCR and qPCR, with an area under the curve (AUC) of 0.939"，没有提这些区间。

### 没有任何其他皮疹疾病的对照标本

MPXV 的临床鉴别诊断包括水痘-带状疱疹、单纯疱疹、梅毒二期皮疹、手足口病等。本文的特异性只用了 21 份健康志愿者标本，而这批人按定义不带任何痘病毒，检出阴性几乎是必然的。真正决定一个检测能否用于临床的，是它在"有皮疹但不是猴痘"的人群中不误报的能力。本文在体外做了交叉反应测试（CPXV、VARV、VZV、HHV-1、HHV-2），这一步是必要的，也做得规范；但体外交叉反应不能替代临床标本层面的特异性，尤其当标本基质（痂皮、渗出物、粪便）本身含有大量抑制物与非特异荧光物质时。

### 无法核实（需补充材料）

LOD 的重复数、判定方法与 95% 检出浓度；CV 的计算区间；ROC 所用的真值定义；qPCR 标准曲线的斜率、效率与线性范围；每份标本的采集时间与保存时长；17 例患者的采样次数（同一患者的多份标本是否独立）；ddPCR 每次运行的阳性对照与阴性质控。以上信息在正文与可见补充材料中均未给出。

DeepSeek
