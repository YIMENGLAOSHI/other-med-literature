# 感染三重 Wolbachia 的白纹伊蚊雄蚊释放前的最佳冷冻处理条件（*PLOS Neglected Tropical Diseases*，2020）
证据基础：全文（*PLOS Neglected Tropical Diseases*，2020；14(9): e0008561；DOI: 10.1371/journal.pntd.0008561）

## 第一遍：研究方法与统计

### 冷冻温度和时长的梯度设计稀疏且不对称

作者选择了 1、5、10°C 三个温度和 1、2、3、6、24 h 五个时长，形成 3×5 = 15 个处理组（每个组 6 个重复）。这个设计的问题在于温度梯度太稀疏——1、5、10°C 之间间隔分别是 4 和 5°C，都没有考虑中间温度（如 2、7°C）。如果最适温度在 6-8°C 之间，这个设计会错过它。更关键的不对称：1°C 只做了 3 h 的恢复实验，没做 24 h，正文说"Since very few males were found to recover after chilling at 1°C for 24 h, the recovery time was assessed at 1°C only for the 3 h treatment"——这是事后选择性放弃，说明设计时没有预见到某些处理组的结果会太差。

时长梯度 1、2、3、6、24 h 中，1、2、3 h 间隔 1 h，3、6 h 间隔 3 h，6、24 h 间隔 18 h——这种不均匀间隔使得剂量反应曲线的拟合会受极端点（24 h）的严重影响，中间时长的响应形状被压缩在 1-3 h 的窄区间里。

### 冷冻后的存活率定义含混：2 h 后不能"飞走"就视为死亡

Methods 写"Survival rate was calculated as: Sr% = [100%—(the number of males that could not fly) / (the total number of post-chilled males) × 100%]"——冷冻 2 h 后，仍处于低温麻痹的雄蚊可能不能飞但并未死亡，把这部分雄蚊算作"dead"会低估真实存活率。作者没有说明冷冻后是否把雄蚊放回 27°C 恢复，恢复了多久才计数。如果是放回 27°C 2 h 后还不能飞走才算死亡，那恢复时间长度（2 h 还是 4 h）会影响判断——正文没说。

更严重的问题：冷冻 24 h 后的雄蚊在 1°C 下的存活率正文没给具体数值，只说"very few males were found to recover"——这暗示绝大多数已经死亡，但没有数据支持。

### 寿命实验的样本量与重复数

寿命实验每组 30 只雄蚊、3 个重复。对于昆虫寿命实验来说，每组 n=30 偏小——昆虫寿命数据通常呈偏态分布，需要 50-100 只/组才能稳定估计中位寿命和 LT50。如果 5°C 24 h 组的雄蚊中位寿命本来就比对照组短，3 个重复×30 只的设计可能检测不到这个差异（II 类错误增加）。

### 释放-回收实验的回收率计算方式不透明

作者在 semi-field room 中放了约 8000 只冷冻雄蚊，用 Biogents-Sentinel trap 回收。Methods 写"The recapture rate was calculated as: Rr% = [(the total number of males recaptured) / 8000 × 100%]"——但这个分母 8000 是估计值还是精确值？Methods 说"counted by weighing (1000 males ≈ 1.0 g)"，这意味着雄蚊是按重量估算数量，而不是一只一只数的。重量估算的误差会直接传导到回收率的计算上。

此外，Biogents-Sentinel trap 本身对白纹伊蚊雄蚊的捕获效率大约 30-50%，而 24 h 内雄蚊在 semi-field room 里的飞行活动也会影响被捕获的概率。作者用回收率作为"寿命预测"的替代指标，但回收率 ≠ 存活率，更不能直接等同于"有效寿命"。

### 竞争交配实验的设计中 IHC 与 HC 用了不同冷冻条件

Methods 写"IHC males were chilled at 5°C for 0, 3 and 24 h (IHC5°C-0h/3h/24h) while HC males were chilled at 10°C for 0, 3 and 24 h (HC10°C-0h/3h/24h)"——为什么 IHC（辐照过的）用 5°C、HC（未辐照）用 10°C？正文没有解释这个选择。如果冷冻温度本身影响交配竞争力，那么这个设计无法区分"冷冻效果"和"辐照效果"，也无法区分"5 vs 10°C"的影响。理想设计应该让 IHC 和 HC 用完全相同的冷冻条件，这样才能直接比较。

此外，竞争实验用的是 GUA 品系的雌蚊，但 IHC 和 HC 是 HC 品系（三重 Wolbachia）——跨品系的交配本身会不会有 Wolbachia 介导的胞质不亲和？作者说"Since chilling did not affect the strength of cytoplasmic incompatibility (CI) induced by Wolbachia, the sterile controls set up in this competitive experiment were only for non-chilled IHC/HC males mated with GUA females"——这意味着他们假设冷冻不影响 Wolbachia 水平，但这个假设没有验证。

### 统计方法：缺少完整的两因素方差分析或交互检验

3×5 的冷冻温度×时长设计，Methods 只说"statistical analyses were carried out using SPSS 25.0 and GraphPad Prism 8.0"，但没有给出具体的统计方法。Results 报告了每个处理组的存活率、寿命等的 P 值，但没有说明：（1）是否做了两因素 ANOVA 检验温度×时长的交互效应；（2）多重比较校正方式；（3）存活率是否因数据比例特征而用了 arcsine 转换或 logistic regression。如果没有交互检验，读者无法判断"3 h 内温度无影响"这个结论是否成立——有可能 10°C 3 h 比 5°C 3 h 略好，但统计上没区分开。

### 无法核实（需补充材料）

每个处理组的雄蚊精确数量与来源（是同一批次还是多个批次混合）；冷冻后恢复到 27°C 的具体时间；存活率计算中"不能飞走"的操作定义（是否排除了暂时麻痹的个体）；8000 只释放雄蚊的精确计数方法（重量估算的误差范围）；竞争交配实验中为什么 IHC 用 5°C、HC 用 10°C；IHC vs HC 品系的 Wolbachia 感染状态在冷冻前后是否改变；两因素 ANOVA 的交互效应结果——正文均未提供，本批判无法核实。

DeepSeek
