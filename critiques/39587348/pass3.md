# V1 兴奋性神经元与 PV+ 中间神经元的相互作用构成弱视及视觉刺激治疗的神经机制（*Communications biology*，2024）
证据基础：全文（*Communications biology*，2024；DOI: 10.1038/s42003-024-07296-x，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 误差棒的定义在方法节与图注之间分裂

以 "Statistics and reproducibility" 为标题的那一节写 "Data are reported as the means ± standard deviations (SDs) unless otherwise noted."，而 Fig. 1 到 Fig. 6 的每一则图注末尾都写 "The error bars indicate the SEMs."。两句并置，"unless otherwise noted" 就把责任推给每处数字是否标注；正文只在 PNN 共标比例一处显式写了 "(mean ± SEM)"，其余数十个均值一律不带标注。读者翻到 "0.241 ± 0.046 cyc/°" 或 "0.309 ± 0.024 cyc/°" 时，无法知道这串数字的离散度是 SD 还是 SEM——而这两者相差约 √n 倍。对一篇以"组间均值差异"为全部结论的研究，误差棒定义是判断效应大小的第一入口，此处不能含糊。

### 图注里的 t 与 p 对不上

Fig. 4c 写 "t = 5268, p < 0.001"，小数点是漏掉的（若为 5.268 则合理）；Fig. 5e 写 "Contra: t = 0.340, p = 0.734; Ipsi: t = 0.318, p = 0.350"，两个 t 值接近而 p 值相差一倍，按 t 分布与图注给出的细胞数（VS− 193、VS+ 213）反推，t = 0.318 对应的 p 应在 0.75 左右，0.350 无法由该 t 得到。Fig. 1i 到 Fig. 1j 的标注还用大写 "J" 指代面板（"Fig. 1J"），与全文小写面板编号不一致。这些不是排版无关紧要的细节：本文的核心结论就是"某些比较显著、某些不显著"，逐个核对 t 与 p 是唯一能确认这一点的办法，而图注在这一层上已经出错。

### 显著性符号档位与数据不匹配

Fig. 2 的图注写 "For all figures: two-tailed independent samples t-tests were used to compare the NC and MD groups; *p < 0.05; ***p < 0.001; ns no significant difference."，缺 **p < 0.01 一档，而同一图注中 "Ipsi: t = 2.079, p = 0.038" 恰落在 0.01 与 0.05 之间，读者无从知道该点应标一颗星还是两颗。Fig. 6 的图注同样只给 "*p < 0.05; ***p < 0.001"，而该图内 p = 0.025、p = 0.011、p = 0.034、p = 0.047、p = 0.041 五个值跨越两档。Fig. 1 与 Fig. 4 的图注又给出 **p < 0.01 却漏掉 *p < 0.05。四种图注、四套符号表，读者必须每次重新校准，这削弱了图的自明性。

### Results 的层级在正文文本中塌陷：小节标题与图注首句重复

正文里六处小节标题之后紧跟一句几乎逐字相同的句子：标题 "Amblyopic mice show an ocular dominance shift and reduced orientation selectivity of V1 excitatory neurons" 后接 "Amblyopic mice show an ocular dominance shift and reduced orientation selectivity of V1 excitatory neurons."，Fig. 2、Fig. 3、Fig. 4、Fig. 5、Fig. 6 对应的五处同样如此。这使每一节开头都出现一次语义空转，读者无法分辨哪一句是标题、哪一句是图注首行、哪一句是正文。配合 "Results" 之下列出的 "a Experimental timeline"、"b Schematic of the OMR arena" 这类以字母开头的图注碎片被直接排进正文，整节的版面逻辑在纯文本通道里完全丢失。这不是作者的科学错误，但它直接决定读者能否定位"哪一句话对应哪一张图"，对需要复核 n 与统计量的读者是实质障碍。

### 声明 ARRIVE 2.0，但报告项缺三项关键内容

以 "Ethics statement" 为标题的那一节写 "All experiments were carried out strictly according to the Animal Research: Reporting of In Vivo Experiments (ARRIVE) guidelines 2.0"，伦理批号为 "approval no. 2019-1210"，日期 "March 28, 2019"。既然明确声明遵守 2.0，就应按其清单交代三件事，而三件都缺：样本量估算依据（全文无功效分析，8 只/组与 5 只/组的来源未说明）；纳入与排除标准的量化（只有 "Mice with early eyelid dehiscence and opaque optic media were not used in subsequent experiments" 一句，剔除几只未报）；随机化与盲法的具体实施（"Litter mates were randomly allocated" 是唯一一句，分配方法、分配隐藏、行为学与组织学分析是否盲法均未写）。声明与执行之间的这段距离，是本文形式合规上最容易被指出的地方。

### 单位、缩写与量纲的疏漏

四处需要作者核对。第一，ROI 面积写作 "A 500 × 500 mm ROI"，按上下文应为 μm，误差六个数量级。第二，激光功率写作 "the power maintained in the range of 25–35 MW"，MW 是兆瓦，显微成像应为 mW。第三，基因型写作 "A 163-bq band was predicted"，"bq" 应为 bp。第四，缩写体例不统一：同一对象在正文里交替出现 "PV+ interneurons" 与 "PV+ inhibitory neurons"，"2-P imaging" 与 "two-photon calcium imaging"，"V1b" 首次定义为 "V1 binocular zone (V1b)" 之后又出现 "the V1b area"、"V1b of mice" 等不同搭配。检索友好性与可复现性都受影响，尤其 "MW/mW" 这类错误会让想照做实验的读者按错功率设置仪器。

### 数据与代码：可得性声明只覆盖了一半

`## Data availability` 一节写 "The source data used to generate the main figures are provided in the Supplementary Data. All other relevant raw data are available from the corresponding author upon reasonable request."。前半句是实质承诺——源数据随文提供，值得肯定；后半句把原始钙成像、Suite2P 输出、ImageJ 计数表全部归入"合理请求"，属弱承诺。分析链条上还有一处硬缺口：正文写 "we used custom-written MATLAB scripts (MathWorks)" 计算 ΔF/F0、ODI 与 OSI，这些自写脚本未随文提供，而 ODI 与 OSI 的公式在纯文本中已残缺（"was calculated aswhere C and I represent..."、"withwhere is the orientation"），读者既拿不到代码，也读不到完整公式。可复现的最低要求——数据、代码、参数三者至少公开其二——此处只做到了部分数据。

### 无法核实（需补充材料）

各图误差棒究竟对应 SD 还是 SEM 的逐项标注；Fig. 4c 与 Fig. 5e 的 t 值正确数值；补充材料（Supplementary Fig. 1–5、Supplementary Data）是否实际随文可获取、是否含逐鼠数据；自写 MATLAB 脚本与 OSI 完整公式；ARRIVE 2.0 清单是否随投稿提交；剔除动物数；"## Peer review" 一节所称 "A peer review file is available" 的审稿文件是否公开——正文无法确认，本批判无法核实。

## 版本与同行评审状态

本文所据文本为 PMC 正文 HTML，不是出版方 PDF 排版版，因此没有页码，也没有期刊页眉页脚，无法从版式判断所读是出版方定稿还是接收稿。元数据中没有 peer_reviewed 字段，无法据此确认评审状态。正文设有 `## Peer review` 一节，写 "Communications Biology thanks the anonymous reviewers for their contribution to the peer review of this work. Primary Handling Editor: Benjamin Bessieres. A peer review file is available."——这确认了稿件经过匿名评审且存在审稿文件，但审稿人身份匿名，期刊采用的评审类型（开放评审、单盲或未声明）在正文中没有交代。正文与元数据均未提及预印本、勘误、更正或版本更新，是否另有早期版本无法核实。

DeepSeek
