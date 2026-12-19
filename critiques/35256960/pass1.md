# 肽聚糖抑制脂肪组织米色化（*Acta Pharmaceutica Sinica B*，2022）
证据基础：全文（*Acta Pharmaceutica Sinica B*，2022；DOI: 10.1016/j.apsb.2021.11.015）

## 第一遍：设计、样本单位与检验选择

### 方法全部压在两张图注里

这篇以 "To the Editor" 形式发表，正文没有 Methods，也没有独立的统计分析小节。4 mg/kg/day 腹腔注射、常温 8 天加 4 ℃ 2 天的给药安排，只能从 Fig. 1 图注反推；组织取材流程、qPCR 引物序列、抗体货号与稀释比、Raw264.7 与 SVF 的分化方案一概缺失。剂量依据只有正文一句"使血浆浓度达到 DIO 小鼠水平（Fig. 1B）"。以血浓度对标病理状态在逻辑上说得通，但全文没有做浓度梯度，无法判断 4 mg/kg/day 位于剂量—反应曲线的哪一段，也无法判断阴性结果是否只是剂量不足。

### 每组的 n 有三套口径

Fig. 1 图注先逐条给出 NCD n = 5 与 DIO n = 7（A）、saline n = 5 与 PGN n = 6（C）、saline n = 7 与 PGN n = 9（E、J、K），最后又补一句 "Data are presented as the mean ± SEM, n = 5 per group unless indicated otherwise"。三套数字并存，读者无法判断 Fig. 1D 的 H&E 与 Fig. 1F 的 UCP1 印迹各来自几只小鼠。更关键的是 qPCR 的 n = 7/9：同一只小鼠的同一份 RNA 跑三个复孔再取均值，与取七只小鼠各一份 RNA，在统计上是两种完全不同的东西，文中没有区分。Fig. 2 侧的问题更明显——2A 的 n = 4 指四个孔还是四批独立分化的 Raw264.7，2B 的 n = 3 指三次条件培养基制备还是三孔，均无说明。

### 十余个基因、两两比较、零校正

统计方法只有一句"unpaired Student's t test or two-way ANOVA"。可是每张图同时报告 Ucp1、Cidea、Ppargc1a、Fabp4、Pparg、Tnfα、Mcp1、Nos2、Mgl-1、Arg-1、Tlr2、P65 等指标，Fig. 2A 一张图内就有五个基因、三个处理组。以 α = 0.05 逐项检验而不做任何校正，出现若干个 ∗ 属于期望之内；文中又只给星号不给精确 P 值，读者无法自行重算。

体温那一处还叠了一层单位错配。Fig. 1C 是同一批小鼠在冷暴露前后的两次读数，属重复测量，用 unpaired t test 比较两组会把组内相关丢掉，标准误被高估或低估取决于方向，但肯定不是正确模型。正确的做法是配对 t 检验或"组 × 时间"混合效应模型。

### 条件敲除只敲了一半

Fig. 2G 用的是 AdipoQ-TLR2−/−（原文多处写作 "AdioQ-TLR2−/−"）小鼠的 SVF，对照为 WT 同窝。这一设计只能回答"脂肪细胞自身的 TLR2 是否必需"，无法排除巨噬细胞 TLR2 的作用，因为髓系 TLR2 仍然完整。正文却写成 "PGN suppressed the beigeing of sWAT by its direct activation of TLR2 on adiponectin positive adipocytes"，把一个组织特异性的必要条件读成了"直接作用"的充分证据。此外，敲除效率、Cre 是否漏表达、SVF 中巨噬细胞污染比例，文中均未报告。

### 数据集层面的空缺

没有随机化与盲法描述（分组、给药顺序、切片与印迹的定量是否盲法读片均无）；没有样本量估算；没有动物伦理批号与饲养条件；没有说明小鼠性别、周龄、饲料批次。冷暴露实验只做 2 天 4 ℃，未测耗氧量、间接测热或 UCP1 依赖性产热，米色化完全由 UCP1/Cidea 转录本与 H&E 形态推断。这些不是细枝末节：当功能终点缺席时，"抑制米色化"实际上是"抑制米色化标志物表达"，两者在炎症背景下可以脱钩。

DeepSeek
