# CEBPα/miR-101b-3p 通过促进小胶质细胞焦亡加重广州管圆线虫感染所致脑膜脑炎（*Cell Communication and Signaling*，2023）
证据基础：全文（*Cell Communication and Signaling*，2023；DOI: 10.1186/s12964-023-01038-y，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 全文没有出现过任何一组的动物数

正文中（未标小节名）的统计一节写"All data were statistically analyzed using SPSS 16.0, and the measurement results were expressed as mean ± standard error (mean ± SD)"——一句话里同时出现 standard error 与 SD 两种离散度定义，括号内外自相矛盾，读者无法知道图上误差棒画的究竟是哪一种。更根本的是，从"Infection dose of 30 larvae/mouse and 200 larvae/rat were used"到 AAV 剂量"1.5 × 1011 v.g./mouse"，全文没有一处交代每组用了几只鼠；NSS 评分、体重曲线、TUNEL 阳性面积、免疫荧光强度这些需要组间比较的指标，分母全部缺席。没有 n 就无法判断 one way ANOVA 与 t 检验的自由度，也无法从 P 值反推效应量。摘要与结论段的"alleviated""decreased""reduced"因此都停在一个无法估算不确定度的方向上。

### 图 2E、2F 的对照是另一个物种，不是处理对照

`miR-101b-3p is an important pro-inflammatory factor in A. cantonensis infection` 这一节末尾的图注写"rats (permissive hosts) were used as controls in E, F"。也就是说，"miR-101b-3p 抑制后虫体周围炎症浸润减轻、角质层损伤减轻"这两条最直观的表型结论，比较对象不是 AAV 空载或 scramble TuD 的感染小鼠，而是大鼠。大鼠是允许性宿主，虫体在其脑内正常发育、本就不产生同等炎症，这一个体差异与 miR-101b 抑制的效应完全混在一起。文中确实给了"the miR-101b-3p level was decreased after AAV administration"（Fig. 2B）作为干预成功的证据，但没有给出空载 AAV 组在同一批切片上的炎症面积，因此 Fig. 2E、2F 无法把"抑制 miR-101b"与"物种差异"分开。

### "directly bound" 只有报告基因，没有结合实验，也没有位点突变

`CEBPΑ directly activates pre–miR-101b transcription` 一节的做法是：把 20,000 bp 序列投给 PROMO、TransmiR 与 JASPAR，取三个来源的交集，再按"CEBPα and CEBPβ had higher mRNA expression levels"挑出两个候选；随后构建 3,048 bp 与 2,529 bp 两个片段做双荧光素酶，发现"CEBPα had high transcriptional activity on vector 2"。结论写成"CEBPα directly bound to the − 6-k to − 3.5-k region"，但报告基因只能说明该 2.5 kb 片段在过表达 CEBPα 时活性升高，既没有 ChIP、EMSA 或 CUT&Tag 证明蛋白与这段 DNA 物理结合，也没有把 JASPAR 预测的 19 个高分位点逐一突变。2.5 kb 内可以容纳数十个转录因子结合位点，"直接结合"这四个字在这套证据上无法成立，能成立的最多是"该片段介导 CEBPα 的转录激活"。

### 三个数据库的交集按"表达量高"收敛到两个候选，选择规则不可复算

同节的筛选链条是：PROMO 输出"82 potential factors"，RNA-seq 得到"49 genes of 107 differentially expressed TFs were up-regulated"，TransmiR 选出"104 proteins"，三者取交集，"Among them, CEBPα and CEBPβ had higher mRNA expression levels"。这里有两处统计缺口。其一，"107 differentially expressed TFs"的差异倍数与 FDR 阈值全文未给，RNA-seq 也没有方法学描述（无建库、无平台、无比对与定量流程）；其二，从交集到两个候选的依据是"表达量较高"，这是一个没有阈值的序数判断，既没写比较的是感染组还是对照组，也没写高多少。随后用 Western blot 在 14 dpi 与 21 dpi 两个时间点确认 CEBPα 上调而 CEBPβ 不变（Fig. 4E and F），但只有两个时间点、没有更早时相，无法判断 CEBPα 升高发生在 miR-101b-3p 升高之前还是之后——而这正是"CEBPα 是上游"这一因果方向的唯一可检验点。

### 纵向数据被当成独立两组，统计单位也没交代

体重（Fig. 2C）与 NSS（Fig. 2D）都是同一批动物在多个时间点的重复测量，正文却只用"One way ANOVA and student's t test"。重复测量数据用独立样本检验，会把个体内相关当作独立信息，P 值偏小；如果每个时间点单独做 t 检验，则时间点之间的多重比较完全没有校正。另一方面，TUNEL（Fig. 3D）、免疫荧光（Fig. 3G、Fig. 5A）这类形态学计数的统计单位没有写明是每张切片、每个视野还是每只动物，而"Pearson correlation analysis was used to analyze correlation between two gene expression"（Fig. 4C）只给了一句方法，没有给相关系数与 P 值。方法一节对统计的全部交代就是这两句话，之后所有图上的星号都无从复核。

### 蛋白条带只说了"采集"，没说归一化与重复

Western blot 一节的原话是"Band images on the PVDF membranes were captured and analyzed using the ChemiDoc Touch System"，只交代了成像设备，没有交代灰度定量软件、每张膜的上样量、内参归一化方式以及每条带来自几次独立实验。Fig. 3F 与 Fig. 5C 的核心结论是"pyroptosis proteins … were up-regulated in the brain after A. cantonensis infection"，但读者无法判断这是条带目视判读还是灰度比值统计。Fig. 5F 是"CEBPα 过表达 + antagomir 共转染"的四组设计，若上样量不一致，"NLRP3 与 cleaved IL-1β 下调"完全可以由加样差异产生。GAPDH 虽被列为内参，但没有任何一幅图给出内参与目标蛋白在同一样本上的比值，也没有说明是否对每块膜单独归一化。

### 共定位只有图，没有共定位系数

`CEBPα promotes microglia pyroptosis by activating miR-101b-3p expression` 一节用"immunofluorescence imaging revealed that Iba1 and CEBPα are co-localized in the mouse brain after A. cantonensis infection (Fig. 5A)"来确立细胞归属，但没有任何定量指标：无共定位系数（Pearson's 或 Manders'）、无阳性细胞百分比、无计数视野数与动物数。同一节的"cleaved IL-1β and NLRP3 were down-regulated after miR-101b-3p TuD"（Fig. 3G）也只有代表图。这类"图上有、数上没有"的证据在小样本动物实验里尤其危险：一张挑出来的视野既能证明共定位，也能掩盖大多数细胞不共定位的事实。而"由小胶质细胞表达 CEBPα"这一定位，正是整篇文章把 CEBPα 与"小胶质细胞焦亡"绑在一起的唯一桥梁。

### 无法核实（需补充材料）

Western blot 的灰度定量方法与独立重复次数；免疫荧光的共定位系数与阳性细胞计数；每组动物数、是否随机分组、NSS 评分是否盲法；AAV 注射与感染的时间先后及间隔；TuD 在脑内的抑制倍数（仅有相对值）；BV2 细胞 antagomir 的转染效率与敲低幅度；RNA-seq 的平台、建库方法、差异分析阈值与数据登录号；双荧光素酶每次实验的独立重复次数与内参比值；可溶性抗原的蛋白定量方法与内毒素水平；虫体活力的判定标准。以上信息在正文与可见补充材料中均未给出。

DeepSeek
