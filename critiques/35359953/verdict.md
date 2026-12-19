# IL25 通过上调转录因子 GLI1 增强小鼠结肠炎相关肿瘤发生（*Frontiers in Immunology*，2022）
证据基础：全文（*Frontiers in Immunology*，2022；DOI: 10.3389/fimmu.2022.837262，PMC 正文 HTML）

## 结论汇总

**三条核心问题**

1. **摘要的三句核心承诺，在正文里都找不到同向的读数（第二遍发现，最要害）**：摘要写 "Genetic deletion of IL25 inhibited tumor formation and growth"，正文写 "While total tumor numbers were no obvious change, the tumor size of IL25KO mice was smaller than WT in 10-week (Figure 2D)"——数量不变、体积变小是"生长受抑"，不是"形成受抑"；16 周出现数量差异的那一组叠加了奥沙利铂，不能反推 IL25 缺失本身抑制起始。摘要写 "IL25 is mainly expressed by cancer stem cells"，讨论却写 "In the intestine, tuft cells are the main producers of IL25 in the steady state"，两个"主要来源"指向两种细胞，而连接它们的只有一张共定位免疫荧光。凋亡这一项更直接：正文一处写 "enhanced apoptosis showed by Tunel staining was observed in tumors of IL25KO mice (Figure 2J)"，另一处写 "the proliferation, apoptosis, and colon length had no difference between WT and IL25KO (Figures 2D, I, J and Figure S2A)"，同一张 Fig. 2J 支撑两个相反的结论，而"无差异"那一版正是全文"表型靠干性而非增殖凋亡"这一核心归因的前提。

2. **造模参数与队列分母都不可复现（第一遍发现）**：Methods 写 AOM "on day 0"、"three rounds of a 2% DSS"、"starting on days 7, 28, and 49"，Fig. 2 图注写 "AOM on day 1, 2.5% DSS … starting on days 7, 28, and 42"。DSS 浓度与第三轮起始日都是决定疾病负荷的主参数，两份文本互相矛盾。人体部分，Methods 只定义了两批样本（49 例随访样本 + 74 例商业芯片），正文却出现 "we retrospectively studied the medical records of 123 CRC patients"，123 从未被定义，恰好等于 49 + 74 却没有任何合并与去重的说明；分级关联用卡方检验，其样本量完全取决于 123 是否成立。另有一处方法学硬错：胆固醇被写成用 "the TG assay kit (A111-1-1)" 测定，甘油三酯试剂盒不产生胆固醇信号，而血浆与组织胆固醇读数支撑着讨论里"奥沙利铂经脂质增加 DCLK1+ 干细胞"与"IL25 上调 HMGCR 与胆固醇"两条推论。此外全文十四节 Methods 中没有一节涉及生物信息学，GSE17258、GSE17538、GSE41258 三个数据集的分组规则、平台、样本量与 GSEA 参数全部缺席，而 Fig. 5A 只标 "nominal p < 0.05"。

3. **全身敲除无法支撑细胞自主的归因，伦理与图注层面的表述同时失守（第三遍发现）**：IL25KO 是全身敲除，AOM/DSS 又是炎症驱动模型，IL25 的缺失同时作用于肿瘤细胞、浸润免疫细胞与肠上皮；作者既往工作恰恰证明 IL25 通过诱导巨噬细胞分泌 CXCL10、通过 M2 极化促进肝癌与乳腺癌转移。Fig. 2A 显示 KO 小鼠体重下降更少、生存更好，这本身就是炎症负荷减轻的读数——肿瘤更少完全可以由"炎症驱动减弱"解释，不需要干性机制。全文没有骨髓嵌合、没有条件性敲除。报告层面：Ethics Statement 把 IACUC 批号写成 "SCXK2019-0209"（实验动物生产许可证编号前缀），人体部分两处都没有批号，动物段却引用赫尔辛基宣言与贝尔蒙报告；Fig. 7 的机制图注里出现了 "It also stimulates SHH secretion by the means that minus times minus equals plus, thereby GLI1 binding with SMO"——把"负负得正"写进图注，并把核内转录因子 GLI1 写成与膜受体 SMO 结合；Methods 小节标题把 Western blotting 写成 "Western Bolting"。

**可信度评级与判断**

评级：**低**。判断：**需修正后引用**，如需引用，只能这样写：在 C57BL/6J 小鼠 AOM/DSS 模型中，IL25 全身敲除与 10 周时较小的肿瘤体积、16 周时在奥沙利铂治疗下更少的肿瘤数量及更好的生存相关；体外重组 IL25 可上调 CRC 细胞系中 CD133、LGR5 与 GLI1 的表达并增强成球与类器官形成，该效应可被 SMO 抑制剂 vismodegib、GLI1 抑制剂 GANT-58 与 AMPK 激活剂 metformin 阻断。不宜引用其人体预后结论，也不宜引用"IL25 是 Hedgehog 通路内源性激动剂"这一表述。

理由：本文的实验体量不小——基因敲除小鼠的 AOM/DSS 模型、人源与鼠源类器官、成球实验、GLI1 半衰期与泛素化、四个药理学工具（GANT-58、vismodegib、metformin、A769662）、化疗干预，链条从在体到离体基本闭合，Fig. 6 的时间序列与 MG132 逆转实验在同类论文里属于做得较细的一组。给"低"而不是"中"，理由集中在三处不可回避的问题：其一，摘要有三句话与正文同批数据的读数方向不一致或找不到对应，这不是措辞宽严，而是结论与数据脱节；其二，造模参数（2% 对 2.5%、第 49 天对第 42 天）与队列分母（49/74/123）都不可复现，任何第三方都无法按本文重建实验或重算生存曲线；其三，唯一的人体外部验证是一个 p = 0.1174 的结果，被以"29.1 个月更短"的方式叙述成支持性证据，而摘要与讨论都没有保留这个 p 值。三点叠加之后，本文可作为"IL25 在结肠炎相关癌模型中可能影响肿瘤生长与化疗反应"的初步观察被引用，但不能作为"IL25 维持 CRC 干性"或"IL25 是预后因素"的证据。

**无法核实清单**

- AOM 给药日、DSS 浓度与三轮间隔的最终版本（Methods 与 Fig. 2 图注不一致）
- 123 例的来源、与 49 例及 74 例芯片的重叠关系、去重规则
- IHC 高表达阈值（图注写 ">6"，而肿瘤组均值为 4.608）的确定依据与是否先于生存分析
- 49 例的分期构成，"Stage IV patients" 亚组的确切分母
- 中位生存时间 19.76 与 38.65 的单位
- 胆固醇的实际检测试剂与方法（正文写 TG 试剂盒）
- 三个 GEO 数据集的分组规则、平台、样本量与 GSEA 参数
- 动物实验的随机化、盲法、样本量依据与中途死亡动物的处理
- 是否有骨髓嵌合或条件性敲除以区分细胞自主与微环境依赖
- 人源类器官的患者例数、批次数与知情同意范围
- ABCC2/ABCC5 的外排功能读数与奥沙利铂 IC50
- IACUC 审批批号与人体样本伦理批号

**最关键的三条修改建议**

1. 重做摘要与正文的一致性核对：把 "inhibited tumor formation" 改为与 Fig. 2D 相符的"减小肿瘤体积、在化疗下减少肿瘤数量"；把 "mainly expressed by cancer stem cells" 改为"在 CD133+/DCLK1+ 细胞中可检出 IL25 信号"，或补一组分选后各亚群培养上清的 IL25 ELISA 与自我更新能力的配对实验；对 Fig. 2J 的 TUNEL 给出阳性率数值与统计，并在正文中只保留一个方向的结论。

2. 统一并公开造模与队列的方法学：Methods 与图注采用同一套 AOM/DSS 参数（给药日、DSS 浓度、三轮间隔、处死时点）；给出 49、74、123 三者的对应表与去重规则，公开 123 例的分期、随访与 IL25 评分病例级数据（去标识）；把胆固醇检测改为正确的试剂盒或更正货号；补一节完整的生物信息学方法（数据集版本、平台、样本量、高/低分组规则、基因集库、置换次数、FDR），并把 Fig. 5A 的 nominal p 改为 FDR。

3. 用一组骨髓嵌合或 IL25 条件性敲除实验，把"肿瘤细胞内在"与"微环境依赖"分开：例如把 WT 骨髓移植进 IL25KO 受体、或反之，在 AOM/DSS 后比较肿瘤负荷；同时在细胞层面补 IL-17RB 的表达检测与阻断实验，说明 IL25 的信号是如何从受体走到 p-AMPK 的。若不做，标题与摘要中的细胞内在归因应改为"IL25 缺失在整体水平减轻结肠炎相关肿瘤负荷"。

DeepSeek
