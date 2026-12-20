# 肠道菌群代谢物辣椒酸酯经靶向 HIF-1α 调控 SLC2A1 表达抑制膝骨关节炎性铁死亡（Aging cell，2023）
证据基础：全文（出版社网页全文；DOI: 10.1111/acel.13807）

## 第一遍：研究设计与统计方法

### 78 例观察性样本的分组定义与来源都没有交代

Patients 一节写"78 patients were recruited from our hospital"，Ethics approval 写"single-center, cross-sectional study"，摘要却写"78 patients were evaluated retrospectively"。回顾性与横断面是两种不同的时间结构，前者允许抽取既往病历，后者要求同一时点采集，文本没有澄清。更要紧的是对照组：Methods 只写"38 patients in the control group and 40 patients in the OA group"，接下来的五条纳入标准全部在描述 OA 合并髌上滑囊炎（髌上滑囊厚度 >2 mm、关节腔注射与口服非甾体药无效、鹅足复合体低回声改变等），没有一条说明对照组从哪来、如何与病例匹配。Table 1 给出的对照与 OA 在年龄（53.26±3.65 对 54.36±7.25）、BMI、体重、身高上均无差异，但没有交代抽样框，读者无法判断这是门诊便利样本还是体检人群。

### 病例数在三处口径不一致

摘要写"the health group (n = 39) and the OA group (n = 40)"，两者相加为 79，与方法所述 78 例冲突；Methods 写对照 38 例、OA 40 例；Table 1 的表头为 Normal (N = 38)、OA (N = 40)、All (N = 78)。三处数字并列出现而正文未作说明，意味着从摘要进入本文的第一组数字就不可靠。

### 骨关节炎的判定标准是复合的，却没有阅片一致性

纳入条件写"at least grade 2 evaluated by the Kellgren and Lawrence method for categorization of knee OA and supra-patellar bursitis"，另要求髌上滑囊厚度大于 2 mm、鹅足复合体低回声改变、内侧副韧带膨出。这是影像与临床体征的复合标准，但全文没有说明 Kellgren-Lawrence 分级由几位医师判读、是否施盲、一致性系数多少；对照组的同一分级结果也未报告，读者无法知道对照组是否真的"无 OA"。Figure 1n 的 OARSI 评分被用于人体滑膜与软骨，而 OARSI 评分体系是为动物组织学设计的，用于人标本时的切片与染色条件未描述。

### 临床指标的检测方法与报告方式错位

Clinical indicators 一节列出血清白蛋白、血红蛋白、前白蛋白、超氧化物歧化酶、单胺氧化酶、谷胱甘肽还原酶、总铁结合力、转铁蛋白、可溶性转铁蛋白受体与血清铁，检测机构标注为 LabCorp 与 Covance，随后写"The concentrations were calculated using the standard method of calculating areas under the peaks"。峰面积积分是色谱定量的说法，与免疫比浊、比色法测定铁代谢指标不匹配。这句话很可能是从代谢组学稿件移植而来，它使读者无法确认这些指标究竟用什么平台测定，而全部临床结论都建立在这些数值上。

### 逻辑回归出现准完全分离，却未作惩罚或变量精简

Table 3 的输出暴露了模型问题：血清铁的系数为 −21.71691，优势比 3.70×10⁻¹⁰，95% 置信区间 2.29×10⁻²⁴⁵ 至 2.60×10³⁰，P = 0.9906；谷胱甘肽还原酶系数 22.881624，优势比 8.66×10⁹，区间 1.06×10⁻¹ 至 2.19。这种量级的系数与跨数百个数量级的区间是准完全分离的典型表现：某一变量在两组间几乎完全分开，极大似然估计被推向边界。正确做法是改用 Firth 惩罚似然、或按事件数精简变量（78 例、两组、9 个预测变量已接近每变量 10 事件的下限），作者既未诊断也未处理，仍然据此报告"独立预测因素"。

### 列线图的验证没有真正的留出集

Prognostic nomogram 一节写按 4:1 划分训练与验证，随后给出 C 指数 0.997（95% 置信区间 0.265 至 1.728）、bootstrap 校正后 0.902、曲线下面积 0.978。C 指数的取值域是 0 到 1，置信区间上界 1.728 在定义上不可能出现，说明该区间不是按 C 指数的抽样分布算出来的。三套判别指标并列报告，却没有一处说明哪个来自训练集、哪个来自那份占五分之一的验证集；16 例的验证集也不足以支撑任何稳定的判别估计。

### 动物实验的给药途径与剂量在文本里自相矛盾

Fer-1 的写法是"mice were injected intraperitoneally with 10 mg/kg ferroptosis inhibitor ... for 4 h"，随后又写"Mice were given an intraperitoneally injection of Fer-1, ABX, or vehicle using 33-gauge needles and 10 μL CASTIGHT syringes"。10 μL 是关节腔或玻璃体腔的体量，用于小鼠腹腔注射不合常理。CAT 的剂量同样分裂：体内腹腔注射写 2 mg/kg，同一段的 AAV 实验里又写关节腔注射 CAT 0.1 mg/kg。AAV 的给药量写"intraarticularly with 10 mL"，10 毫升注入小鼠膝关节在物理上不可能。这些不是排版瑕疵，因为它们决定了实际暴露剂量，而剂量是剂量反应结论的前提。

### 抗生素清除菌群与 Fer-1 抑制铁死亡被绑在同一组里

Fer-1 实验的四组设计中，Methods 写"Then the mice were treated with antibiotics (vancomycin 100 mg/kg; neomycin sulfate 200 mg/kg; metronidazole 200 mg/kg; ampicillin 200 mg/kg) intragastrically once each day for 1 week to deplete the gut microbiota"，但没有说明抗生素给了哪几组、是否四组都给了。若四组都清除菌群，则该实验测的是"无菌状态下抑制铁死亡的效果"；若只给部分组，则 Fer-1 与菌群清除两个因素被混在一起。后续 Figure 2d–f 把 GSH、GSH/GSSH、MDA 的变化全部归给 Fer-1，这一归因缺少设计支撑。

### 细胞实验的基因名与种属都对不上

SLC2A1 knockout chondrocytes cells 一节写"Gima chemically produced specific small interfering RNA (siRNA) targeting the mouse SLC1A3 gene"——靶点是 SLC1A3 而非 SLC2A1，两者是不同基因（前者为谷氨酸转运体，后者为葡萄糖转运体）。同段标题用"knockout"，正文用 siRNA，属敲低而非敲除。细胞来源也前后不一：Isolation and culture 一节写软骨细胞取自 5 日龄 C57BL/6J 小鼠，而 Figure 7e–h 对应的段落写"we used primary chondrocytes from osteoarthritis patients"。种属在同一组实验里切换，直接影响到"人软骨细胞"这一结论能否成立。

### 统计模型与设计不匹配

Statistical analysis 只写"one-way ANOVA ... followed by Tukey's multiple test"，所有指标按单因素处理。但 CAT 实验是 DMM（有/无）× CAT（有/无）的两因素设计，Fer-1 实验还叠加了抗生素因素，单因素方差分析无法给出交互项，也就无法回答"CAT 的效应是否依赖手术造成的 OA 状态"。图注的样本量同样混乱：Figure 2 写"All data are from n = 3 independent experiments"，Figure 5 与 Figure 6 写"n = 9 independent experiments"，Figure 7 又回到 n = 9；动物每组 9 只与"三次独立实验"不是同一件事，文本没有区分生物学重复与技术重复。

### 生信与测序部分缺少关键的定量信息

Data analysis 写从 GEO 取 GSE98918（12 例 OA 与 12 例非 OA 半月板），另处又提 GSE24265；把 FerrDb 的 388 个铁死亡基因与芯片取交集得到 34 个差异基因，再分别送入 DAVID、Metascape、WebGestalt 做富集。三个工具并列使用但差异基因筛选阈值、背景基因集与校正方法都未统一，34 个基因的富集结果对工具选择高度敏感。16S 部分只写到门水平的相对丰度、层次聚类与 Fisher 精确检验，未做差异菌属的效应量估计；代谢组用 OPLS-DA 加 VIP > 1，CAT 与 OARSI 评分的相关只报 P = 0.0017，未给相关系数，读者无从判断相关强度。

DeepSeek
