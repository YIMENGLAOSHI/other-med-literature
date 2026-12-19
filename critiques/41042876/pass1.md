# 应激颗粒的翻译图景（*Science Advances*，2025）
证据基础：全文（*Science Advances*，2025；DOI: 10.1126/sciadv.ady6859）

## 第一遍：取样偏差、统计单位与两处方法错配

### 被观察的是最大、最晚的那批颗粒

Methods 里有一句关键限定："This treatment led to the formation of SGs larger than 1 μm in diameter, suitable for subsequent experiments analysis"；Results 又写"The captured granules were at their late stage, with diameters exceeding 1 μm"。也就是说，能进 lamella 的颗粒是砷酸钠处理 1 小时后、直径超过 1 µm 的晚期大颗粒。冷冻聚焦离子束减薄只能覆盖约 150 nm 厚的薄片，一次通常只含一个颗粒区域。于是全文关于"SG 内 40S/PIC 富集、60S/80S 排阻"的定量，实际上描述的是这批大颗粒；早期小颗粒、融合中的颗粒、以及数量占多数的小颗粒完全不在样本内。作者在讨论里只用一句"the observations at this late time point may not fully represent the complete sequences of events"带过，但这句话约束的是时间进程，不是颗粒尺寸带来的选择。

### 一条 tilt series 被当成一个独立观测

Methods 列出的数据量是：砷酸钠组 67 条 tilt series（33 条取自 SG 区域、34 条取自颗粒周边胞质），未处理对照 83 条（43 + 40），热休克组 33 条。全文没有说这些 tilt series 来自多少个细胞、多少张 grid、几次独立的制样。若一个细胞切了多条薄片，各条之间共享同一批颗粒与同一套成像条件，独立性不成立。Fig. 3C 的分布比较、Fig. 3D 的比值检验，若以 tilt series 为 n，标准误会偏小；若以细胞为 n，样本量可能只有个位数。

### 浓度公式的分母没有交代清楚

Methods 给的公式是 N/(N_A·V_tomo)，V_tomo 定义为"在 Amira 中扣除内质网、线粒体、细胞核等细胞器后的 tomogram 体积"。这个分母适合算"胞质浓度"，却不适合算"SG 内浓度"——SG 内浓度应以 SG 体积为分母。文中没有说明 SG 内那一组的分母是如何取的，也没有给出 SG 体积的测量方式与个体间变异。SG 内富集倍数、40S 与 60S 的不平衡，全部建立在这个分母上，一处口径不同就会整体平移。

### K-S 检验的方向被读反了

Fig. 3C 图注写："The high degree of similarity in distribution between the two locations is further supported by a statistically significant Kolmogorov-Smirnov test (80S ribosomes: P = 0.997; PICs: P = 0.999; 40S subunits: P = 0.999)."K-S 检验的零假设是两组分布相同，P 接近 1 意味着"不能拒绝相同"，而不是"显著地相同"。把 P = 0.999 称为 "statistically significant"，是把差异检验当成了等价性检验；要主张等价，需要预设等效边界并做 TOST 之类的分析。这一句是全文统计表述中最明确的错误。

### 一张图与它的方法对不上

Fig. 3D 描述"28S rRNA 与 18S rRNA 比值在 SG 内、胞质以及未处理对照胞质中的变化"。Methods 的 RNA integrity analysis 写的是：Trizol 提取总 RNA，取 10 µg 上 Agilent 2200 TapeStation 看 18S/28S 峰。整批细胞的总 RNA 无法区分"SG 内"与"胞质"。要么 Fig. 3D 实际来自其他未描述的方法（如原位杂交或从 tomogram 推断），要么这一比较在方法上不成立。无论哪种，图注与方法的对应关系需要重新建立。

### 其他统计细节

多组比较（SG 内、胞质、未处理对照）用 t 检验与 Mann–Whitney U，没有多重比较校正；template matching 得到的 4 400 个 40S、4 507 个 PIC、24 873 个 80S 粒子，未报假阳性率或人工筛查的排除比例；"11 种 80S 构象"的划分依赖掩膜与分类类数，1.4% 与 85% 这两个关键比例没有给出重采样下的波动范围。FRAP 部分写"13 distinct SGs"，同样没有说明来自几个细胞。

DeepSeek
