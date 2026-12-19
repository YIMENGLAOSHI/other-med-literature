# Kallistatin 缺失诱导视网膜色素上皮细胞氧化应激相关上皮-间质转化：年龄相关性黄斑变性的新角色（*Investigative Ophthalmology & Visual Science*，2023）
证据基础：全文（*Investigative Ophthalmology & Visual Science*，2023；DOI: 10.1167/iovs.64.12.15，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 三个物种、两套遗传操作，却没有一组共同的对照

本文的证据来自三套互不重叠的材料：Cyagen 用 CRISPR/Cas9 构建的 KAL 杂合 SD 大鼠、Oklahoma 实验室赠送的人 KAL 转基因 C57BL/6J 小鼠、以及人源 ARPE19 细胞系。「Animals」一节只交代「We considered only the homozygous KAL knockout as KAL-KO rat models and wild-type (WT) SD rats as controls」——对照是 WT SD 大鼠，没有说是同窝、同批、同来源，也没有给出基因型鉴定方法、 founder 品系编号、敲除所删除的外显子范围，更没有 CRISPR 脱靶检测。对于全身性基因敲除，同窝对照（littermate）是同源背景、同微生物背景的唯一保证，缺了它，任何表型都可能部分来自建系过程中的遗传漂变。转基因一侧同样含糊：人 KAL 转基因小鼠的启动子、拷贝数、表达谱一概未提，而讨论中作者自己指出 SERPINA4「conserved in human, chimpanzee, Rhesus monkey, dog, and rat but not in mouse」——这意味着该小鼠体内本无内源 KAL，所谓"过表达"其实是异源转基因的异位表达，其组织分布与分泌动力学与大鼠或人的生理状态并不同构。三种材料的遗传背景、KAL 来源与表达调控方式各不相同，"敲低有害、升高有益"这一对称结论实际上是由两种不同逻辑拼起来的。

### 同一种细胞在不同图里取自不同年龄的动物

Figure 2 的图注写「6-month-old male WT (n = 3) and KAL-KO (n = 3) SD rats were used in A–D and K」，紧接着写「Two-week-old male WT (n = 4) and KAL-KO (n = 4) SD rats were used in E–J」。也就是说，E-cadherin、N-cadherin、MnSOD、Snail 的蛋白与组织学比较取自 6 月龄动物，而 ROS 水平、MnSOD 活性、transwell 与划痕迁移取自 2 周龄动物的原代 RPE。这两组数据的年龄差近六个月，而 RPE 的氧化应激水平、MnSOD 活性与迁移能力都随年龄变化，作者却把它们并置成一条"KAL 缺失→EMT+氧化应激"的因果链。Figure 5 亦沿用 2 周龄「n = 4」的原代细胞做 Snail 干扰实验。真正需要回答的问题——6 月龄 KAL-KO 大鼠的 RPE 迁移能力与 ROS 是否也同样升高——在本设计中无法回答。

### 碘酸钠的剂量写法前后不一致，模型本身也不是 AMD

「Animals」一节写「We administered SI at 35 mg/kg (body weight)」，Figure 1 图注写「received 1% SI in saline at 35 mg/kg」。浓度（1%）与按体重剂量（35 mg/kg）是两套表述，要给读者复现的抓手，必须同时给出注射体积或浓度—体积换算；两者并列而不换算，实际注射量无法推算。更根本的问题是模型的性质：碘酸钠是一次性化学毒物，主要经坏死与凋亡直接杀伤 RPE，Figure 6 图注还写明「seven days after injection」——七天即取材。AMD 是一种以年龄、补体遗传易感与慢性低度炎症为背景的进行性疾病，七天的化学损伤模型能模拟 RPE 急性丢失，但不能模拟地图样萎缩的缓慢扩展。全文没有视网膜电图（ERG）、没有视功能行为学、没有光感受器层的定量计数、没有补体或炎症读数，"AMD-like"这一标签因此只落在形态学层面（RPE-IS/OS 厚度、胶原容积分数、色素颗粒）。摘要把它写成「construct the AMD rat model」，读者会误以为这是一个经过验证的疾病模型。

### 每组 n=3、多个终点各做一次 t 检验

「Statistical Analysis」一节写「Mean values were calculated (n ≥ 3)」「A t-test analysis was performed to compare the two groups」「one-way ANOVA … followed by the least significant difference test if the variance was similar … otherwise, the Games-Howell method」。这段话有三处不能支撑本文的统计需求。其一，"n ≥ 3"是下限而不是实际值，Figure 3、Figure 4、Figure 5 的细胞实验只写「Repeat at least three times」，无法判断这是三次独立生物学重复还是同一次实验的三个技术孔。其二，同一张图里往往并列四个指标（E-cadherin、N-cadherin、MnSOD、Snail），每个指标都单独做一次检验，没有任何多重比较校正；在 n=3 且指标众多的情形下，出现一两个 P<0.05 的概率并不低。其三，方差齐性"相似"与"否则"的判定标准（用 Levene 检验还是经验判断）没有写，LSD 作为事后检验在三个以上组时不做校正，却被用于描述"剂量—基因型—处理"的多格设计。Figure 4 的四格设计（CON、CON+TGFβ、KAL、KAL+TGFβ）用 one-way ANOVA 加 LSD，正是在最需要两两控制错误率的场景下用了最宽松的方法。全文未提随机化、未提盲法判读、未提样本量依据，图注里也没有任何一张给出误差棒的确切定义与 n。

### 氧化应激只有一种读出，且缺少必要的阴性对照

ROS 用 DCFH-DA（「10 µmol/L」）染色后上流式，结果只有 Figure 2I–J、Figure 3L–M、Figure 5G–J 几组直方图与均值柱状图。这一方案在方法学上有三个缺口：DCF 对超氧与过氧化氢并非特异，且对光与氧化还原循环敏感，必须有平行阳性对照（如外源 H₂O₂ 或抗霉素 A）与抗氧化剂回补（如 NAC、MnTBAP）才能把荧光强度解释为"氧化应激水平"；流式未给门控策略、未排除碎片与死细胞，而死亡细胞的 DCF 信号会异常升高；未做 MitoSOX 等线粒体特异的 ROS 探针，而 MnSOD 是线粒体基质酶，二者定位不匹配时"MnSOD 下降导致 ROS 升高"的推论就少了一环。MnSOD 一侧只有活性测定（WST-8 法，以抑制率 50% 定义为 1 U）与 western 条带，活性单位分母用 BCA 蛋白浓度，但未报告批间变异与标准品校准。方法中还出现「The cells were seeded in a six-well plate (5 × 105 cells/filter)」这样的单位错配：filter 是 transwell 小室的用词，六孔板没有 filter，读者无法据此复现接种密度。

### 因果链在体内没有闭合

全文的逻辑是 KAL→Snail→MnSOD→ROS→EMT。支撑这条链的干预实验全部在体外或离体细胞上：si-Snail 转染 KAL-KO 大鼠原代 RPE（Figure 5A、5B、5E、5G、5H），Ad-Snail 转染 Ad-KAL 的 ARPE19（Figure 5C、5D、5F、5I、5J），si-MnSOD 只在补充材料（Supplementary Fig. S5A、S5B）出现。体内没有任何一个环节被单独打断：既没有在 KAL-KO 大鼠体内敲低 Snail 看 RPE 形态是否恢复，也没有在 KAL-TG 小鼠体内敲低 MnSOD 看保护是否消失。而 KAL-KO 是全身、生殖系、终身敲除，发育期的代偿足以改变成年后的表型基线；在没有可诱导或 RPE 特异敲除的情况下，"KAL 缺失直接导致 RPE 发生 EMT"与"KAL 缺失改变了全身氧化还原状态从而间接影响 RPE"这两种解释无法区分。

### 无法核实（需补充材料）

KAL-KO 大鼠的基因型鉴定、缺失外显子、founder 编号与脱靶分析；WT 对照是否为同窝同源；人 KAL 转基因小鼠的启动子、拷贝数与组织表达谱；SI 的注射体积与实际给药量；ERG、视功能与光感受器计数等任何功能学终点；流式的门控策略与死细胞排除；DCF 的阳性对照与抗氧化剂回补；细胞实验每次的独立重复数与技术重复数；方差齐性的检验方法；随机化与盲法判读记录；动物伦理批准编号与安乐死方式。以上均不在正文与可见补充材料中，本批判无法核实。

DeepSeek
