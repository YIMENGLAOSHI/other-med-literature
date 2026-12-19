# 田鼠对日本血吸虫天然抗性的结肠内容物与血清代谢组学分析（*Scientific Reports*，2025）
证据基础：全文（*Scientific Reports*，2025；DOI: 10.1038/s41598-025-91164-z，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 两个物种给的感染剂量不同，种间差异从设计起就被剂量污染

「Animals and parasites」一节写明「M. fortis was infected with 100 cercariae, and ICR mice were infected with 20 cercariae」，而两组体重分别是 40–60 g 与 20–30 g。按体重折算，田鼠与水鼠的暴露强度之比仍在二到三倍之间。全文所有的核心比较——「M. fortis-specific」的 232 个结肠差异代谢物与 79 个血清差异代谢物——都是以「感染田鼠 vs 感染水鼠」为分子、以「未感染田鼠 vs 未感染水鼠」为参照做集合差得到的。当暴露剂量本身按物种改变时，剂量效应与物种效应完全共线，任何标为「田鼠特异」的信号都无法排除只是「低剂量感染的高抗力宿主」与「高剂量感染的易感宿主」之间的差别。作者没有给出选择 100 与 20 这两个数字的依据，也没有在「Discussion」中讨论剂量不等对结果的影响，反而在该节直接写「the metabolite profile differences might come from physiological differences of the different species」——这句自认本已动摇了种间比较，却没有回到剂量层面。

### 血清四组的名单里少了一组，而结果章仍在对它做比较

「Sample collection and preparation」一节交代：因部分血清未过质控，「serum samples of four infected M. fortis, four control ICR mice, and four infected ICR mice were used for data analysis finally」。这句话列了三组，唯独没有未感染田鼠的血清组；但 Fig. 1 图注明确把八组样本全部列出，其中包含 Mf0B（田鼠未感染血清），而 Results 的「Differential colon aqueous extracts and serum metabolic responses to S. japonicum infection in M. fortis」一节又报告「78 variables were identified in the serum of M. fortis at two weeks p.i. compared with those in the serum of uninfected M. fortis」。一个不存在对照组的比较不可能产出 78 个差异变量。可能的解释只有两种：要么该句漏写了第四组，要么未感染田鼠血清实际未纳入而 78 这个数字来自别的对比。两种情况都指向同一件事——每组的确切 n 从未在任何表格或图注中给出，读者无法复算任何一个差异数。

### 样本量、随机化与「双盲」的表述无法落到操作层

「Animals and parasites」一节对样本量的说明是「The sample sizes were selected based on previous experience and published literature」；面对结肠 22,015 个特征与血清 27,609 个特征，每组 5 只的样本量没有任何功效计算支撑。同一节还写「We conducted a double-blind, randomized control trial in our study」，并解释为「the animal grouping in experimental and control groups was blinded」以及实验重复两次、操作者不同且设盲。这句话在方法学上无法成立：田鼠与水鼠在体型、外观上可直接辨认，物种分配不可能设盲；真正需要设盲的是「哪只动物被感染」与「质控后样本归属」，而文中既未写随机化的具体方法（随机数表、分层、区组），也未写分配隐藏，更未交代两次独立实验各自的数据在哪里。既然声称重复了两次，Results 却只呈现一套合并后的数字，没有批次项、没有批次间一致性检验，QC-RLSC 只校正信号漂移，不处理生物学批次。

### 差异代谢物的判定阈值把假阳性直接写进了结论

「Data analysis」一节的判定标准是「P < 0.05, VIP > 1, and FC ≥ 1.2 or ≤ 0.8」，检验为 one-way ANOVA，全文没有任何多重比较校正（FDR 或 Benjamini–Hochberg 均未出现）。在 22,015 个结肠特征上按 α=0.05 做检验，仅随机波动就应产出约千个「显著」特征；即使叠加 VIP 与 FC 1.2 两道闸门，FC 1.2 的幅度本身就落在作者自己设定的质控噪声范围内——方法节接受 QC 样本 RSD 小于 30% 的特征，30% 的变异足以制造 1.2 倍的组间比。更关键的是，232 与 79 这两个「特异」数字并非来自任何统计检验，而是两个差异列表的集合运算（Fig. 5E、Fig. 6E 的 Venn 图），因此它同时继承了两张列表的全部假阳性，却在摘要中被表述为田鼠抗性的「indicators」。全文没有给出任何一个差异代谢物的置信区间、效应量或个体散点。

### 同一个比较出现两套数字，且图注数字与正文互相矛盾

血清部分：先出现的比较结果是「78 variables were identified in the serum of M. fortis at two weeks p.i.」，「22 of which showed an increasing trend」、其余 56 个下降；后文在 Fig. 6D 处又写「130 differential serum metabolites in M. fortis at two weeks after infection, 92 of which showed a significant increasing trend」，下降 38 个。78（22 升 56 降）与 130（92 升 38 降）是同一组对比的两个互斥版本，升降方向的比例甚至完全反转。结肠部分同样如此：正文写感染水鼠结肠「35 of which were increased significantly」与「73 metabolites were decreasing」，而 Fig. 4C 图注写的是「194 upregulated and 38 downregulated」——194 与 38 正是 Fig. 5E 中田鼠特异代谢物的拆分（232 = 194 + 38），却被搬到了水鼠的图注里。这不是排版噪声，它说明差异代谢物的计数在写作过程中被跨图复制，读者无法判断哪一个数字对应哪一次比较。

### 多变量模型只给了形容词，没给可判断的拟合参数

方法节定义了 R2(cum) 与 Q2(cum)，并写「All the models evaluated were tested for overfitting with 100-time permutation tests」，判定标准是置换后 Y 轴截距的 R2、Q2 应低于原模型。但全文没有出现任何一个 R2 或 Q2 的数值，Results 反复使用的表述是「The permutation test results were shown in Supplementary Figure S4 reflected the data stability and the good fit」。在每组 5 个样本、变量数上万的设定下，OPLS-DA 可以把任意两组分开，VIP 排序也随之不稳定；唯一能证明模型不是过拟合的置换截距被留在了补充图里，正文与摘要却据此宣称组间「good separations」。同一节还写「OPLS-DA allowed the determination of discriminating metabolites using the variable importance on projection」，而 VIP 阈值为何取 1、是否随分组数变化，均无交代。

### 无法核实（需补充材料）

八个样本组（Mf0C、Mf14C、Mm0C、Mm14C、Mf0B、Mf14B、Mm0B、Mm14B）各自的实际 n，尤其是未感染田鼠血清组是否存在；每只动物感染两周后的虫荷、虫体长度与肝内虫体状态——这是本文「抗性」表型的唯一直接证据，正文只以排除标准的形式提到「the number of infected worms varies greatly were excluded」，却未给出任何计数；LC-MS 的进样顺序、批次数与 QC 注射次数；各 OPLS-DA 模型的 R2、Q2 与置换截距；代谢物鉴定的置信等级与 MS/MS 匹配分数；两个物种的饲料配方与饲养方式，以及洞庭湖来源的田鼠是野外捕获还是实验室繁育；MetaboAnalyst 所用的代谢物背景集与通路富集的具体 P 值。以上信息在正文与可见补充材料中均缺失，本批判无法核实。

DeepSeek
