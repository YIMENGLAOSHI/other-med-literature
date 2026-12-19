# 多种小鼠组织中 tRNA 转录组与翻译组的动态图谱（*Genomics, Proteomics & Bioinformatics*，2023）
证据基础：全文（*Genomics, Proteomics & Bioinformatics*，2023；DOI: 10.1016/j.gpb.2022.07.006，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 图二的标题里有三个词粘在了一起

`Fig. 2` 的标题原文是"Tissue-specific expression of isodecoders resultsin tissue-specific expressionrather than tissue-specificusage bias of anticodons"。三处粘词：resultsin、expressionrather、tissue-specificusage。这不是排版软件自动断行造成的——同一层的其他图标题（如 `Fig. 1` 的"Dynamic expression of tRNA isodecoders among different mouse tissues"）都正常。图标题是读者最先扫到的文字，三个词粘在一起，加上"rather than"结构本身就绕，读者需要读两遍才能明白这张图在说"异构解码器的组织特异表达带来了反密码子的组织特异表达，而不是反密码子使用偏好"。这个区别恰恰是本文的核心结论之一。

### 公式在正文里只剩下解释文字

`Metric definition` 一节的写法是"Codon index was defined to measure the usage of the i-th codon and calculated as follows:"，然后直接接"Here, xij denotes the number of occurrences of the i-th codon in the j-th gene..."。RSCU、RSAU、RSIU、氨基酸组成四个指标都是这个格式：说"as follows"之后没有公式，只有对符号的解释。这说明 HTML 版本丢失了公式对象。四个自定义指标是本文全部定量分析的基础，读者若不能看到公式，就只能靠符号解释反推，而 RSCU 的加权方式（"IP FPKM as the weight of each gene"）与 RSIU 的归一化方式（"xij denotes the RPM of the j-th isodecoder"）都是容易被误解的地方。这个问题在纯文本阅读时无法绕过。

### 置换检验的 p 值有三种写法，没有一次写成 p 值

统计报告的方式在全文不统一。`Fig. 2D` 写"the observed mean CV of the isoacceptors among tissues was greater than 86% of 10,000 permutations"；`Fig. 2G` 写"could be obtained 9957 times out of 10,000 permutations"；`Fig. 3C-D` 写"the mean CV of isotype expression across these three tissues is greater than all 10,000 permutations"；`Fig. 4H` 写"significantly higher than the CVs based on randomly sampled 5% genes"（未给数字）。四种表述对应四个不同的证据强度，但没有一处写成"p = 0.14"或"p < 0.0001"这样可以直接引用的形式。方法里也没有一个统一的置换检验小节，只在 `tRNA and translatome analyses` 里用两句话交代了置换方式与 p 值的计算方向。对一篇以"动态图谱"为定位的资源型论文，统计口径的不统一会让后续想复用这套分析的人难以对齐。

### 数据与代码都存了，但只存在一个仓库

`Data availability` 写"The raw sequencing data of DM-tRNA-seq and RiboTag-seq in this study have been deposited in the Genome Sequence Archive at the NGDC, BIG, CAS / CNCB (GSA: CRA005907), and are publicly accessible at https://ngdc.cncb.ac.cn/gsa"；`Code availability` 写"Source codes used for processing and analyzing the DM-tRNA-seq and RiboTag-seq data have been submitted to BioCode at the National Genomics Data Center (NGDC), Beijing Institute of Genomics (BIG), Chinese Academy of Sciences (CAS) / China National Center for Bioinformation (CNCB) (BioCode: BT007304)"。两项都给到了可检索的编号与链接，这一点应当肯定。不足在于：只有 NGDC 一个仓库，没有 GEO/SRA 或 Zenodo 的镜像；没有给数据处理的完整参数文件（方法里给了 Cutadapt v1.18、Bowtie2 v2.3.5、STAR v2.7.5、StringTie v1.3.5 的版本与 Bowtie2 的参数，但 DESeq2 的版本、tAI 所用的 R 包版本、置换检验的随机种子都没有给）。

### 没有资助声明，但贡献声明里写着"Funding acquisition"

正文的结构是：`Materials and methods` → `Ethical statement` → `Code availability` → `Data availability` → `Competing interests` → `CRediT authorship contribution statement` → `## References`。没有 Funding 一段。而 `CRediT` 里明写"Yan Gao: Investigation, Funding acquisition"与"Shuibin Lin: Conceptualization, Writing – review & editing, Supervision, Project administration, Funding acquisition"，说明这项研究确实有资助。资助方是谁、资助号是多少，全文找不到。对一项使用小鼠品系构建、两种测序文库、三个组织取样的工作，资助信息的缺失会让读者无法判断资源来源与潜在利益关系。

### 伦理与动物报告只到批号一级

`Ethical statement` 写"Animal experiments were licensed with the Approval No. SYSU-IACUC-2021-000089 and performed in agreement with the guidelines of the Animal Research Committee of the First Affiliated Hospital, Sun Yat-sun University, China"（原文的 Sun Yat-sun 拼写少了一个 e）。批号给了，这是好的。缺的是 ARRIVE 清单要求的几项：动物数量（三组织各两只，共几只小鼠）、随机化（有无分组）、盲法（取材与判读是否设盲）、人道终点、饲养条件（只写了"12-h light/12-h dark cycle"）。对本研究而言，随机化与盲法的相关性较低（主要是取材与测序），但动物总数与取材时间应当写明——后者直接关系到 tRNA 定量的可比性。

### 术语层级定义得清楚，这是全文写得最好的一段

引言里把三个层级交代得很清楚："tRNA transcripts that carry the same anticodons but different sequences are termed isodecoders, while different tRNA species accepting the same amino acids are termed isoacceptors"，并给了具体数字"429 and 401 annotated tRNA genes in human and mouse genomes"与"There are 49 and 47 isoacceptors annotated in human and mouse genomes, respectively"。后文用到 isodecoder、isoacceptor、isotype、anticodon 四个层级时，读者能对得上。这在 tRNA 领域并不常见（许多论文把 isoacceptor 与 isotype 混用），值得记一笔。可惜的是，这种清晰没有延续到结果部分：`Fig. 2` 的标题、`Fig. 3` 的"tRNA isotype expression at amino acid level"与正文的"tRNA isotype"交替出现，读者仍需要自己判断"isotype"是否等同于"amino acid level 的合并"。

### 讨论里的推测没有标注为推测

讨论用三段篇幅讲氨酰化与修饰两条假说，语言是陈述式的："One possible post-transcriptional regulation that may result in tRNA differences between tissues is through the aminoacylation process, which might be regulated by free amino acid concentrations and the activities of aminoacyl-tRNA synthetases (aaRSs)"。这一段用了 possible 与 might，措辞是谨慎的；但下一段"Modifications occurring in the anticodon loop are essential to regulate mRNA decoding"用了陈述语气，读者容易把它读成本文的发现，而这些内容全部来自文献。讨论没有区分"本研究观察到的"与"文献报道的"，也没有在段末标注引用编号（HTML 版本的引用编号缺失），这使得读者很难判断哪一句有本文数据支撑。

## 版本与同行评审状态

本文文本取自 PMC 正文 HTML，没有页码、没有期刊页眉页脚，也没有出版方的分栏与图版位置信息，因此无法从版式判断这是出版方定稿还是接收稿；文本中四个自定义指标的公式在"calculated as follows"之后全部缺失，说明这份 HTML 在转换时丢失了公式对象。正文没有 `Peer review` 小节，末尾只有 `Ethical statement`、`Code availability`、`Data availability`、`Competing interests` 与 `CRediT authorship contribution statement`，期刊采用开放评审、单盲还是双盲，文本中没有任何交代。正文未见预印本、勘误、更正或版本更新声明，`Competing interests` 写"The authors have declared no competing interests."。元数据没有 peer_reviewed 记录，也没有随文附出的评审报告，故评审意见是否公开、审稿人是否要求过增加生物学重复，均无法核实。

DeepSeek
