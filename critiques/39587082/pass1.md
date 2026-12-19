# 尿素转运蛋白的尿素渗透机制与三类抑制模式的结构解析（*Nature Communications*，2024）
证据基础：全文（*Nature Communications*，2024；DOI: 10.1038/s41467-024-54305-y）

## 第一遍：研究方法与统计

### 统计描述只出现在图注里

Methods 共有构造体、细胞表面表达、¹⁴C-尿素转运、脲酶法、蛋白表达纯化、戊二醛交联、冷冻制样、数据采集、三维重建、模型搭建、MD、metadynamics 十二个小节，没有一节叫 Statistics。检验信息一律散在图注：Fig. 1f、1g、3g、3h 写 "two-sided unpaired Student's t-test"，Fig. 6a、7a、8a、9a 只写 "mean ± SEM of three independent experiments (n = 3)" 而不交代检验。读者因此无法判断四条抑制剂剂量-反应曲线之间的 IC₅₀ 是否做过统计比较，也无法判断十几个突变体与野生型的多组比较是否校正。

### "n = 3" 在瞬转体系里至少有三种读法

"three independent experiments" 可以指三次独立转染、同一次转染的三个复孔，或三次独立读板；文中一处也没说清。这不是形式问题：Fig. 1c 显示各 UT 与突变体的膜表达量本就不同，若三次"独立实验"共用一次转染，处理间误差被低估，t 检验的自由度是虚的。¹⁴C 法与脲酶法两套读出并存，也没有说明两条线的 n 是否各自独立。

### 突变体 IC₅₀ 的 "significantly" 没有对应的检验

Fig. 6i、6j 与正文写 "the mutations L202V and F120L of hUT-A2 significantly decreased the IC₅₀ of 25a（L202V-IC₅₀ = 3.41 ± 0.01 μM；F120L-IC₅₀ = 1.65 ± 0.02 μM）"，对照野生型 0.58 ± 0.01 μM。图注说明倍数变化只是"突变体均值除以野生型均值"，既无置信区间也无检验；而 ± 0.01 μM 的精度已逼近三参数拟合的可分辨极限。论证链条还缺一环：要主张该残基决定选择性，须先证明突变不改变表面表达与三聚体组装，但文中只给了部分构建体的膜表达印迹，没有 L202V、F120L 的定量。

### 0.3 Å 的孔径差落在分辨率之下

Fig. 1j 图注与 Discussion 都称尿素结合使通道孔径 "significantly smaller"，平均半径减少约 0.3 Å。可是全套结构整体分辨率是 2.3–3.3 Å（hUT-A3 2.3 Å、hUT-B 2.4 Å、hUT-A2 与 zf-UT 2.6–3.3 Å），侧链坐标不确定度通常在 0.5 Å 量级；apo 与 urea-bound 两套图分别独立处理、独立精修，没有共享精修，也没有重复重建的孔径曲线离散度。把两个模型坐标的算术差称作 "significant"，是把模型差误当成了物理差。

### 配体密度的判据与 C3 平均的张力

尿素与四种抑制剂的密度都以 4.0 σ 等值面呈现（Fig. 3b、6b、7b、8c、9c）。4.0 σ 属于偏宽松的目视阈值，文中没有 omit map、没有配体区局部 FSC，也没有配体 B 因子与占据率。所有重建都施加 C3 对称，三个亚基的差异被平均掉；但正文多处给出不对称结论——CF11 仅见于胞质侧、HQA2 仅占据胞外一个位点、25a 在胞外与胞内口袋的接触面不同。要支持这类结论，需要 C1 重建或亚基分类，而全文未提供。

### 单条轨迹的 MD 与不含水的 metadynamics

Methods 交代 production 1000 ns、Gromacs 2019.6、CHARMM36m、MM-PBSA/g_mmpbsa；metadynamics 用 Gaussian hill 高度 10 kJ/mol、宽度写作 1000 kJ/mol（疑为单位笔误）、bias factor 15。没有重复轨迹、没有自由能面的误差条、没有收敛判据。作者在 Discussion 自陈 "we didn't include water in our simulation"，而尿素跨膜的核心障碍正是脱水，不含水的自由能面无法定量支撑"Sm 区能垒最高、谷值最高"这一判断。

### 功能实验缺盲法与剔除标准

尿素转运由 ¹⁴C 计数与脲酶法两套读出，均在 HEK293 瞬转后进行，但加药、洗涤、读板是否盲法未说明，每组的孔数与异常值剔除规则也未给出。Fig. 1d 用 SEC 洗脱体积（约 14.5 ml 对预期单体约 17 ml）论证多聚体，正文写作 "significantly earlier"；这里的比较对象是理论预期值，既无对照泳道也无重复统计，"significantly" 不具统计含义。

DeepSeek
