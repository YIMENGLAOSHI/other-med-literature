# β2 肾上腺素受体信号通过激活自噬促进神经母细胞瘤细胞增殖（*Oncology Reports*，2019）
证据基础：全文（*Oncology Reports*，2019；DOI: 10.3892/or.2019.7266，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 组织芯片的评分规则无法复算

`## Materials and methods` 写 "The evaluation of tissue microarray scores was carried out by two independent researchers based on the positive staining intensity and the percentage of positively stained cells. The IHC results were scored as 0 (negative), 1–2 (weakly positive), 3–4 (moderately positive), 5–6 (strongly positive), and high expression of tumor cells were defined as scores >3"。问题有三层。其一，强度与阳性细胞百分比如何合成为一个 0–6 的分数，文中没有给出公式：是强度分级（0–3）乘百分比分级（0–3）再折算，还是两者相加后再压缩，读者无法复算任何一个病例的分数。其二，两位研究者之间的一致性没有报告，出现分歧如何裁决也没有写。其三，"high expression" 的切点定为 >3，即 4 分及以上，这个切点既没有 ROC 曲线支持，也没有中位数或四分位依据，属于先设后算。对一篇把"NB 组 β2-AR 高于 GN 与 GNB"作为第一块基石的论文，这块基石的测量学基础是空的。

### GN、GNB 与 NB 的"阳性细胞百分比"被细胞密度系统性混淆

三类肿瘤取自同一谱系的不同分化阶段：节细胞神经瘤（GN）以施万细胞间质为主、神经母细胞成分稀少，节细胞神经母细胞瘤（GNB）居中，神经母细胞瘤（NB）细胞密集、间质极少。评分里含有"percentage of positively stained cells"这一项，而该项的分母是视野内的细胞总数，GN 标本的视野里大部分是间质，肿瘤细胞本身占比很低；NB 标本则几乎全是肿瘤细胞。因此在同样的染色强度下，NB 的"阳性细胞百分比"天然更高。文中没有说明是否只计肿瘤细胞、是否用间质区域作内参、是否对细胞密度作校正。这类比较在神经母细胞瘤谱系研究中是已知的陷阱，本文既未回避也未讨论。此外，26、34、71 三组来自 2003 年 1 月至 2015 年 9 月的单中心存档标本，TMA 由公司构建，每例取几个芯、有无掉芯、最终进入分析的例数，文中一概未提。

### 相关分析没有说明用的是什么相关

`## Results` 写 "Clinical correlation analysis revealed that the expression of ULK1, beclin-1 and LC3-II correlated positively with that of β2-AR, but not β1-AR (Tables II and III)"。评分是 0–6 的定序变量，正确的做法是 Spearman 秩相关或 Kendall's tau；而 `## Materials and methods` 的统计段只列了 "Student's t-test and one-way ANOVA with post hoc contrasts by a Newman-Keuls test"，全篇没有出现任何一种相关分析的名称、系数、样本量或 P 值。三张表（Table I 临床信息、Tables II 与 III 相关性）在正文中只被指认、未被摘述，读者无法判断相关系数是 0.2 还是 0.6。以 71 例 NB 计算，r=0.25 即可 P<0.05，这样的相关在解释上几乎不携带信息，而正文用的是 "correlated positively" 这种无强度的表述。

### 功能实验只用两株 MYCN 扩增细胞系

`## Materials and methods` 列出六株细胞：SK-N-AS、SK-N-SH、SHEP 为 N-MYC 非扩增，SK-N-BE2、SK-N-BE2c、Kelly 为 N-MYC 扩增。到了功能实验，"We chose two cell lines SK-N-BE2 and Kelly which express high level of β2-AR as cell models"，此后所有 CCK-8、EdU、Western、siRNA、自噬通量实验都只在这两株上做。两株同属 MYCN 扩增型，这意味着"β2-AR 促增殖并激活自噬"这一结论无法与 MYCN 高表达背景解耦：MYCN 扩增的 NB 细胞本身代谢与自噬状态就与非扩增型不同，而高危 NB 中 MYCN 扩增只占约两成。至少应在 SK-N-AS 或 SHEP 上做一遍 ISO 与 ICI118,551 的关键实验，否则结论的适用范围被无声地缩小到 MYCN 扩增亚群，而摘要与讨论并未作此限定。

### 所有剂量与时间点在结果中消失

CCK-8 一节写 "These cells were treated with selective and non-selective β-AR agonists and antagonists including isoprenaline, ICI118,551 and atenolol for the indicated time periods"，结果段则写 "treatment with the β2-AR antagonist ICI118,551 suppressed the cell viability in a concentration-dependent manner (Fig. 2D)"。ISO 用的是什么浓度、处理多少小时、ICI118,551 的几个浓度分别是多少、atenolol 的浓度是否与 ICI118,551 可比，正文一处都没有给。只写 "concentration-dependent" 而不列浓度，读者既无法判断剂量是否落在生理范围，也无法判断两药的比较是否在同一数量级上进行——而"atenolol 无效、ICI118,551 有效"正是全文用来锁定 β2-AR 的关键对照，这个对照的可比性完全依赖剂量信息。同理，3-MA 与 SBI-0206965 的浓度也只在试剂来源处出现货号，未出现用量。

### 自噬通量的判断缺一个降解阻断对照

作者用了串联 RFP-GFP-LC3 腺病毒，方法上是对的：`## Results` 解释 "the formation of autolysosomes causes a decrease in pH, which results in the quenching of GFP"，据此判断 "ISO treatment improved the accumulation of yellow (autophagosomes) and red (autolysosomes) vacuoles (Fig. 4A)"。但全文没有 bafilomycin A1 或氯喹这一类溶酶体降解阻断的对照。没有它，"LC3-II 升高"仍不能完全排除"降解受阻"这一替代解释：若 ISO 同时加快自噬体形成与减慢自噬溶酶体降解，串联报告里的黄色斑点会增多、红色斑点也可增多，读数与"通量增强"无法区分。串联报告能区分部分情形，标准做法仍是加一个降解阻断组，观察 LC3-II 是否进一步累积。此外，斑点计数没有在正文给出任何数字（每个细胞几个斑点、计了多少细胞、几个独立实验）。

### 统计口径与"三组"的说法

统计段写 "Student's t-test and one-way ANOVA with post hoc contrasts by a Newman-Keuls test were used to assess the differences between two or three groups"，Newman-Keuls 在多于三组时对 I 类错误的控制弱于 Tukey，这在方法学上早有定论；而本文多数比较实际涉及四组以上（ISO、ISO+抑制剂、单独抑制剂、对照）。全文没有一处的 n 值出现在正文里，图也没有随文提供图注，因此每组例数、独立实验次数、是否用了技术重复作为独立样本，都无法核实。对一篇结论全部建立在"某处理显著高于/低于对照"的细胞学论文，这是最基础的报告缺项。

### 无法核实（需补充材料）

TMA 每例芯数、掉芯与最终分析例数；IHC 两位评分者的一致性与分歧裁决；0–6 分的合成公式与 >3 切点的依据；相关分析的名称、系数与 P 值（Tables II、III 未在正文摘述）；ISO、ICI118,551、atenolol、formoterol、3-MA、SBI-0206965 的全部浓度与处理时长；CCK-8 的时间点；每组 n 与独立实验次数；RFP-GFP-LC3 斑点的定量；是否有 bafilomycin A1 对照；CREB 三条 siRNA 中实际使用哪一条及其敲低效率；β3-AR 是否表达（文中只测 β1 与 β2）；患儿随访与生存数据（Table I 是否含随访、有无生存分析，正文未提）；"available from the corresponding author on reasonable request" 之外的原始数据。

DeepSeek
