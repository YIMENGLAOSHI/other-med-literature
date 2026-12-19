# 糖尿病中升高的激肽释放酶结合蛋白通过诱导巨噬细胞 M1 极化损害创面愈合（*Cell Communication and Signaling*，2019）
证据基础：全文（*Cell Communication and Signaling*，2019；DOI: 10.1186/s12964-019-0376-9）

## 第一遍：研究方法与统计

### 四组血浆数据的分布形态不支持文中选用的检验
Fig 1a 的组均值为 6.4 ± 2.0、17.9 ± 13.8、12.3 ± 10.6 与 25.9 ± 14 μg/mL，四个组的标准差有三个接近或超过均值的一半，DM w/DFU 组的标准差达均值的 54%，这是典型右偏分布。Data analysis 一节只写 "All the data are expressed as the mean ± standard deviation. Student's t-test was applied for comparisons between two groups, and one-way ANOVA followed by LSD t-test"，没有正态性检验，没有对 KBP 做对数变换，也没有用非参数方法做敏感性分析。末尾 "A P value less than 0.05 indicated statistical significance" 是全文唯一的显著性口径，未提效应量与置信区间。130 例（61 + 44 + 25）的横断面样本本可以支持年龄、性别、BMI、HbA1c、糖尿病病程与肾功能的校正，但这些变量只以 Additional file 1: Table S1 的形式存在，正文一句未用。以偏态分布做均数比较、又不校正混杂，Fig 1a、Fig 1b 的组间差异里有多少来自血糖控制、病程或肾功能，读者无从剥离。

### 单核细胞计数的量级与常规参考区间相差一个数量级
正文写 "The collected data refer to the clinical data detected by a blood cell analyser"，给出外周血单核细胞 3.8 ± 1.1、5.0 ± 2.1、4.1 ± 1.6、6.2 ± 2.1（×10⁹/L）。这一区间比成人单核细胞绝对计数的常用参考上限高约五到十倍，更接近白细胞总数或淋巴细胞计数的量级。文本没有交代分析仪的设门策略、"monocyte" 的判定标准（CD14 还是形态学三分类），也没有给绝对值的中位数与范围。Fig 3g 与 Additional file 3: Figure S3 改用流式 CD115 标记，与人体数据的血细胞分析仪口径不同，两者无法互相校验。Fig 1c 把四组合并后算 R = 0.48、P < 0.01，合并组间差异后的相关系数主要反映"病越重两者都越高"，属于生态学相关，不能读作个体层面的剂量关系。

### 逐日创面闭合率被逐点两两比较
Fig 2b、2d、2f 的创面闭合率来自同批动物的重复测量，图注只写 "Data are presented as the mean ± SD. n = 5; * p < 0.05, **p < 0.01"，没有说明每个时间点做了几次比较、是否校正。同一只小鼠第 2、4、6 天的读数不独立，正确的处理是双因素方差分析（组别 × 时间）加重复测量结构，或改用"闭合达 50% 所需天数"作单一终点并做生存分析。Fig 3e、3f、4g–4j、8e、8f 的时间曲线同样只给逐点星号。此外 Methods 内部对采样频率的写法不一致："the wounds were photographed every other day" 与 "Wound closure rates were monitored by tracing the wound area daily through photographs" 并存，读者无法确定时间分辨率。若本意是隔日拍照，14 天内只有 7 个观测点，逐点检验的可比性更弱。

### M1/M2 比值是唯一的极化统计量，方差来源未交代
Fig 5a–c 的纵轴是 "M1/M2 ratio"，由若干 M1 与若干 M2 标志物 mRNA 相除得到。比值没有误差传递，其离散度由分母决定，而分母（ARG1 等 M2 标志物）本身在组间也可能变化，于是"比值升高"既可能来自分子升高，也可能来自分母降低。图注只写 "n = 3; * p < 0.05"，未说明是先对每个生物学重复算比值再统计，还是先求组均值再相除；Additional file 4: Figure S4A–C 给出各标志物的原始柱状图，但正文没有逐一交代其变化方向。以比值作终点还有一个后果：当 M1 与 M2 标志物同向变化时，比值可以完全不变，据此判断极化未改变就会漏掉真实变化。

### 体外剂量只在迁移实验中出现，极化实验的浓度缺失
动物侧的给药方案写得完整：高脂饲料 D12492（60% 热量）一个月后 STZ 40 mg/kg/d 连续 7 天，KBP 中和抗体 0.4 mg/kg/d 或重组 KBP 20 mg/kg/d 腹腔注射 15 天，创面为 6-mm 环钻全层切除，IgG 与 BSA 作对照，糖尿病小鼠"randomly divided into two groups"。细胞侧却缺一处关键参数：Transwell 写 "Macrophages were preincubated with 640 nM KBP for 48 h prior to seeding"，而 Fig 5、Fig 6、Fig 7 的极化与通路实验所用的 KBP 浓度、预处理时长全文未给。缺少这个数字，读者无法判断 640 nM 与 20 mg/kg/d 是否等效，也无法判断不同图之间的剂量是否一致。Methods 只写 "recombinant KBP"，未注明表达系统、纯化标签与内毒素水平，而内毒素本身即可把巨噬细胞推向 M1，这一条在 Fig 5 的解读中必须排除。

### 机制实验的物种与试剂匹配存在缺口
ChIP 只用一对 iNOS 启动子引物（5′-TGTACATGCAAGGCAAGCAC-3′ 与 5′-TGGCCTCAATAGTTGGGAGAAC-3′），没有阴性区域引物，没有 IgG 对照的扩增条带说明；方法句写 "histones were crosslinked to DNA with 1% formaldehyde"，而 Hes1 是转录因子而非组蛋白，交联对象与检测对象不一致。双荧光素酶在 293 T 细胞完成，Hes1 过表达与 siRNA 在 RAW264.7 完成，正文未说明报告质粒中的 iNOS 启动子来自人还是小鼠。免疫荧光与免疫印迹用同一批抗体（F4/80 #ab6640、iNOS #ab3523、ARG1 #sc-20,150），但未给批号，也未给同型对照。ChIP 只在 RAW264.7 中做了一次，siRNA 与过表达实验也都在同一株细胞完成，机制结论因此完全依赖一株小鼠巨噬细胞系。

### 无法核实（需补充材料）

- 四组血浆 KBP 的个体值分布、是否做过对数变换或非参数检验；
- 血细胞分析仪的单核细胞设门定义与参考区间；
- 各时间点创面闭合率的比较次数与校正方式；
- M1/M2 比值的计算层级（按重复还是按组均值）；
- Fig 5–7 所用重组 KBP 的浓度与处理时长；
- ChIP 的 IgG 对照、阴性区域与交联对象；
- iNOS 启动子报告质粒的物种来源与序列范围；
- 抗体批号、同型对照与二级抗体的宿主匹配；
- 130 例患者的年龄、病程、HbA1c、肾功能与用药（仅在 Additional file 1: Table S1）；
- KBP-TG 小鼠的构建细节、拷贝数与血浆 KBP 实测浓度。

DeepSeek
