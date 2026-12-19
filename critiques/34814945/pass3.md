# 克罗恩病肠系膜脂肪组织中的菌群促进小鼠结肠炎（*Microbiome*，2021）
证据基础：全文（*Microbiome*，2021；DOI: 10.1186/s40168-021-01178-8，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 同一个 AUC 在正文与图注里是两个数

正文写「which achieved an area under the receiver-operating characteristic (ROC) curve (AUC) of 0.986 to distinguish a patient with CD or non-CD (Fig. 2a)」；Figure 2a 的图注写「The model based on these biomarkers achieved an AUC of 0.987」。同一张图、同一个模型，一处 0.986、一处 0.987。这类差异本身不改变结论，但它出现在全文最醒目的判别性能数字上，且没有说明是四舍五入还是两次不同的计算。同一段还有一处需要核对：正文说 LASSO 模型「with an excellent ROC of 0.99」，Figure S6h 的 AUC 在正文中没有给出，图也不在文本内，读者无法比较两个模型的优劣。

### 组学分析的样本数在正文里悄悄少了三例，方法没有解释

Figure 1 的图注写「Separation of the mesenteric microbiome between patients with 48 CD and 16 non-CD controls」，紧接着写「Separation of the mesenteric transcriptome between 46 CD patients and 15 non-CD controls」。正文对应句写「mesenteric tissue (CD: n = 46, non-CD: n = 15; see "Methods") were incorporated into our analysis of the host transcriptome」——作者用"see Methods"把解释指向方法，但「Study design and sample collection」与「Quantification and statistical analysis」两节里都没有一句说明为什么转录组比菌群分析少了 2 例 CD 与 1 例对照（RNA 质量不合格？样本量不足？测序失败？）。这 3 例被排除的原因，直接关系到"转录组差异是否由样本选择造成"，而读者拿不到。同样的缺口出现在复发分析：正文只说按有无内镜下复发分组，却没有给出两组的例数，而 Figure 5f 的 P 值就是建立在这个未知的分组上的。

### 数据可得性停留在"应要求提供"，而这是三套组学数据

「Availability of data and materials」全文为「Data are available on reasonable request. All data relevant to the study are included in the article or uploaded as supplementary information」。本文产生的数据包括 48 例与 16 例的 16S rRNA 基因测序、46 例与 15 例的宿主转录组、48 例与 16 例的代谢组，以及 174 个分离株的 16S 序列。这些数据按领域惯例应当存入公共库（16S 与 RNA-seq 入 SRA/ENA，代谢组入 MetaboLights 或 GNPS），并在文中给出编号。以"应要求提供"替代公共存档，意味着任何人都无法独立复核 Figure 1、Figure 2 的降维、差异分析与随机森林结果，也无法获取那 174 个菌株的序列去核对 32 个种的鉴定。对一篇以多组学整合为核心卖点的论文，这是可复现性上最大的缺口。

### 菌株鉴定链条上的命名与拼写不统一

同一种菌在全文出现三种写法：「Achromobacter pulmonis」「Achromobater pulmonis」（Figure 3n 对应的正文段落，拼写少了一个 c）与缩写「A.p」。图表缩写表中写「A.p, A. pulmonis; O.a, O.anthropi; P.a, P.alcaliphila; A.d, A.deleyi; D.r, D.riboflavina」，而正文有的地方写「O.anthropi」（缺空格）、有的地方写「O. anthropi」。「5-mix」在正文中写作「5-mix」「5-Mix」「5-MIX」三种形式（Figure 3 的图注里同一段就出现了「5-Mix」与「5-mix」）。这些不一致在阅读时会造成指代混乱，尤其当"5-mix"与"4-mix"指的是不同的菌株组合时，读者需要反复确认某个图表里到底是五株还是四株。此外，引言里「with proximately 50% of patients requiring repeated surgery in 5 years」的"proximately"应为 approximately；「a microbiotic signature at the phylogenic level」中的 microbiotic 与 phylogenic 分别应为 microbial 与 phylogenetic。

### 知情同意只在排除标准里被间接提到

「Ethics approval and consent to participate」全文只有一句：「Ethical approval was obtained from the Sixth Affiliated Hospital of Sun Yat-Sen University (approval number 2020ZSLYEC-012)」。没有一句说明受试者是否签署了书面知情同意、由谁签署、同意覆盖的范围（手术标本用于研究、临床资料关联、基因/组学数据共享）。全文唯一与同意有关的表述出现在排除标准里：「Individuals were excluded if they were unable to or did not consent to provide tissue」——这是"不同意者被排除"，而不是"同意者已获知情同意"。对涉及人体组织、临床资料与多组学数据的研究，这是一处应当补齐的声明；「Consent for publication: Not applicable」只覆盖发表，不覆盖研究参与。

### 补充材料在文本中缺席，但正文依赖它

正文引用 Fig. S1 至 Fig. S12 与 Table S1 至 Table S5，其中若干是主结论的必要组成部分：Fig. S2a 是阴性对照的去污染证据，Fig. S3 是菌群与转录组方差的耦合分析，Fig. S5b 是临床变量对三个组学数据集方差的解释，Fig. S6 是随机森林与 LASSO 的完整结果，Fig. S9e 是肠屏障分子在 Il10−/− 小鼠中的变化。这些图不在文本内，"Supplementary Information"这一标题下是空的。本批判只能就正文可见的内容判断，凡依赖补充图的结论均记为无法核实。

### 无法核实（需补充材料）

AUC 0.986 与 0.987 的差异来源；转录组少 2 例 CD 与 1 例对照的原因；复发与无复发两组的例数；16S、RNA-seq 与代谢组的公共库编号；174 个分离株的序列与 32 个种的鉴定依据；书面知情同意的形式与范围；Fig. S1–S12 与 Table S1–S5 的内容；A. pulmonis 的模式菌株对照与全基因组数据。以上均无法从所据文本核实。

## 版本与同行评审状态

所据文本为 PMC 正文 HTML 抽取的纯文本，保留了「Ethics approval and consent to participate」「Consent for publication」「Availability of data and materials」「Competing interests」「Authors' contributions」「Funding」「Footnotes」等完整板块，参考文献也保留了作者、期刊、年份与 DOI，说明它对应出版方网页正文且转档保留度较高；但没有 PDF 的页码与卷期页眉，无法据此判断定稿与接收稿的差异。元数据中没有 peer_reviewed 字段，本文是否经同行评审无法由文本确认。正文没有交代该刊采用的评审类型，也没有出现预印本、勘误、更正或版本更新的说明。通讯作者姓名在作者贡献与通讯信息中可见，邮箱在文本中被隐去，责任作者的具体单位无法从文本确认。综上，本批判只就已见文本立论。

DeepSeek
