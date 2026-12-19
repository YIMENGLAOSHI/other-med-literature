# 糖酵解酶 HK2 磷酸化 nSMase1 促进星形胶质细胞外泌体生成并加重急性缺血性卒中损伤（*Advanced Science*，2025）
证据基础：全文（*Advanced Science*，2025；DOI: 10.1002/advs.202501894，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 三条"升高"证据的强度被合并成一个断言

"Result" 首个小节标题写 "The Number of Exosomes in the CSF and Plasma is Increased in Acute Ischemic Stroke"，但支撑它的三条读数强弱悬殊：小鼠脑脊液显著升高（Figure 1G），人血浆显著高于健康人（Figure 1H），而小鼠血浆"轻微但无显著升高"——这句话就写在正文同一段里，图注 Figure 1F 也标了 "n.s."。三者被一个小节标题统一叙述，读者带走的印象是"血浆与脑脊液都升高"。人血浆这一条还是全篇唯一的人体证据，却是单点横断面比较：未交代采血到离心的间隔、是否空腹、血小板活化状态与溶血程度，而这三项恰恰是血浆外泌体计数最大的前分析变异来源。摘要据此写 "an increase in the number of exosomes within the cerebrospinal fluid (CSF) and plasma"，把最弱的一条与最强的一条放在同一句里。

### 星形胶质细胞"主要来源"在体内没有被直接检验

体内证据只有 Figure 2M、2N：在 MCAO 小鼠缺血半暗带皮层计数 GFAP 阳性细胞内的 Flotillin 阳性 ILV，并与正常皮层比较。这只证明星形胶质细胞内的 ILV 变多，没有证明释放到脑脊液与血液中的外泌体来自星形胶质细胞。作者给出的"主要来源"依据是两条间接材料：一条是引文（"exosomes isolated from mouse brain tissue after transient MCAO surgery are predominantly derived from astrocytes"），另一条是公共单细胞数据 GSE174574 的 GO 富集与标志基因表达（Figure S1C、S1D）。富集分析说明星形胶质细胞的胞外囊泡相关基因表达高，不说明囊泡去了哪里。若要坐实来源，需要对外泌体本身做细胞来源标志物的分型（例如星形胶质细胞特异的膜蛋白），本文没有。

### 机制链条上"神经酰胺"这一环完全空着

作者的因果链是：HK2 磷酸化 nSMase1 → nSMase1 活性升高 → 鞘磷脂水解生成神经酰胺 → 膜内陷形成 ILV。这条链上实测的只有首尾两端：HK2 与 nSMase1 的结合与磷酸化信号，以及 ILV 数量的变化。中间三样全部缺失——没有测神经酰胺含量，没有测 nSMase 的酶活性，也没有做 nSMase1 敲低或药理抑制后 ILV 是否随之下降的上位性实验。于是"磷酸化 nSMase1 从而促进外泌体生成"只能算一个与数据相容的假说；磷酸化增加与 ILV 增加同时出现，不足以排除磷酸化只是伴随现象。

### GW4869 的挽救与本文自身的前提相互抵触

Figure 6H–K 用 transwell 共培养加 GW4869 处理，显示缺氧导致的内皮 Occludin 与 Claudin-5 下调被"substantially restored"，作者据此把损伤归因于星形胶质细胞释放的外泌体。问题在于 GW4869 的主要靶点是 nSMase2，而本文在 "HK2 Directly Binds to and Phosphorylates nSMase1" 一节明确写星形胶质细胞的 nSMase2 蛋白 "hardly detectable"，并以此论证 nSMase1 才是负责者。若星形胶质细胞确实不表达 nSMase2，GW4869 在该共培养体系里的作用点最可能是内皮细胞自身的 nSMase2 或非特异效应，而不是"阻断星形胶质细胞外泌体释放"。这条挽救实验因此不能作为外泌体中介的独立证据，反而与主机制互相拆台。

### 体外给药的剂量无法回到体内暴露

Figure 6A 写用 "varying concentrations" 的缺氧星形胶质细胞外泌体孵育 bEND.3 细胞 24 小时，Figure 6D 写 "different concentrations"，两处都没有给出具体浓度、颗粒数或蛋白量。qNano 只报告了 sham 与 MCAO 之间粒子浓度的相对高低（Figure 1F、1G），没有给出可换算的绝对浓度。这意味着读者无法判断破坏紧密连接所需的外泌体量是否在缺血脑组织间液中可达；如果实验用的是远超生理的富集剂量，Figure 6 的体外表型对体内 BBB 破坏的解释力就要打折。

### 体内因果的对照组缺一半

Figure 7 的设计是右侧皮层注射 AAV9-shHK2、左侧注射生理盐水作对照，随后做 MCAO。缺的是 AAV9-shNC 组：没有它，就无法区分梗死体积缩小（Figure 7I、7J）与 Bederson 评分改善（Figure 7H）是 HK2 敲低带来的，还是病毒注射本身引起的局部炎症预适应、或是 mCherry 表达与手术创伤的叠加。体内敲低效率也没有量化——Figure 7B、7C 的 Western blot 是体外原代细胞的结果，体内只做了 mCherry 与 GFAP 的共标（Figure 7E）。再加上只观察再灌注 23 小时这一个时点、没有长期行为学与生存数据，"减轻脑损伤"这一结论的边界仅限于急性期的形态学与粗评分。

### 结论用词超出所测

Discussion 收束句写 "establish HK2 as a pivotal injury molecule in ischemic stroke"，摘要写 "offering a potential therapeutic target for stroke"。支撑这些措辞的只有遗传学敲低一种手段，没有任何 HK2 抑制剂在体内的疗效、剂量反应或治疗时间窗数据；lonidamine 仅用于体外激酶 assay。同一段里作者自己列出了乳酸酸化、蛋白乳酰化、NADPH 氧化应激三条既有的糖酵解致病通路，却没有做其中任何一条的排除实验，于是"非代谢功能"这个否定性主张既没有正面证明，也没有排除竞争解释。此外 Discussion 提到星形胶质细胞外泌体在卒中恢复期具神经保护作用、A1/A2 极化对 BBB 影响相反，这些与本文"外泌体破坏 BBB"的方向冲突，作者用 "may" 一句带过，未在实验上区分时相。

### 无法核实（需补充材料）

人血浆外泌体计数的例数与临床匹配；外泌体的细胞来源分型；神经酰胺含量与 nSMase 酶活性；nSMase1 敲低后的 ILV 表型；GW4869 在星形胶质细胞上的剂量与对 nSMase1 的抑制谱；astro-exo 的绝对给药量；体内 AAV9-shNC 对照与敲低效率；HK2 抑制剂体内给药数据；猴缺氧样本的只数与量化结果——以上均未在正文或可见补充材料中提供，本批判无法核实。

DeepSeek
