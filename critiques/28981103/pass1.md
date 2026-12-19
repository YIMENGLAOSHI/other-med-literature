# 新型吖啶衍生物 LS-1-10 抑制自噬降解并诱导结肠癌细胞凋亡（*Cell Death & Disease*，2017）
证据基础：全文（*Cell Death & Disease*，2017；DOI: 10.1038/cddis.2017.498）

## 第一遍：研究方法与统计

### 八个化合物的初筛只有一个浓度、一个时间点

Results 写 "we analyzed the abundance and distribution of these two biological markers after treating DLD1 and LoVo human colon cancer cell lines with eight in-house generated molecules"，Fig. 1b 图注进一步限定 "DLD1 cells were treated with 5 μM acridine derivative or 10 μM chloroquine for 24 h"。八个分子只在单一浓度、单一时间点上比较，既没有各自的半数抑制浓度，也没有剂量梯度，因此 "LS-1-10 was the most effective" 只能读作"在这一个浓度点上表现最好"，不能读作效价最高。方法学上，初筛的目的是排序，而排序必须建立在同一条剂量反应曲线上；用单点比较排序，很容易把"在 5 μM 已进入平台期"的化合物误判为最强。这一缺陷直接决定了后续所有工作都围绕一个未经剂量学确认的分子展开。若初筛改成八点剂量曲线，排序完全可能改变，而讨论中没有回应这一可能。

### 全部比较只用一种检验，四组动物数据也做两两 t 检验

Statistical analysis 只有一句 "A Po0.05, by unpaired Student's t-test, was considered statistically significant."，全文没有方差分析，也没有多重比较校正。体内实验分四组（PBS、LS-1-10 40 mg/kg、80 mg/kg、CQ 80 mg/kg，每组 n = 6），Fig. 7c 对瘤重的比较仍标 "Student's t-test, *Po0.05; **Po0.01"；四组之间至少需要六次两两比较，族错误率因此明显高于名义的 5%。剂量梯度（1、2、5 μM）与时间梯度同样各自与对照做 t 检验，文中没有趋势检验，也没有报告任何一次比较的自由度或精确 P 值。当一张图里有五个以上组时，读者无法判断星号对应的是哪一对。Fig. 7a 的生长曲线又按每个时间点分别检验，同一批动物被重复比较十余次，时间点之间并不独立，这种处理会进一步放大假阳性。

### 抑制自噬的浓度与杀伤细胞的浓度完全重叠

Fig. 2a 用 "different concentrations of LS-1-10 (1, 2 and 5 μM) for 24 h" 观察 LC3-II 蓄积，Fig. 4a 则用同一区间处理 72 h 测活力，Fig. 5a 的彗星实验用 "5 μM LS-1-10 for 24 h"。也就是说，产生自噬阻滞读数的浓度，同时已是引起 DNA 损伤与凋亡的浓度。全文没有给出一个"只抑制自噬、不引起明显死亡"的亚致死剂量，也没有用活力数据证明 24 h 时细胞仍处于可解释自噬的状态。在这种剂量重叠下，LC3 斑点增多既可能是药物作用于溶酶体的结果，也可能是细胞濒死时自噬流被动停滞的结果，两者在现有设计里无法区分。作者在讨论中没有处理这个混杂，只强调分子的 "dual function"，等于把两个可能同源的现象当成两条独立机制来叙述。

### p62 的反常结果被用来取消这个读数，而非解释它

作者观察到 LS-1-10 处理后 p62 蛋白下降而 mRNA 上升，于是在 ATG3 敲除细胞中重复，发现 p62 仍下降，据此写 "p62 undergoes autophagy-independent degradation upon LS-1-10 treatment, and is not a suitable marker to study autophagy in our system"。这个结论本身是诚实的，但支撑它的 ATG3KO 只有 "Supplementary Figure S2D" 一处验证，正文没有给出克隆数、敲除效率、是否单克隆、有无脱靶评估。用单一克隆的敲除株来否定一个经典自噬底物的行为，证据强度不足；至少需要两个独立 sgRNA 克隆与 LC3-II 转化的平行验证。更合理的路径是先解释 p62 为何在转录上升的同时蛋白下降，例如蛋白酶体降解或自噬非依赖途径，再决定是否弃用这个读数；直接宣布它"不适合"，把机制问题绕了过去。

### 自噬通量的关键实验没有定量

Fig. 2f 是本文论证"抑制降解而非诱导生成"的核心：LS-1-10 与 "100 nM bafilomycin A1" 共处理 "did not induce a further increase in LC3-I/II accumulation"。这句话是定性的，图注没有给出 LC3-II/β-actin 的灰度比、没有 n、没有 P 值，也没有说明是几次独立实验。ptfLC3 实验（Fig. 2d、2e）同样只有 "Student's t-test, **Po0.01" 与 "n = 3"，未报告 GFP/RFP 双阳性斑点的计数规则与每细胞计数数目。自噬领域的共识是通量必须定量报告，否则"蓄积"与"阻滞"无法区分，而本文最需要的恰是这一条。按自噬检测的通行要求，应报告 LC3-II 与内参的比值、三次独立实验的均值与离散度，以及 bafilomycin 单独处理组的倍数变化，本文三者皆无。Fig. 2g 的电镜图同样只给了一张代表性视野，未附囊泡计数或统计。

### 体内实验缺随机化方法、盲法与毒性终点

Fig. 7a 图注写 "Four-week-old nude mice were engrafted with DLD1 cells and randomly divided into four groups (n = 6)"，但"随机"如何实施、由谁分组、测量者是否知晓组别，全文未提；瘤径用游标卡尺 "every 2 days" 测量，这类测量对操作者偏倚极为敏感。剂量为 "LS-1-10 40 mg/kg, LS-1-10 80 mg/kg, or CQ 80 mg/kg"，CQ 与 LS-1-10 的分子量不同，按 mg/kg 等剂量比较并不等于等摩尔比较。全文没有体重曲线、没有肝肾功能、没有给药组死亡率，也没有瘤内注射那一组（20 μg，七次）的 n。安全性数据的缺失，使"高效低毒"这一隐含判断没有依据。此外，Fig. 7d 的瘤内注射与 Fig. 7a 的腹腔给药是两套独立设计，前者只做 LC3 免疫组化、不报告瘤重，无法与剂量组互相印证，也就无法说明"体内自噬抑制"与"体内抑瘤"发生在同一批肿瘤上。

### 没有正常结肠上皮细胞作对照

Fig. 4a 的活力实验覆盖 "Five colon cancer cell lines"，三个方法（CCK-8、ATP、台盼蓝）互相印证，这一点做得扎实。但五个都是癌细胞系，没有一株正常结肠上皮细胞（如 CCD-841 CoN 或 FHC），因此无法计算治疗窗。Fig. 4a 的半数抑制浓度只写 "were calculated from the results of the CCK-8 assay (right panel)"，具体数值不进正文，读者无法与 CQ、m-AMSA、lucanthone 的数值并列比较。对抗癌药物而言，选择性与 potency 是两件事，本文只报告了后者，且报告得不完整。在缺少正常细胞对照的情况下，摘要里 "more efficient at reducing the viability of cancer cells than other conventional chemotherapeutic agents" 这句结论只能读作相对效价，而不是治疗指数上的优势。五个细胞系的来源、传代代数与支原体检测也未报告，而不同实验室的 DLD1 对同一药物的敏感性可以相差数倍。

### 无法核实（需补充材料）

八个化合物的半数抑制浓度与剂量反应曲线；四组动物比较所用的具体检验与校正方式；ATG3KO 的克隆数、敲除效率与脱靶评估；Fig. 2f 的灰度定量与统计；ptfLC3 斑点的计数规则；荷瘤小鼠的随机化方法、盲法、体重与毒性数据；瘤内注射组的样本量；正常结肠上皮细胞的对照数据——正文与所附材料均未提供，本批判无法核实。

DeepSeek
