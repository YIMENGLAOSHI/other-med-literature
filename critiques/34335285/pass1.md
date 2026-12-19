# 雷帕霉素靶蛋白信号通路调控小鼠棕色脂肪细胞的线粒体质量控制（*Frontiers in Physiology*，2021）
证据基础：全文（*Frontiers in Physiology*，2021；DOI: 10.3389/fphys.2021.638352）

## 第一遍：研究方法与统计

### 动物数量与取材批次从头到尾没有出现

方法与结果中没有一处写出用了多少只小鼠、分几批取材。原代棕色前脂肪细胞取自 "neonatal mice" 的肩胛间棕色脂肪，但 "neonatal" 没有换算成出生后天数；Tsc1loxp/loxp 与 mTORloxp/loxp 品系购自 The Jackson Laboratory，与 C57BL/6J 一样只写"in-house-bred"，没有写繁殖代数、基因型鉴定方法与野生型对照是否同窝。细胞实验的唯一数量信息是 "Cell culture was done at least four times for each condition"——这是培养批次，不是动物数。对一项以原代细胞为唯一实验体系的研究，动物数与批次直接决定了两件事：一是 Cre 重组效率的批间波动能否被识别，二是"at least four times"里每一次是否来自不同窝、不同日龄。两者都不写，读者无法判断四个重复是生物学重复还是同批细胞的四次铺板。

### 分化鸡尾酒的浓度单位不齐，且无细胞毒性对照

诱导分化的配方为：20 nmol/l 胰岛素、1 nmol/l T3、12.5 mmol/l 吲哚美辛、0.5 mmol/l IBMX、2 mg/ml 地塞米松。五种试剂里四种以 mol/l 表述，地塞米松以 mg/ml 表述——而全文未给地塞米松的分子量，读者无法把它换算成摩尔浓度去与其余四种并列。"12.5 mmol/l 吲哚美辛"是"20 nmol/l 胰岛素"的六十二万五千倍，这种量级跨度本身就要求作者说明配方的来源与验证方式。更要紧的是，全篇没有任何细胞活力、LDH 释放、台盼蓝排斥或形态学毒性检查：无论 leucine（15 mmol/l）、rapamycin（1 nmol/l）还是 Cre 腺病毒（10^6 滴度、48 小时）处理，作者都没有报告处理本身是否影响细胞存活与融合程度。若某组细胞状态更差，PGC1α、UCP1 的下降可以完全由非特异损伤解释，而这类解释在只看标志物丰度的实验里无法被排除。

### 统计只有一种检验，一张图里十余个基因没有校正

"Statistical Analysis" 全文只有三句：数据以 mean±SD 表示、用 GraphPad Prism、两组间用非配对 Student t 检验、P<0.05 为显著。这与数据结构不匹配。第一，处理是"激活/抑制 × 时间"的二因素结构，诱导分化第 3–6 天每两天给药一次，存在时间维度的重复测量，单用两组 t 检验无法处理时间×处理的交互。第二，单张图内并排比较的基因数很多：Figure 1D 有 11 个基因（NRF1、NRF2、Tfam、UCP1、UCP2、UCP3、PGC1α、COX4、COX8B、ATP5B、ELOVL3），Figure 1H 有 10 个，Figure 2D 有 9 个，Figure 2H 有 5 个，Figure 4D 有 5 个，Figure 3G 与 Figure 4G 各 4 个。每个基因各做一次 t 检验而不做任何多重比较校正，按 P<0.05 的阈值，一张 11 基因的图里预期就有半个假阳性，而全文没有任何一处报告校正后的阈值或效应量。第三，"as appropriate" 这个措辞把检验选择交给了作者而未说明判断依据。

### n 的口径在三处不同，统计单位没有定义

三处描述互不一致：细胞培养 "at least four times"，qPCR "performed in duplicate, and each experiment was repeated six times"，Western "repeated at least four times"。图注统一写 "means ± SD"，但没有一处标出 n。于是同一张图里，蛋白定量（n≥4）与 mRNA 定量（n=6，且每个样本内部还有 duplicate）用的是不同的重复数，读者无法知道误差棒代表的是孔间变异、批次间变异还是动物间变异。这是原代细胞研究里最常见也最致命的统计单位问题：若 n 是同一批细胞的复孔，则所有 P 值都被系统性高估；若 n 是独立动物批次，则 4 与 6 的差别会影响各图之间的可比性。作者对此未作任何说明。

### 唯一的功能性线粒体测量被放在补充图里

全篇只有两项不依赖抗体或引物的功能性测量：线粒体呼吸能力与线粒体膜电位。两者都只出现在 Supplementary Figures 2 与 3，正文只在讨论中用一句话交代："mitochondrial respiratory capacity and mitochondrial membrane potential did not change significantly after alteration of mTOR activity"。这是本篇最该被展开的结果——因为它与"mTOR 调控线粒体质量控制"这一主线方向相反：质量控制的分子标志物全面变化，而真正反映线粒体功能的两项指标不变。把这一结果压缩成一句放在讨论中段，同时把 11 个基因的柱状图放在正文首页，读者的注意力被结构性地导向了标志物而非功能。

### 单一培养体系，没有体内验证的接口

全部实验都在原代棕色脂肪细胞中完成，没有一处动物给药、移植或 BAT 原位操作。这一选择本身可以接受（原代细胞比细胞系更接近生理），但它带来一个必须交代的缺口：细胞在体外经药理浓度诱导分化 6 天后，其线粒体丰度、UCP1 水平与在体棕色脂肪并不等同，而论文的落点却是"以 mTOR 为靶点治疗肥胖"。从培养皿到整体能量代谢，中间至少缺三级验证——BAT 特异性敲除或过表达、冷暴露下的体温与耗氧、以及高脂饮食下的体重与体脂。三级都没有，Discussion 仍写 "we can use mTOR as a target for obesity treatment"。这不是说体外实验不能谈转化，而是说：一旦使用治疗性动词，就必须同时给出体内证据或明确的限定语，本篇两者皆无。

### 无法核实（需补充材料）

小鼠总数、窝数、日龄、性别与基因型鉴定方法；每组的独立培养批次数与每批的动物来源；地塞米松的摩尔浓度与分化配方的出处；细胞活力/毒性数据；Supplementary Figures 2 与 3 的具体数值、检测平台（Seahorse？荧光探针？）与 n；mtDNA 拷贝数；统计检验的多重比较处理；Cre 重组的效率验证（除 TSC1/mTOR mRNA 下降外的蛋白水平证据）——正文与可见图注均未提供，本批判无法核实。

DeepSeek
