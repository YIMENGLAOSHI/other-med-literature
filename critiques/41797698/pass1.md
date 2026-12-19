# TRIM28 作为 IRP2 的 E3 连接酶抑制缺血/再灌注诱导的心肌铁死亡（*Circulation*，2025）
证据基础：全文（*Circulation*，2025；DOI: 10.1161/circulationaha.125.077782）

## 第一遍：研究设计与统计

### 功能缺失的证据实际落在杂合子上

Methods 说明用 Myh6-MerCreMer 与 Trim28flox/flox 构建他莫昔芬诱导的心肌细胞特异敲除，Figure 4A 给了三种基因型（WT、Trim28Het、Trim28ic-KO）的鉴定胶。真正进入 I/R 手术的是 Trim28Het：正文写 "Because of the severe phenotype in homozygous mice, we next sought to assess TRIM28 function in I/R injury using Trim28Het mice"。也就是说，"TRIM28 缺失加重 I/R 铁死亡"这一句的实测对象是蛋白量减半的心脏，而非无 TRIM28 的心脏。Figure 4B 只给了 WT/Het/KO 的免疫印迹灰度，没有把 Het 的残余蛋白量换算成百分比；读者无法判断残余量是三成还是七成。更麻烦的是 Figure 4C 报告了 KO 小鼠 10 周龄的超声数据，正文用 "severe phenotype" 描述该基因型；若基线心功能已经不同，术后梗死面积与 LVEF 的组间差就无法全部归给 I/R 应激本身。

### 图注的 n 与独立生物学单位之间还差一层

Figure 1 图注写 "All n values represent the corresponding number of biological replicates"，细胞实验分别是 n=8（qRT-PCR、MDA、C11-BODIPY）、n=12（CCK-8）。新生大鼠心室肌细胞（NRVM）通常一次消化可铺满数十孔，若 n=12 的十二个孔来自同一次消化、同一批母鼠，则这十二个数字共享同一个细胞制备误差，独立性只到"一次制备"。文中没有写共用了多少批 NRVM、每批来自几只新生鼠。动物侧同样只有 "at least 3 independent experiments with different animals"，没有每组的动物批次数。

### 同一只小鼠的给药前后被当成两组独立观察

Figure 4F 与 Figure 3K 都是同一批小鼠在术前（pre）与术后（post）各测一次 LVEF/LVFS，图注给的检验是 "2-way ANOVA plus Tukey multiple comparisons test"。同一动物的两次测量是配对结构，若按普通双因素方差分析处理，动物间差异被并入残差，时间×处理的交互项会被低估或高估，方向取决于动物间变异的大小。文中没有出现 repeated-measures 或 mixed-effects 的表述，也没有说明是否把小鼠编号作为随机效应。这类设计在心血管领域常用配对 t 检验或线性混合模型，作者选了一个介于两者之间、但未声明配对的处理。

### 每张图六到九个终点，跨图没有任何整体校正

Figure 3 一图之内并列 LVEF/LVFS、TTC 的 IF/AAR/LV、血清 LDH、血浆 CK-MB、cTnI、心肌铁含量、Ptgs2 mRNA、MDA、GSH，共十余个比较。图注对每个子图给了具体检验，这一点比多数论文规范；但十多个终点各自以 P<0.05 判定，没有任何层级控制（如先设主终点再作次要终点）。铁死亡相关的四个指标（铁、Ptgs2、MDA、GSH）彼此高度相关，把它们当作四条独立证据会放大"铁死亡被抑制"的确信度。

### 差异基因阈值在两处不同

Figure 1D 的 KEGG 富集用 "P.adj<0.05 and |Log2 (FC)|>0"，即不设倍数门槛；到 Figure 2A 变成 "P.adj<0.05 and |Log2 (FC)|>0.26"。从"全部差异基因"里挑 E3 连接酶，再与 UbiBrowser 2.0 取交集（Figure 1E），候选名单对阈值极其敏感：0.26 这个数没有来源说明，也没有给替代阈值下的候选列表。讨论里提到 MEX3C、PDZRN3、ZNRF2 可能功能补偿，恰恰说明筛选本身不具排他性。

### 人组织一组：3 例对照无法支撑所选的检验

Figure 8J 取 5 例缺血性心脏病（IHD）移植心与 3 例"不适合移植"的供心，分 remote/border/ischemic 三区做免疫印迹，统计写作 one-way ANOVA 加 Dunnett 或 Kruskal-Wallis 加 Dunn。Methods 声明先用 Shapiro-Wilk 检验正态性，但 n=3 时该检验的功效极低，几乎不可能拒绝正态假设，随后的方差齐性检验同理。三区来自同一颗心脏，本应按配对或重复测量处理，文中按独立组比较。

### 剂量与时间点都是单点

AAV9 只用 5×10¹¹ vg 一个剂量；PHX 只给 10 mg/kg 腹腔注射，且分"缺血前两次"与"再灌注时一次"两种方案。唯一有梯度的是腺病毒的 3 与 5 m.o.i.（Figure S3A，约 2.8 倍与 6.1 倍过表达）。没有剂量-反应曲线，"药理学激活 p55γ-TRIM28"就只是单点有效，而非可给出剂量阈值的因果关系；再灌注给药有效这一点在转化上最有价值，却同样只有一个剂量。

### 无法核实

每组动物批次数与每批动物数；NRVM 制备批次数；Trim28Het 残余蛋白百分比；人样本的年龄、性别、合并症与取材时间（Table S1 未在正文呈现）；AAV9 转导效率的定量；是否对超声与 TTC 判读设盲——均无法从本文本核实。

DeepSeek
