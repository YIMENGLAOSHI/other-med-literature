# KLF4 通过抑制上皮–间质转化减轻肺纤维化（*Scientific Reports*，2017）
证据基础：全文（*Scientific Reports*，2017；DOI: 10.1038/s41598-017-14602-7）

## 第二遍：证据强度与结论边界

### 以双染共定位判定 EMT，而这个前提本身在领域内有争议

作者引用了 Rock 等的谱系追踪工作，并复述其结论 "no evidence of myofibroblasts were derived from Type II AEC33"，随后用一句方法论解释绕过它："EMT is a transient and dynamic state so it is really hard to capture the whole changing process in vivo by currently available methods"。问题在于，绕过谱系追踪的代价正是无法区分"上皮细胞转变"与"上皮与间质标志物在相邻细胞间的信号重叠"。E-cadherin 与 fibronectin 双阳性可以来自二维投影下的细胞叠压，也可以来自吞噬了上皮碎片的巨噬细胞。要主张 EMT，至少需要谱系标记（如 Sftpc-CreERT2 报告小鼠）或单细胞层面的转录证据，本文两者皆无，却写 "Our data suggest that EMT does exist in bleomycin-induced pulmonary fibrosis"。按这一标准，作者用来支持 EMT 的证据（共定位）与被用来质疑 EMT 的证据（谱系追踪）不在同一层级，用前者反驳后者在方法学上不成立。

### "上皮 KLF4"这一限定没有任何实验对应

全文的过表达工具是全身性转基因小鼠，而结论写 "Epithelial KLF4 is a promising potential target for further understanding the mechanism and developing novel strategy for the treatment of lung fibrosis"。从全身过表达推到上皮特异功能，中间缺三步：证明肺上皮中 KLF4 蛋白确实高于野生型、证明其他细胞类型（内皮、成纤维、炎症细胞）的变化不参与表型、证明在上皮中敲低 KLF4 能取消保护作用。文中连第一步都没有：Fig. 2B 的免疫印迹用的是全肺裂解，无法分辨细胞来源。摘要写 "Transgenic mice with overexpression of KLF4"，正文却按上皮功能解读，这是全文最关键的一处概念滑动。更麻烦的是，若全身过表达确实改变了血管内皮通透性或炎症细胞募集，那么纤维化减轻完全可能不经过上皮，而现有设计无法排除这条路径。

### Smad2/3 磷酸化被抑制，但时间尺度与机制不匹配

Fig. 6A 的结论是 "Overexpression of KLF4 inhibited TGF-β1-induced phosphorylation of Smad2/3"，Fig. 6B 是敲低后增强。KLF4 是转录因子，其对靶基因的调控需要数小时；而 TGF-β1 引起的 Smad2/3 磷酸化在 30 分钟内即达峰，这个时间窗内转录调控几乎来不及发挥作用。作者没有做染色质免疫沉淀证明 KLF4 结合到 Smad 通路相关基因的启动子，没有检测 Smad7、Smurf 等已知抑制因子的表达，也没有做磷酸酶抑制实验。因此"KLF4 抑制 Smad2/3 磷酸化"目前只是一个相关观察，机制可能是间接的（例如通过改变受体丰度或膜脂组成）。值得一提的对照实验是：在同一批细胞里用蛋白酶体抑制剂处理，看 KLF4 对 p-Smad2/3 的影响是否改变，这类低成本实验能把"转录调控"与"蛋白稳定性"两条解释分开。

### Wnt 通路的证据只有 Dvl2 的蛋白量

Fig. 6C、6D 显示过表达 KLF4 使 Dvl2 降低、敲低使其升高，正文据此写 "probably by modulating the Smad and Wnt pathway"。但全文没有 β-catenin 的核转位、没有 TCF/LEF 报告基因、没有 Wnt 靶基因（如 Axin2、c-Myc）的表达，也没有用 Wnt 抑制剂或激活剂做交叉验证。Dvl2 是 Wnt 通路的接头蛋白，其总量变化既可能反映转录调控，也可能反映蛋白降解，而这两者对通路活性的含义相反。以单个接头蛋白的丰度推断"调控 Wnt 通路"，在证据层级上偏弱。若作者只是想说"KLF4 影响 Dvl2 蛋白水平"，那么结论应当照此收窄，而不必把 Wnt 通路写进机制图。若要保留这一条，最省事的补法是做一次 TOPflash 报告基因实验，一皿细胞即可给出通路活性的方向。

### 五例病人无法支撑"IPF 病人 KLF4 降低"这一人群层面的陈述

Results 的第一句就把结论写成人群层面的观察："Decreased expression of KLF4 was first observed in human IPF lung tissues"，讨论进一步写 "Our data showed the first evidence that KLF4 is decreased in lungs of IPF patients"。五例 IPF 与五例癌旁对照，没有年龄性别匹配、没有疾病分期、没有取样部位说明，也没有第二套独立队列或公共数据集（如肺组织转录组的 IPF 队列）验证。在这种规模下，KLF4 在 IPF 肺组织中偏低更可能是一个待验证的候选观察，而不是"首次证据"。作者对"首次"的用法也没有做文献排他性论证。更实际的一点是，肺癌癌旁组织本身可能因场效应而改变基因表达，若把对照换成非肿瘤手术标本或尸检正常肺，结论方向未必不变。

### 没有功能终点，纤维化的"减轻"只由组织学与羟脯氨酸承担

体内读出是 H&E、Masson、Ashcroft 评分、羟脯氨酸与两张免疫印迹，全部是结构或成分指标。没有肺功能（顺应性、阻力）、没有动脉血气、没有运动耐量、没有生存曲线，也没有体重曲线——尽管 Methods 提到 "No difference in weight or survival rate was observed between overexpression group and wild type group"，这句本身说明作者掌握体重与生存数据，却没有在博来霉素组中报告。纤维化的结构改善与功能改善并不总是一致，在只测结构的情况下，"attenuates lung fibrosis"应限定为组织学层面。这一点对转化意义尤其重要：IPF 的临床终点是肺功能下降与生存，而组织学评分与羟脯氨酸在动物模型中经常与功能脱钩。

### 讨论只承认了一个局限，且不是最要害的那个

讨论的局限段只有一句："One limitation of our study is that reason why KLF4 was down-regulated in pulmonary fibrosis still needs to be further investigated."。这句话诚实，但避开三个更关键的限制：样本量只有五例、过表达是全身性的因而无法归因到上皮、EMT 的判定没有谱系证据。作者在讨论中花了大段篇幅为 EMT 的存在性辩护，却没有一段讨论自己的工具能否支持"上皮 KLF4"这一核心命题。局限段的取舍本身反映了论证重心的偏移。审稿人本可以在这里要求作者补一句"全身过表达不构成上皮特异性证据"，这句话的缺席使读者容易把结论读得比数据更强。

### 无法核实（需补充材料）

谱系追踪或单细胞层面的 EMT 证据；肺上皮与其他细胞类型中 KLF4 过表达程度的分别定量；KLF4 与 Smad 通路基因的直接结合证据（ChIP）；β-catenin 核转位或 TCF/LEF 报告基因数据；第二套 IPF 队列或公共数据集验证；博来霉素组的体重与生存数据；肺功能指标——正文与所附材料均未提供，本批判无法核实。

DeepSeek
