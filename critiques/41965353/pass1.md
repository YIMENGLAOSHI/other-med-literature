# PDK4 通过促血管平滑肌细胞代谢重编程与 NLRP3 介导的焦亡驱动腹主动脉瘤（*Nature Communications*，2026）
证据基础：全文（*Nature Communications*，2026；DOI: 10.1038/s41467-026-71610-w，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 人源标本是配对设计，却按非配对检验处理

Methods 的 "Human samples" 一节写得很清楚："Human AAA samples were obtained from patients who were diagnosed with AAA … and underwent aortic repair. Control aortic samples were collected from adjacent non-aneurysmal segments of the same patient"，n = 8。

但 Fig. 1 的图注写 "E–G, I–L Two-sided unpaired Student's t-test"，Fig. 6 的图注同样把患者标本的比较列为非配对检验（"P Representative Western blot and quantification … in the abdominal aortas of patients with AAA and adjacent non-aneurysmal segments (control) (n = 8 patients)"）。对照与病例来自同一段主动脉、同一个人的两次取材，这是标准的配对结构。

用非配对检验处理配对数据有两个后果：一是丢弃了个体间的配对信息，检验效能下降；二是忽略了患者之间的基线差异（不同患者的主动脉壁弹性蛋白含量、取材部位、合并用药都不同），组内变异被算进了误差项。同一批 8 位患者的组织在 Fig. 1E、1F、1G、6P 里被反复比较，若改成配对 t 检验或 Wilcoxon 符号秩检验，P 值与效应量都会改变。这是一处纯粹的方法学选择问题，改起来不费事，但现在的写法使这四组人体数据无法被正确解读。

### 发病率与死亡率这类二元结局，全文没有给出检验方法

Fig. 2D 写 "Abdominal aortic aneurysm (AAA) incidence"，Fig. 2E 写生存曲线用 log-rank；正文给出的数字是 "lower mortality (0% vs. 18.2%) and AAA incidence (18.2% vs. 54.5%)"，n = 22 每组。Fig. 3 的 "higher mortality rate (42.9% vs. 14.3%), greater AAA incidence (85.7% vs. 52.4%)"，n = 21 每组。Fig. 9 的 4.5% 与 27.2%、22.7% 与 59.1%，Fig. 10 的 9.1% 与 40.9%、27.3% 与 86.4%，n = 22。

这些百分比的分母都能对上（4/22 = 18.2%、12/22 = 54.5%、9/21 = 42.9%、3/21 = 14.3%、19/22 = 86.4%，逐一对得上），说明样本清点是严谨的。缺的是检验：发病率的组间比较用的是卡方、Fisher 精确检验还是别的，四张图的图注都没有说；死亡率除了落在生存曲线的 log-rank 里，是否另做了比例检验也没有说。在 n = 21 到 22、事件数 3 到 19 的规模上，Fisher 精确检验与卡方的 P 值可以相差一个量级，读者无法判断"18.2% vs 54.5%"这个对比是否显著。

### 正态性检验在小样本上被用成了形式

Methods 的 "Statistical analysis" 一节写 "Data normality was assessed using the Shapiro–Wilk test. For data that passed the normality test, comparisons between two groups were performed using a two-tailed unpaired Student's t-test … For non-normally distributed data, comparisons between two groups were performed using the nonparametric Mann–Whitney U-test"。

这一段在原则上是规范的，问题在于样本量。全文大量比较的 n 是 4（Fig. 7G、7I、7J 的 "n = 4 biological replicates"）、5（Fig. 5A–H 的 Seahorse "n = 5"）、6。Shapiro-Wilk 在 n = 4 到 6 时的检验效能极低，一个明显偏离正态的分布也常常"通过"检验，于是几乎一切数据都会走进 t 检验分支。也就是说，"先做正态性检验再选检验"这个流程在小样本下并不能真正保护结论，反而给出了一个已经做过前提检查的印象。

同一篇内部的检验选择也不一致。Fig. 8 的图注写 "C, F, H Two-sided Unpaired Student's t-test. E Two-sided Mann–Whitney U-test (exact method); G, I Two-way ANOVA with Tukey's correction"，同一批 16 只小鼠、同一次取材的组织，C（最大直径）与 E（弹性蛋白降解分级）用了两种不同的检验，而弹性蛋白降解分级是有序等级变量，用 Mann-Whitney 是对的，最大直径是连续变量用 t 检验也对——问题是同一张图的图注没有解释为什么同一实验的不同读数走不同分支，读者只能推测是正态性检验的结果不同。若如此，应当在图注或方法中说明每个读数的检验依据。

### PDK4 缺失的直接酶学读数没有进主图

PDK4 的功能是磷酸化 PDHE1α、抑制 PDC。全文对这一点的直接测量只有一处：Fig. 9I 在 DCA 处理组测了 "p-PDHE1α, PDHE1α, and PDK4 protein levels"，结论是 DCA 组 p-PDHE1α 下降而 PDHE1α 与 PDK4 总量不变。

在 Pdk4SMKO 小鼠的主动脉里，p-PDHE1α 是否随之下降，主图与正文都没有报告。Fig. S5G、H 报告了 "The levels of PDH activity and acetyl-CoA were significantly increased in MASMCs isolated from Pdk4SMKO mice"，这两项是对的，但被放在补充图。于是一个逻辑上的错位出现了：证明"药物抑制了 PDK4 活性"用的是 p-PDHE1α（主图），而证明"基因敲除改变了 PDK4 功能"用的是 PDH 活性与 acetyl-CoA（补充图）。

对一篇以"代谢重编程"为核心论点的论文，敲除模型里的 p-PDHE1α/PDHE1α 比值应当与野生型并列呈现，它是"敲除确实改变了靶点活性"的第一道验证。缺了它，后面所有 Seahorse、乳酸、mtDNA 的差异都可以被质疑为敲除的旁效应。

### 缺少 Cre 单转基因对照，而他莫昔芬方案在方法里写了两遍

实验组是 Myh11-Cre/Pdk4fl/fl（Pdk4SMKO），对照是 Pdk4fl/fl 加同样的他莫昔芬处理。这个对照设计控制了药物本身，是对的。缺的是 Myh11-Cre 单转基因加他莫昔芬的对照组——Cre 重组酶在平滑肌细胞中过表达、以及他莫昔芬诱导的 DNA 损伤，都可能影响血管表型，尤其在一个以炎症与细胞死亡为结局的模型里。

同一件事在 Methods 里被写了两遍，且两版信息不同。第一版："To induce the Cre expression, Myh11-Cre/Pdk4fl/fl mice and Pdk4fl/fl control mice received intraperitoneal tamoxifen (T5648, Sigma-Aldrich) at 75 mg/kg/day for 5 consecutive days." 第二版："For tamoxifen induction, tamoxifen (20 mg/mL; T5648, Sigma, St. Louis, MO, USA) was prepared in corn oil (C8267, Sigma) and administered intraperitoneally to 6-week-old Pdk4fl/fl and Pdk4SMKO mice at 75 mg/kg/day for 5 consecutive days."

剂量相同，但只有第二版给了浓度与周龄。两段并列在同一节里，读者会以为是两组不同的处理。这种重复通常来自修订时新加了一段而没有删掉旧段，属于必须清理的编辑痕迹。

### AAV9-SM22α 的细胞特异性只验证了一半

过表达一侧用的是 "recombinant GFP-labeled adeno-associated virus serotype 9 (rAAV9) vectors carrying PDK4 under the control of the smooth muscle protein 22-α (SM22α) promoter"。验证写在 Fig. S4A–D："Immunofluorescence analysis confirmed successful transduction of GFP-labeled AAV9 into aortic tissues"、"PDK4 levels were markedly elevated in both MASMCs and mouse aortic tissues"。

这两条证明的是"病毒进入了主动脉、PDK4 在 MASMC 与组织中升高"，没有证明"PDK4 只在 VSMC 中升高"。AAV9 在血管壁的嗜性并不局限于平滑肌，SM22α 启动子在成纤维细胞、周细胞甚至部分内皮细胞中也有活性；而本文的结论是"VSMC 特异性 PDK4 过表达加重 AAA"。要支撑这个限定，至少需要在内皮细胞与巨噬细胞分选后测 PDK4（或 GFP 共定位的比例统计）。缺了这一步，"VSMC 特异"这个前提就只是构建体设计上的意图，不是实测结果。

同一处还有一个连带问题：Wester blot 用的是整个主动脉匀浆（"mouse aortic tissues"），其中 VSMC 只占细胞总数的一部分。匀浆里 PDK4 升高可以被少数高效转导的细胞放大，读者无法据此判断 VSMC 内的实际表达倍数。

### 无法核实（需补充材料）

人源 8 例的临床特征（Supplementary Table 2 未纳入本次文本）：性别、年龄、瘤径、合并症与用药；对照段与瘤壁的取材距离；发病率与死亡率比较所用的检验；Shapiro-Wilk 在每个具体读数上的结果与 P 值；Pdk4SMKO 主动脉的 p-PDHE1α/PDHE1α 比值；他莫昔芬的最终方案（两段并存的哪一版为准）；Cre 单转基因组是否做过；AAV9-SM22α 在内皮与巨噬细胞中的转导比例；MCC950 与 DCA 的给药途径与剂量在正文中的对应；动物样本量的估算依据。以上在正文与可见方法中均未给出，本批判无法核实。

DeepSeek
