# 液-液相分离相关基因特征用于结肠癌预后预测（Frontiers in Immunology，2024）
证据基础：全文（Frontiers in Immunology，2024；DOI: 10.3389/fimmu.2024.1514613）

## 结构

Background、Methods、Results、Discussion、Conclusion 齐备，Methods 下设 "Statistical analysis" 独立小节。流程图（Fig. 1）给出了从差异分析到列线图的全链条，这一点比多数同类文章清楚。不足在于 Methods 与 Results 的样本数对不上：Methods 说 TCGA 448 例、GSE 562 例，Results 的突变分析却写 "Among 399 tumor samples"，Fig. 9D 图注亦为 399 例。这三个数（448、399、1010）之间的关系没有交代，读者无法判断哪一步换了样本框。

## 图注与正文的编号错位

Fig. 4 的图注把面板排为：(E) 免疫功能评分、(F) IPS、(G) 免疫检查点基因表达、(H) TIDE；正文却写检查点分子 "（Figure 4F）"、IPS "（Figure 4G）"。F 与 G 在正文与图注中互换。Fig. 7A 的图注句子在 "compared to cluster" 处断掉，未写完。这类错位不影响结论方向，但会让按图索骥的读者拿错面板。

## 预测模型的报告条目

按 TRIPOD 清单逐项对照，缺项集中且关键：没有给出模型的完整数学表达式（14 个基因的系数列在 Table 3，但截距、基准风险与线性预测子的换算未写）；没有报告事件数（number of events）与每个变量的事件数比；没有样本量依据；没有说明缺失临床变量的处理方式（Table 2 显示分期、T、N、M 均有 unknown）；校准只做了列线图的图形校准（Fig. 6F），没有校准斜率与校准截距；没有决策曲线分析。这些条目缺失的直接后果是：模型无法被他人复算，也无法判断过拟合程度。

## 数据与代码的可得性

Data availability 的写法是模板句："The datasets ... can be found in online repositories. The names of the repository/repositories and accession number(s) can be found in the article/Supplementary Material"。正文只提 TCGA-COAD 与 GSE39582 两个来源，没有给下载日期、版本或预处理后的矩阵；分析脚本（R 4.1.0）未提供，也无 GitHub/Zenodo 链接。以"公开数据库"为由省略代码与中间文件，使 253 基因、14 基因这两步无法复现——而这两步恰是全文结论的支点。

## 伦理声明与实际数据性质不符

Ethics statement 写 "Ethical approval was not required ... because only commercially available established cell lines were used"。这句话只覆盖了 HCT-8 细胞实验，却回避了本文的主体：448 例 TCGA 与 562 例 GSE 患者的肿瘤转录组与临床随访数据。使用这类受控或需注册的人类数据，应说明数据使用协议、去标识化方式与原始研究的伦理框架。"只用了商业细胞系"作为不需要伦理审批的理由，与文章实际使用的数据不匹配。

## 术语与命名

全文把 253 个基因称为 "prognostic LLPS-related DEGs"，把评分称为 LRRS（LLPS-related risk score）。"LLPS-related" 的定义仅来自 DrLLPS 数据库收录，Methods 对此有一句说明（4494 个基因、36 种凝聚体），但正文与图注中该词被反复使用却不加限定，读者容易理解为"参与相分离的基因"。术语一旦进入标题，就不再是内部标签。

## 版本与同行评审状态

本文本取自 PMC 的 Frontiers 全文 HTML，对应 Frontiers in Immunology 第 15 卷（2024 年 12 月）的发表版本。Frontiers 通常公开评审人姓名与评审报告，但本文的评审轮次、审稿意见与编辑决定无法从文本核实；是否另有更正或撤稿记录同样无法核实。文首无预印本标记，Supplementary material 仅有链接，未列附件清单与版本。

## 补充材料的分工

正文的多数机制性论证（通路富集、CNV 分布、免疫算法细节）压在补充图表里，主文只留结论句。对一篇以计算为主的论文，这不必然是缺点；但补充材料若未给出版本与文件对照表，读者无法确认正文所引 Supplementary Table S4–S6 与当前附件是否同一版本。

DeepSeek
