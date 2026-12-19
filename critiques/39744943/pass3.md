# 全外显子组关联研究揭示遗传变异对鼻咽癌肿瘤微环境组分的影响（*The Journal of Clinical Investigation*，2025）
证据基础：全文（*The Journal of Clinical Investigation*，2025；DOI: 10.1172/jci182768，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 可见文本没有图注，所有面板的 n、误差棒与检验方法都无法核对

这份正文里，八张主图只有正文中的括注（如「(Figure 3C)」「(Figure 7, E–G)」「(Supplemental Figure 4)」），没有任何一条图注说明每个面板画的是什么、每组几只、误差棒是 SD 还是 SEM、用的是哪种检验。

这对一篇以遗传关联加功能验证为主体的论文影响很大。遗传学部分尚可从正文与方法中还原（样本量、阈值、模型都写了），但功能实验部分几乎全靠图：RPL14 敲低的 Western blot 有几条带、过表达的效率是多少、Transwell 每组的细胞数、移植瘤每组几只小鼠、免疫荧光的标尺与曝光条件——这些信息在可见文本里一处都找不到。方法节给出的是操作流程（「a total of 1 × 105 NPC cells were plated in a 12-well plate with 3 replicates」），而不是每张图对应的样本量。

缺少图注还有一层后果：读者无法判断统计比较的单位。以细胞实验为例，三次技术重复与三次生物学重复在统计上完全不等价，而正文只写 replicates，不写是哪一种。本文多处报告 p 值而不给 n，等于把判断「这个差异是否可信」的最后一步交给了读者去猜。

### 术语与数字在关键处不一致，且错误分布在标题级结论附近

摘要把发现写成「3 germline genetic variants」，结果节列出的是五个独立关联（RPL14 的 rs2276868、SELE 的 rs5361、HLA-B 的 rs1050462，以及作者标为「known」的 A_62_Q 与 HLA-DQB1*03:01:01）。复现阶段又写「significant associations of the 4 variants in RPL14 and HLA loci」——这个短语在语法上无法确定修饰关系，读者不知道「4」指哪四个。

正文中还有若干处明显的文字错误，且集中在需要精确的位置：「those in the top percentile rage (95%–100%)」应为 range；「injected into the foot pads of the node mice」应为 nude mice（裸鼠写成「淋巴结小鼠」，在方法节里会直接误导读者对模型的判断）；「0.05% 3,30-diaminobenzidine」应为 3,3′-diaminobenzidine；「Htseq was used to quantify reads counts」应为 HTSeq 的 count 模式或 featureCounts。方法节还写「Bowtie was used to map post-QCed reads」，而测序是「paired-end 2 × 150 bp」，Bowtie 1 对双端数据的支持有限，通常应说明用的是 Bowtie2 还是允许 discordant 比对。参考基因组写的是 hg19，在一篇 2025 年的论文里使用这一版本需要说明理由（例如与既往数据可比），文中没有。

### 动物实验的报告项几乎整体缺席

「In vivo tumor xenograft」一节写：「Six-week-old male BALB/c nude mice (Beijing Vital River Laboratory Animal Technology) were grown in a specific pathogen–free (SPF) environment」，随后是注射细胞数、观察间隔、终点时间与体积公式。

缺的是：每组小鼠数、如何随机分组、是否盲法测量瘤体积、有无排除标准、人道终点如何定义、以及 IACUC 的批准编号。「Study approval」一节只写「all experiments were performed in strict accordance with the instructions approved by the Institutional Animal Care and Use Committee of Sun Yat-sen University」，没有任何编号或批件日期。三项动物实验（皮下移植、共移植、足垫淋巴转移）全部如此。

此外，只用了雄性小鼠，而论文在「Sex as a biological variable」一节写「Our study examined male and female humans, and similar findings are reported for both sexes」——这一句只覆盖人类受试者，没有说明为何动物实验只用雄性。对一项研究肿瘤生长与转移的实验，单一性别是一个需要交代的选择。

### 人源内皮细胞的来源与伦理在文本中找不到

SELE 部分的核心实验材料是 HUVEC，方法节写「HUVECs were isolated and cultured in ECM medium (ScienCell) supplemented with 15% FBS and 0.03 mg/mL of endothelial cell growth supplement (ECGS)」。「were isolated」暗示是自行分离，但既没有说明分离自哪家医院的脐带、也没有伦理批件、没有供者知情同意、没有细胞鉴定（CD31/CD105 流式）与代次信息。

相比之下，NPC 细胞系的交代是规范的（来源、赠予者、支原体检测、培养条件俱全）。同一节里两种材料的报告标准不一致，说明这不是整体疏忽，而是人源原代细胞这一环节被跳过了。

### 统计节过于笼统，无法判断每个比较用了哪种方法

「Statistics」一节的原文是：「Association tests between genotypes and phenotype were performed using linear or logistic-based Wald test where appropriate. Continuous variables were compared using Student’s t test (2-tailed), Mann-Whitney U test (2-tailed), or ANOVA (1-way) where appropriate. Multiple testing correction was applied using Bonferroni’s, FDR, Šidák’s, or Dunnett’s methods where applicable.」

四个「where appropriate/applicable」把方法选择完全交给了读者想象。全文有数十处组间比较，涉及多组、多时间点、多浓度，哪些用了 ANOVA、哪些用了 t 检验、事后检验是什么、是否需要多重校正，正文一处都没有对应。对一张有五个组、三个时间点的生长曲线，用 t 检验逐点比较与用双因素方差分析会给出不同的结论，而本文没有交代用了哪一种。

### 数据可得性是本文最强的一环，但代码与中间产物仍缺

「Data availability」写得比同类论文完整得多：WES 与 Cap-seq 的基因型数据存入 NGDC 的 GVM（GVM000580，受控访问并说明了隐私法律的原因）；bulk RNA-Seq 存入 OMIX（OMIX004586）与 GEO（GSE102349）；scRNA-Seq 列出三个 GEO 编号与 GSA 的 HRA000087；关键数据存入 Research Data Deposit（2411010001）；并声明「Values for all data points in graphs are reported in the Supporting Data Values file」。

这一套做法在遗传学论文里属于上乘，尤其「Supporting Data Values」这一项，直接解决了上一条提到的「图上没有数字」的问题。仍缺的是分析代码与中间产物：rcPRS 的权重表与计算脚本、GREML-LDMS 的分层参数、单细胞 eQTL 的模型设定、以及 NKRF 候选转录因子的筛选流程。这些恰是别人最想复现、也最容易因参数不同而得到不同结论的部分。文中对此只有一句「Details are described in Supplemental Note X」，把可复现性交给了附件而非公开仓库。

### 无法核实（需补充材料）

八张主图与全部补充图的图注、每组 n 与误差棒定义；功能实验是技术重复还是生物学重复；每组小鼠数与 IACUC 批号；HUVEC 的供者来源、伦理批件、细胞鉴定与代次；Bowtie 版本与双端比对参数；使用 hg19 的理由；统计节四个「where appropriate」的具体对应；rcPRS 权重表与计算脚本；GREML-LDMS 分层参数；单细胞 eQTL 模型；NKRF 筛选流程；rs1050462 的既往报道情况。以上信息在正文与可见补充材料中均未给出，本批判无法核实。

## 版本与同行评审状态

本文所据为 *The Journal of Clinical Investigation* 2025 年发表版本（DOI: 10.1172/jci182768），文本包含 Results、Discussion、Methods（含 Sex as a biological variable、Statistics、Study approval、Data availability）与 Author contributions，结构完整，但未标注收稿、接收或修回日期。JCI 实行匿名评审，正文不公开审稿意见，本文件亦未见作者回复，故无法判断上述 λ 解读、基因水平多重检验与「中介」表述是否在评审中被提出。全文未提及预印本、勘误或版本更新。可见文本缺少全部图注，且保留了「node mice」「percentile rage」等错误，说明这份 HTML 未经过完整转换或校对，出版版本的图注与正文是否一致无法核实。因此本批判的结论仅针对这一份文本。
DeepSeek
