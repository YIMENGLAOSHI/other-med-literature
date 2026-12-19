# 抑制 LIN28B 通过解除翻译抑制使细胞对 p53 恢复性 PPI 治疗敏感（*Oncogenesis*，2022）
证据基础：全文（*Oncogenesis*，2022；DOI: 10.1038/s41389-022-00412-8，PMC 正文 HTML）

## 第二遍：竞争模型的证明程度

### 说"竞争"，却只定位了一方的结合位点

全文的机制核心是竞争："we examined whether LIN28B could compete with RPL26 binding to TP53 mRNA and consequently inhibit the translation enhancer function of RPL26"。竞争模型要成立，最低条件是两者结合区重叠。本文把 LIN28B 的位点做了截短定位，结论是 "we found that both 1–70 and 71–140 bp regions were sufficient to interact with LIN28B (Fig. 4E)"；而 RPL26 的结合区从头到尾没有定位过——没有截短，没有突变，没有交联位点，也没有与 5′UTR 分段结合的实验。于是"竞争"只剩下一条间接证据：LIN28B 敲低后 RPL26 免疫沉淀下来的 TP53 mRNA 增多（Fig. 5B），过表达后减少（Fig. 5C）。这条证据与竞争相容，也与另外几种情形相容，例如 LIN28B 结合后改变 5′UTR 二级结构使 RPL26 无法接近、或 LIN28B 招募了其他因子封闭 mRNA。作者在讨论里也承认此前无人报道过这一竞争机制，却没有补一个能把"竞争"与"变构"区分开的实验。

### "1–70 与 71–140 各自足够"，这本身与单位点竞争相冲突

截短实验的结果值得单独看：两个相邻的 70 nt 片段各自都能拉下 LIN28B。若一个蛋白在 5′UTR 上有两个彼此独立的可结合区段，那么在一个区段被占据时，另一个区段仍可结合，敲低或过表达 LIN28B 对 RPL26 的影响就不该是简单的"占位排挤"。作者把这一结果写成 "to determine the minimal sequence for LIN28B binding"，但"两个片段都足够"并不是"最小序列"，它说明的是结合不依赖单一序列元件——文中自己给出的解释是 5′UTR 上有两个 "GGAG" 序列（"Examination into the secondary structure of TP53 5′UTR revealed two 'GGAG' sequences"）。这引出一个必须回答的问题：RPL26 结合在其中一个附近，还是两者之间？没有这个信息，"竞争同一段序列"就无法成立，而论文的标题与摘要都把它当成既定事实。

### 预测工具只在支持结论时被采用

"the prediction of protein–RNA interactions using the catRAPID bioinformatic tool suggested that LIN28B interacts with TP53 mRNA at the 5′UTR and CDS (1–500 bp) and the 5′UTR was the preferred region (Fig. 4C)"。而实验结果是 RNA pulldown 显示 LIN28B 主要结合 5′UTR，"rather than the 3′UTR and CDS (Fig. 4B)"。预测说 CDS 也能结合，实验说不能；正文没有讨论这一不符，只在后文写 "Consistent with the results in Fig. 4C and D"，把预测当成了实验的支持。二级结构预测（RNAfold）同样只用来提示 GGAG 的存在。预测在这里的功能是装饰性的，而不是检验性的。

### 缺多聚核糖体分析，而机制假说正落在多聚核糖体上

本文主张 LIN28B 抑制翻译，最直接的做法是多聚核糖体分级（polysome profiling），看 TP53 mRNA 在轻重多聚核糖体之间的分布是否随 LIN28B 变化。文中没有做。更值得注意的是，RPL26 的已知机制恰恰是"enhances the association of TP53 mRNA with heavy polysomes"（这句话是作者自己写在正文里的），也就是说，本文要反驳或竞争的对象正是一个多聚核糖体层面的效应，而全文关于翻译的读数只有两样：35S 甲硫氨酸脉冲标记与 5′UTR 荧光素酶报告。前者测的是新合成蛋白总量，后者测的是把 5′UTR 接到荧光素酶上的报告活性；两者都无法区分"起始效率下降"与"延伸受阻"或"mRNA 被隔离到非翻译颗粒中"。缺这一层，"translational repression" 只能算是一个与数据相容的解释，而不是被证明的机制。

### let-7 的排除只用一个家族成员

"we overexpressed let-7b by miRNA mimic transfection in A2780 cells, a low let-7b expressing cell line"，随后 "But the p53 protein level was not altered by let-7b mimic (Supplementary Fig. 5C). These results reflected the let-7-independent mechanisms through which LIN28B inhibited p53."。人类 let-7 家族有多个成员，LIN28B 抑制的是整个家族的成熟；单转一个 let-7b 模拟物，既不能代表家族的总体水平，也不能排除 LIN28B 通过其他 let-7 成员间接影响 p53。第二重排除用的是 "LIN28-let-7 antagonist HY-100692"："Using a concentration significantly higher than the reported IC50 of HY-100692, we found that LIN28B-mediated sensitivity to MI773 remained unchanged"——浓度具体是多少没有给，"显著高于 IC50" 也无法说明靶点已被完全占据。用一次单成员回补加一次浓度不明的拮抗剂，来支撑"不涉及 let-7 通路"这一全称否定，证据强度不足。

### 公共数据里的方向暗示了一个环，而文章按单向处理

Fig. 6A 展示的是公共数据集的再分析："LIN28B was significantly down regulated in cancer cells under the treatment of Nutlin3a (GSE154065) and RG7388 (GSE104917), two established p53–MDM2 PPIs"。这句话的含义是：p53 被稳定后，LIN28B 的表达下降。把它与本文前半部分"LIN28B 抑制 p53 翻译"合起来，得到的是一个双负反馈环——p53 激活压低 LIN28B，LIN28B 下降又进一步放开 p53 翻译。文章把 Fig. 6A 当作"PPI 的疗效与 LIN28B 相关"的旁证，却没有讨论这个环带来的两个后果：其一，联合处理下观察到的增敏可能来自环的正反馈放大，而不是"LIN28B 高低决定初始敏感性"；其二，若 PPI 本身会改变 LIN28B 水平，那么以治疗前的 LIN28B 作为静态分层标志物，其预测价值会被治疗过程中的动态变化稀释。这两点直接关系到文章的转化落点，却被跳过了。

### 缺 RPL26 的功能缺失实验

若增敏确实经由"解除对 RPL26 的竞争"实现，那么降低 RPL26 应当消除 LIN28B 敲低带来的效应（ epistasis）。文中只做了 RPL26 过表达（"overexpression of RPL26 significantly elevated the luciferase activity... However, overexpression of LIN28B blocked the enhancing effect of RPL26"），没有做 RPL26 敲低与 LIN28B 敲低的双因素实验。缺这一步，"经由 RPL26"就仍是平行相关：LIN28B 敲低既提高了 RPL26 与 mRNA 的结合，也提高了 p53 蛋白，但两者是否在一条通路上，没有遗传学证据。

### 无法核实（需补充材料）

RPL26 在 TP53 5′UTR 上的结合位点；两个 GGAG 与 RPL26 位点的相对位置；是否做过多聚核糖体分级；let-7 家族其他成员在 LIN28B 敲低后的成熟水平；HY-100692 的实际使用浓度；RPL26 敲低与 LIN28B 敲低的双因素实验；各细胞系的 p53 状态（Supplementary Table 1）——正文未提供，本批判无法核实。

DeepSeek
