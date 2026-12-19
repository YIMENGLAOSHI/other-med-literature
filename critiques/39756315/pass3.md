# TRIOL 通过双向调控小胶质细胞与神经元介导的血肿清除减轻脑出血损伤（*Redox Biology*，2025）
证据基础：全文（*Redox Biology*，2025；DOI: 10.1016/j.redox.2024.103487，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 正文没有任何文内引用标注

通读全文，从 "Introduction" 到 "Conclusion"，没有一处方括号编号、作者年份或上标引用；参考文献列表列在 "References" 之下，条目只有标题、没有编号。这意味着每一个事实性断言——"stroke ranked as the second leading global cause of mortality"、"approximately 2.89 million deaths (44.1 % of total stroke‑related deaths)"、"Deletion of HO‑2 ... has been shown to reduce susceptibility to Hb toxicity"、"The iron chelator deferoxamine (DFO) has been reported its failure in the phase II clinical trials"——都无法被定位到具体文献。对一篇以机制综述开篇、以药物开发收尾的实验论文，这已不是格式瑕疵：读者无法判断某条背景是来自权威指南、单篇动物实验，还是作者概括。

### 基金号在正文中是空的

"Funding" 一节写 "This work was supported by the (, , ), (), (, ), Science and Technology Project of Guangzhou City (2023A03J0200) and Natural Science Foundation of Guangdong Province (NO. 2017A030313620)"。前五个括号内没有任何编号或项目名称，只有广州市与广东省两个项目号完整。无论是排版丢失还是原文如此，读者从文本中无法确认国家层面资助的来源；而作者列表多达二十余人、含多位标注 "Funding acquisition" 的作者，资助信息残缺与这一规模不相称。

### 大量方法被推给补充材料，正文无法复现

"Others" 一段写 "We have provided a detailed description of the other common experimental materials and methods used in this paper in the supplement. These include behavioral analysis, cells culture, immunoblotting, Evans blue extravasation, immunofluorescence and immunohistochemistry, FJC staining, brain water content, reverse transcription‑polymerase chain reaction (RT‑PCR), and enzyme‑linked immunosorbent assay (ELISA)"。行为学评分标准（Clark 评分与 beam‑walking、rope grip 的具体分档）、抗体稀释比、细胞来源与传代、FJC 染色流程全部不在正文。对一篇结论建立在十余种读出上的论文，把方法主体移出正文，等于把可复现性交给一份本批判无法核对的附件。

### 术语与单位内部的矛盾

"Measurement of the free ferrous iron" 一段标题指向二价铁，正文却写 "Under acidic conditions (pH＜5.5), ferric iron will be released from carrier protein into the solution. Thus, this kit can measure total cellular ferric iron with iron probe"，同一段内 Fe(Ⅱ) 与三价铁混用，且试剂盒到底测哪一种铁未说清；结果段的 "Iron probe detection of Fe2+"（Figure 8A）与试剂盒说明因此对不上。单位方面，铁以 "nanogram per microgram of total protein (ng/μg)"、MDA 以 "micromole per milligram of total protein (μmol/mg)" 表达，MDA 用 μmol/mg 而非 nmol/mg 在数量级上偏高，需核对。术语误用也有多处："TRIOL does‑dependently agitated the protein levels"（应为 dose‑dependently elevated）、"which was further proofed by immunofluorescence"（应为 confirmed）、"TRIOL administration had a minimal impact"、"These findings demonstrate ... indicting its inhibitory effect"（应为 indicating）。

### 图注与结构

图注总体质量不低：每图都给了 n、误差类型（多数为 means ± S.D.，Figure 2J 为 S.E.M.）、统计检验与星号档位，这在同类文献中算规范。问题在于：Figure 2 一张图内混用 S.D. 与 S.E.M.，读者需自行换算；Figure 7 的 "descending tendency" 在正文被当作方向性证据，图中却没有对应标注；"Graphical abstract" 一行之下没有任何内容；方法部分没有独立的"实验设计/分组"小节，读者要从 "Animals and ICH model" 与各图注拼出组数与动物数。CRediT 作者贡献列表完整（23 位作者，职责逐项列出），这一点合格；"Ethics approval" 只写 "approved by the Ethics Committee of Zhongshan School of Medicine in Sun Yat‑sen University"，无批号。

### 摘要与正文的范围不一致

摘要写 "TRIOL significantly improved neurological function while reducing hematoma volume, cerebral edema, and tissue damage after ICH"，这是对两个模型、多个时间点的合并陈述；正文中自体血模型只测了 24 h 的行为、血肿体积与体重，脑水肿与组织损伤（HE、Nissl、FJC）只在胶原酶模型里做。摘要把两种模型的结果写成一次统一的"改善"，读者无法知道哪一项结论来自哪个模型、哪个时间点。摘要另写 "TRIOL inhibited neuron mediated hematoma absorption by suppressing heme oxygenase 2 (HO‑2)"，而正文对"吸收"没有任何测量（见第二遍），"抑制吸收"在摘要中已被当作既成事实。结论段 "TRIOL emerges as a promising therapeutic candidate for efficiently accelerating hematoma clearance" 中的 "efficiently" 也没有对应的量级数据支撑。

### 图表编号与交叉引用的完整性

图注体系本身是清楚的：Figure 1 至 Figure 9 各司其职，补充图以 "Supplementary Figs. 1A–4G" 编号，正文引用与图号基本对得上。问题出在细节：Figure 3 的标题写 "TRIOL significantly reduces hematoma volume, Hb content and prevents the BBB disruption"，其中 "prevents" 与正文 "reduced ICH-induced BBB disruption" 的过去时陈述不一致，标题把一次测量写成了预防性断言；Figure 5 标题 "TRIOL selectively upregulates microglial CD163/HO‑1" 未说明这是体外还是体内，而图内同时含两种；Figure 7 图注列出 A–P 共十六个子图，正文却只逐一描述了其中一部分，读者无法确认未描述的子图结论。这类"图注断言强于正文、正文覆盖弱于图注"的错位，在证据强度评估上会造成系统性高估。

### 数据可得性缺失

全文没有 Data availability 声明，也没有说明原始图像、Western 原膜、MRI 原始数据或分析代码存放何处。行为学原始评分、免疫荧光定量（"The intensity of the red fluorescent signal ... was counted using Image pro plus"）这类高度依赖人工圈选的数据，若无原始文件与圈选规则，第三方无法复核。

## 版本与同行评审状态

本文在元数据中没有 peer_reviewed 记录，无法确认其同行评审形式。所据文本为 PMC 正文 HTML，不是出版方 PDF 排版版，因此没有页码与期刊页眉页脚，也无法由版式判断是出版方定稿还是接收稿。正文未交代期刊采用开放评审、单盲还是其他形式，也没有提及预印本。全文未见勘误、更正或版本更新说明；是否存在后续更正，本批判无法核实。文内引用标注与部分基金编号在文本中缺失，无法判断这是原文如此还是 HTML 转换所致。

DeepSeek
