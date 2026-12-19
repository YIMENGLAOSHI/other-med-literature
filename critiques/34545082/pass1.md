# 异烟酰化是一种由抗结核一线药物异烟肼诱导的组蛋白修饰（*Nature Communications*，2021）
证据基础：全文（*Nature Communications*，2021;12:5548；DOI: 10.1038/s41467-021-25867-y）

## 第一遍：研究方法与统计

### 异构体的判定缺两个必要的阴性对照

质谱先给出 +105.0215 Da 的位移，作者据此推出 "The most probable elemental composition formula for this modiﬁcation group was C6H3NO"，再由化学式列出三种同分异构体：赖氨酸 picolinylation（Kpic）、nicotinylation（Knic）与 isonicotinylation（Kinic），并在 Fig. 1a 画出三条结构式。定性的关键实验是：把体内肽与合成肽 DAVTYTEHAKinicR 一起做 HPLC-MS/MS，得到 "the same MS/MS fragmentation patterns and almost identical retention times (21.50 min vs. 21.49 min)"。问题在于，作者从未报告 Kpic 与 Knic 的合成肽在同一梯度下的保留时间。共洗脱只证明"体内肽与 isonicotinyl 标准一致"，不能排除另两个异构体在相同梯度下同样落在 21.5 min 附近；而三种异构体的 MS/MS 碎裂模式本就高度相似（作者自己在 Fig. 1b 承认抗体无法区分），单靠共洗脱无法闭合。要闭合，只需把三条合成肽混合同跑一次色谱，或在同一张图上标出三个保留时间，这项成本的实验没有做。

### 抗体的交叉反应未定量，26 个位点的归属缺位点级证据

发现流程的起点是一支 pan-anti-Kbz 抗体（PTM-762）。Supplementary Fig. 2a 显示 "the anti-Kbz antibody recognised all three modiﬁed peptides in an in vitro experimental setup"，作者据此把富集扩展到"结构相关的酰化"。随后自制 pan-Kinic 抗体，Fig. 1b 的 dot blot 显示它对 Kinic 有信号而对 Kpic、Knic 无信号。这条证据链有两个缺口：其一，dot blot 用的是 0.02、0.1、0.5 μg 三个上样量（Fig. 1b 标尺），没有给出交叉反应的定量上限，也没有用无关酰化肽（如 Kac、Kbz、Kcr）做阴性对照；其二，26 个位点（Fig. 3）全部来自这支抗体的富集，没有任何位点用合成肽或位点特异抗体做独立验证，也没有报告每个位点的定位概率、谱图数与 PEP 阈值。抗体能富集什么，就等于能鉴定什么——这一点在泛酰化领域是公认的方法学风险，本文未做排除。

### 细胞暴露剂量与临床暴露之间没有桥

所有细胞实验的浓度都落在毫摩尔级：Fig. 2b–d 的泳道标签到 20 mM，位点鉴定用 "10 mM INH for 24 h"，MNase 用 "10 mM INH for 6 h"，RNA-seq 与 Sat-2 用 "10 mM INH for 12 h"，PIK3R1 与 p-Akt 检测用 "10 mM INH for 18 h"。小鼠用 "50 mg/kg/day of INH ... for ten days"，依据是一句 "The regular dose of INH during TB therapy is 5 mg/kg/day in humans and the 50 mg/kg/day INH dose in mice mimics the pharmacological dose in human13"；而所引文献 13 的标题恰是 "A high dose of isoniazid disturbs endobiotic homeostasis in mouse liver"，标题里的 "high dose" 与正文的 "mimics the pharmacological dose" 相互抵触。全文没有报告培养上清或细胞内的 INH 浓度，没有报告小鼠血药浓度或肝组织药物浓度，也没有报告服药患者的 Inic-CoA 或 Kinic 水平。缺少这三组数，读者无法把 10 mM 的培养条件换算成"患者肝细胞实际经历的暴露"，而整篇文章的立论（解释 INH 的副作用）正依赖这个换算。

### 体外"writer"实验的底物浓度与终点都太弱

CBP/P300 作为异烟酰基转移酶的证据有四层：过表达（Fig. 4a, b）、siRNA 与抑制剂 A-485 / SGC-CBP30（Supplementary Fig. 4b–c）、体外反应（Fig. 4c）、以及 HDAC3 方向的镜像实验（Fig. 4d–f）。最硬的应是体外反应，但方法节写 "with the presence of 5 mM isonicotyl-CoA"，终点只用 pan-Kinic 抗体做 Western，没有质谱确认产物是异烟酰化赖氨酸，没有测 Km 与 kcat，也没有让 acetyl-CoA 与 isonicotinyl-CoA 竞争同一反应。5 mM 的酰基供体浓度是否接近细胞内 Inic-CoA 的实际水平，全文无法回答——作者自己测的也只是色谱峰面积，没有绝对定量。在这种单一高浓度、单一时间点（30 °C 水浴 1 h）的条件下，任何弱活性都会被读成 "potently isonicotinylated"，而这正是摘要里 "CBP/P300 catalyse histone Kinic" 的依据。同一逻辑也适用于 HDAC3：只有过表达、siRNA 与 TSA/NAM 的间接证据，没有用纯化 HDAC3 加异烟酰化肽的体外去修饰反应，因此"deisonicotinylase"这一命名目前是功能推断，而非酶学结论。

### 统计报告：一处笔误、两套 n、等级资料当连续变量

方法节的阈值写法是 "marked with N.S. for no signiﬁcance, * for p < 0.5, ** for p < 0.01, *** for p < 0.001"——"p < 0.5" 应为 0.05，这个笔误若被照抄，星号的含义会扩大一个数量级。全文只有 Fig. 2h、2i 给出具体 P 值（p=0.0021、p=0.0361、p=0.0006、p=0.0002，以及两个 N.S.：p=0.6545、p=0.9355），其余各图一律只有星号。正态性、方差齐性、多重比较的实际执行（方法节写 "one-way ANOVA followed by Bonferrroni's multiple comparisons test"，拼写亦误）都没有逐图交代。免疫组化最成问题：Fig. 1f 用 n = 3 例、Fig. 6a 用 n = 6 对，评分被定义为 "low reactivity marked as 1+, faint reactivity as 2+, moderate reactivity as 3+, and strong reactivity as 4+" 四级等级资料，却直接做 t 检验；Fig. 6a 写 "paired two-tailed Student's t-test"，Fig. 6b 写 "two-tailed Student's t-test"——同样是比较肿瘤与癌旁配对组织，一处配对一处不配对，两种处理给出的 P 值不可比。

### 生物信息流程有两处自相矛盾

其一，位点鉴定写 "further analysis using PTMap, a software used for analysing the mass shift caused by PTMs26"，方法节却写 "The resulting MS/MS data were processed using Maxquant search engine (v.1.5.2.8)"，两套软件对修饰定位的处理不同，读者无法判断 26 个位点由哪一套产生。其二，RNA-seq 分析写 "GSEA analysis of KEGG pathway database was implemented using the Diamond (v0.8.33) package"——Diamond 是序列比对工具，不承担 GSEA 统计；Fig. 5d 的富集结果因此没有可复现的检验基础。加上 DESeq2 被写作 EdgeR（"EdgeR (v3.6.8) package method was used for screening differentially expressed genes"）、图 6e 只写 "p < 0.05, log FC > 1" 而未给 FDR 阈值，转录组部分的每一项都可以被追问，而答案不在文中。

### 无法核实（需补充材料）

Kpic 与 Knic 合成肽在同一色谱条件下的保留时间；pan-Kinic 抗体对 Kac/Kbz/Kcr 的交叉反应定量；26 个位点的定位概率、谱图数与独立验证；细胞内外 INH 浓度与 Inic-CoA 绝对浓度；小鼠血药与肝组织药物浓度；体外反应的 Km/kcat 与 acetyl-CoA 竞争实验；纯化 HDAC3 的去修饰酶学实验；每张图的 n、误差定义与检验方法；RNA-seq 的差异阈值与富集方法——正文与可见图注均未提供，本批判无法核实。

DeepSeek
