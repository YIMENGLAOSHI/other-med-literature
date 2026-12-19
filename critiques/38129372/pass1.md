# RNF115/BCA2 缺失通过促进自噬并抑制炎症反应减轻小鼠急性肝损伤（*Cell Death & Disease*，2023）
证据基础：全文（*Cell Death & Disease*，2023；DOI: 10.1038/s41419-023-06379-7）

## 第一遍：研究方法与统计

### 存活动物在三个不同时间点上被交叉比较

结果第一段写"85.7% of Rnf115+/+ mice were dead 6 h after intraperitoneal administration of LPS/D-GalN, whereas only 28.6% of Rnf115−/− mice were dead at 8 h post-treatment. Approximately 71.4% of Rnf115−/− mice were alive at 12 h post-treatment (Fig. 1a)"。按 Fig. 1a 的 n = 14 折算，这三个比例分别对应 12/14、4/14 与 10/14。

问题在于比较不在同一横断面上：野生型的数据取自 6 小时，敲除鼠的数据取自 8 小时与 12 小时，而野生型在 8 小时与 12 小时的存活率全文没有给出。读者无法判断"28.6% 死亡"是对应于同一时点的对比，还是两个不同观察窗的拼接。生存分析的方法节只写"A Gehan–Breslow–Wilcoxon test was used to compare the Kaplan–Meier survival curves"，该检验对早期事件加权，适合这种急性死亡模型，但它只给一个 p 值，没有风险比、没有中位生存时间、没有置信区间，也没有各组在各时点的生存表。

### "自噬活性"只有稳态标记，动物体内没做通量

支持"自噬增强"的证据是 Fig. 3d 的 LC3B 免疫印迹积累与 Fig. 3i 的 p62/SQSTM1 降低，配合 3-MA 处理后的反向变化。LC3B-II 是稳态量：蛋白水平升高既可能来自自噬体生成增多，也可能来自降解受阻；p62 降低同理。要判定通量，需要在同一体系中比较"加与不加溶酶体抑制剂时 LC3B-II 的增量"，本文只在体外（HEK293T，BafA1 10 μM，Fig. 5b）做了这一类判断，动物体内没有给任何溶酶体抑制剂。

这一点直接影响摘要的措辞："the autophagy activity in Rnf115−/− livers was increased"。在体内只能观察到"自噬相关蛋白的稳态水平改变"；把稳态读成活性，是这一类文献最常见的越界。

### 3-MA 实验只做了析因设计的一半

Methods 写"To inhibit autophagy, 3-MA (30 mg/kg) was given i.p. to mice 2 h before the administration of LPS/D-GalN"，结果段写"we injected 3-methyladenine (3-MA, an inhibitor of PIK3C3 complex and autophagy) into Rnf115−/− mice"，随后"The serum AST and ALT levels in these mice were comparable with those in Rnf115+/+ mice (Fig. 3g and h)"。

也就是说，只做了"敲除鼠 + 3-MA"这一个格子。缺了"野生型 + 3-MA"，就无法区分两种解释：3-MA 特异性地抵消了敲除带来的保护，或者 3-MA 本身的肝毒性把所有组都推到了同一个损伤水平。这两解释对应的结论完全不同，而区分它们只需要一个 2×2 设计加一次交互项检验。作者没有做，也没有讨论这一缺口。

### 半衰期与蛋白酶体抑制的结果互相打架

Fig. 5b 显示 RNF115 过表达降低 LC3B，BafA1 不能恢复（"Lane 4 vs. Lane 3"），MG132 能大幅恢复（"Lane 6 vs. Lane 5"），据此写"indicating that RNF115 might affect proteasomal degradation of LC3B"。但紧接着的 CHX 追踪实验给出的是相反的信息："there was no net difference in LC3B decay speed in RNF115 overexpressed cells"（Supplementary Fig. S7a, S7b）。

若 RNF115 真的加速 LC3B 的蛋白酶体降解，过表达应缩短其半衰期；观测到半衰期无差异，就不能用 MG132 的可逆性单独支撑降解机制。作者的处理是把结论软化为"RNF115 may function on the post-translational modification of LC3B"，但并未给出任何修饰的直接测定，这句软化只是把矛盾留在了原处。

### 泛素化这一步始终没有被测

全文没有任何 LC3B 泛素化实验：没有体内或体外泛素化 assay，没有催化失活突变体（RING 结构域半胱氨酸/组氨酸突变），没有 E2 酶的配对，也没有在 MG132 之外区分 K48 与 K63 连接类型。RNF115 的 E3 身份来自既有文献，本文证明的是"结合"：共免疫沉淀（Fig. 4a, b）、内源共沉淀（Fig. 4c）、GST pull-down（Fig. 4d, e）、以及 LIR1 基序依赖的结合（Fig. 4g）。

这些实验足以支撑"RNF115 与 LC3B 形成复合物且依赖 FAEL71-74"，但不足以支撑摘要中"RNF115 interacts with LC3B, downregulates LC3B protein levels and cell autophagy"之后的机制暗示。结合与降解之间缺的正是那一步泛素化测定。

### 统计只列两种检验，样本量在多数图中缺席

"Statistical analysis"一节只有两句：生存曲线用 Gehan–Breslow–Wilcoxon，其余用"Unpaired Student's t-tests (two-tailed)"。但 Fig. 1c 与 1f 是四组比较，Fig. 3g 与 3h 是三组，Fig. 2a–e 是四组，Fig. 6a–i 是两组乘多个时间点。多组比较用两两 t 检验且无校正，第一类错误随比较数累加。

样本量的问题更实际：Fig. 1a 给了"(n = 14)"，其余图注——Fig. 2、Fig. 4、Fig. 5、Fig. 6——没有任何 n，只列"*p < 0.05, **p < 0.01, ***p < 0.001, ns"。Fig. 3 用"Data are representative of three independent experiments"收尾，而 Fig. 3a、3b 是体内 TEM 与 TUNEL，"三次独立实验"指的是三次染色还是三只动物，读者无从判断；Fig. 3c 只写"Quantiﬁcation of TUNEL-positive cells per 1000 nuclei"，没有分母来自几只鼠。

### 单一性别、单一剂量、单一时点

Methods 写"Male C57BL/6 mice (8–12 weeks old) were intraperitoneally (i.p.) injected with LPS (30 μg/kg) and D-GalN (350 mg/kg)"。全鼠只用雄性，全文未讨论性别差异；LPS/D-GalN 只有这一个剂量组合，取材集中在 5 小时。没有剂量反应曲线，就无法知道保护效应是否只在轻度损伤时显现；没有时程，就无法判断 LC3B 的变化是损伤的原因还是结果。

### 无法核实（需补充材料）

野生型在 8 h 与 12 h 的存活率；生存分析的风险比与中位生存；Fig. 2 至 Fig. 6 各组的动物数与独立实验次数；TUNEL 定量的动物来源；3-MA 处理组与对照组的 ALT/AST 具体数值；LC3B 泛素化与降解的直接证据；AAV8 在肝脏的转导效率与回复水平；剂量反应与时程数据。以上均未提供，本批判无法核实。

DeepSeek
