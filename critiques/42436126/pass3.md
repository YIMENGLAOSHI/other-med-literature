# TACI 通过抑制线粒体 ROS 维持骨髓浆细胞存活（*Nature Communications*，2026）
证据基础：全文（*Nature Communications*，2026；DOI: 10.1038/s41467-026-75430-w，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 六个 Results 小节都是"标题写一遍、图注再写一遍"

第一个小节标题是 "TACI is essential for the maintenance of bone marrow polyclonal PCs"，紧随其后的图注首句是 "TACI promotes the maintenance of polyclonal PCs in the bone marrow."；第二节标题 "TACI is essential for the maintenance of immunization-induced LLPCs in the bone marrow"，图注首句 "TACI promotes the maintenance of immunization-induced LLPCs the bone marrow."（这一句还漏了介词 in）；第三节 "TACI is essential for the vaccine-induced protection against viruses by maintaining LLPCs"，图注 "TACI sustains the vaccine-induced protection against viruses by maintaining LLPCs."；第四节 "TACI protects PCs from mitochondrial dysfunction and ROS-mediated cell death"，图注同句重复；第五节 "ROS causes rapid death of PCs in vitro"，图注 "Mitochondria dysfunction induced quick death of PCs in vitro."（顺带把 ROS 换成了"线粒体功能障碍"，两个概念并不等同）；第六节 "Pharmacologic antioxidant treatment with NAC enhances influenza vaccine efficacy in mice"，图注逐字重复。

这是结构化学术出版系统里"小节标题字段"与"图题字段"同时被渲染的结果，六节里五节出现了完全或近乎完全的重复。对读者的直接影响是每一节开头都要读两遍同一句话；对索引与全文检索的影响是同一命题在同一页出现两次，被引检索时会重复计数。

### 编辑摘要里的缩写写错了

正文开头那段由编辑撰写的要点（"Here the authors show that …"）写 "genomic deletion of TACI specifically in plasma cells results in reduced numbers of LLCs and reduced vaccine efficacy in mice"。LLCs 在本文中不存在，全文通用的缩写是 LLPC（long-lived plasma cells），且该句前半段刚刚写过 "protects LLPCs from oxidative stress"，后半段就把同一个群体写成了 LLCs。

这类错误出现在编辑摘要里，通常意味着它没有被作者校对。同一段的另一处也值得注意："the cytokine receptor TACI, but not BCMA or BAFFR, protects LLPCs from oxidative stress and thus facilitates their survival"——把"protects from oxidative stress"写成了既成结论，而正文对这一点的证据是间接的（详见第二遍）。

### 基因名与蛋白名、细胞系的写法在全文有四种变体

Jchain-Cre ERT2 这个等位基因在全文出现了四种写法：图注里是 "Jchain-Cre ERT2"（带空格），Methods 的 "Tamoxifen treatment" 一节是 "Jchain-cre ERT2"（cre 小写），"Mice" 一节是 "JchainCre ERT2"（无连字符），正文里还出现过 "Jchain-CreERT2"（无空格）。同一个等位基因的四种写法会让读者在检索与复现时无法确定它对应哪个品系，也对不上 Jackson Laboratory 的正式命名。

同类问题还有基因与蛋白的大小写：正文用 "Taci was efficiently deleted" 指基因、用 "TACI+ PCs" 指蛋白，这个区分是对的，但 Fig. 1 图注写 "the percentage of TACI+ PCs in Taci flox/flox mice"，同一句里混用了小鼠品系名与蛋白名。荧光蛋白写成 "Prdm1-eYFP"（正文）与 "Prdm1-EYFP"（Fig. 5 图注）两种。

### 图注的统计信息不完整，且有一处检验方法与分组数不匹配

Nature Communications 的图注要求给出 n、误差棒定义与检验名称。本文多数图注做到了——"Data are mean ± s.e.m. P-values were determined by One-way ANOVA. Source data are provided as a Source Data file." 是标准写法，Fig. 4f 甚至给了细胞数（"Taci flox/flox: n = 45 cells; Jchain-Cre ERT2;Taci flox/flox: n = 46 cells"），这在该刊里属于较规范的一档。

不完整的地方有三处。Fig. 3k（抗 RBD IgG 分泌 LLPC 的 ELISpot 定量）没有给 n；Fig. 4n、4o 的 n 只在 Fig. 4l 的分组说明里间接给过；Fig. 6b–g 写了 "(n = 6 mice/group)" 却没有写检验方法。最需要指出的是 Fig. 5：图注写 "P-values were determined by unpaired two-tailed Student's t-test"，但 Fig. 5f 是六组（vehicle、CCCP、CCCP+Z-VAD、CCCP+Nec-1、CCCP+Fer-1、CCCP+氯喹、CCCP+NAC），用两两 t 检验处理六组比较会显著膨胀假阳性率，且没有说明是否做了多重比较校正。这一处恰好是"经典死亡通路抑制剂都无效"这个关键阴性结论的所在：若六组比较用未校正的 t 检验，那么"无效"的判断反而被"过度宽松的检验"所保护——宽松的检验更容易拒绝零假设，也就是说作者用了对自己不利的方向，但方法本身仍应改为单因素方差分析加校正后的多重比较。

### 报告规范声明了，但随机化与盲法从未提及

Methods 末尾有 "Reporting summary" 一节，写 "Further information on research design is available in the Nature Portfolio Reporting Summary linked to this article"。正文本身没有出现 ARRIVE 的字样，也没有随机化、盲法、样本量估算的任何描述。

本文在这方面的执行是参差的。做得好的地方有两处：肺损伤评分明确写了 "scored by two persons independently" 并给了完整的评分公式（"Score = [(20×A) + (14×B) + (7×C) + (7×D) + (2×E)]/(number of fields×100)"）；人道终点也写清楚了（"mice were humanely euthanized if more than 25% of initial body weight was lost"）。做得不好的地方是核心分组：基因型分组是遗传决定的，不存在随机化问题，但"哪些小鼠进入 NAC 组、哪只进入 vehicle 组"（Fig. 4l 的四组 8、8、9、9）没有分配方式；流式门控、ELISpot 斑点计数、电镜下线粒体计数（Fig. 4f）都是人工判读，除肺损伤外均未声明盲法。

"All experiments were repeated at least once, except the RNAseq experiment" 这一句也需要改写成具体次数。它现在是全文唯一关于重复性的陈述，而它既不能说明每个图是几次实验的合并，也不能说明"至少一次"是否包含预实验。

### 数据可得性做得较好，缺的是分析参数与代码

`## Data availability` 的原句是 "RNA-seq data of PCs isolated from Taci flox/flox mice and Jchain-Cre ERT2; Taci flox/flox mice (accession#: GSE306258) are available through Gene Expression Omnibus … Source data are provided with this paper."。

这是本批里少见的实质性声明：有 GEO 编号，有随文源数据（Source data 在多数图注里被逐一标注）。两样东西仍缺：一是 GSEA 的参数——用的哪个基因集库（MSigDB 的 Hallmark、C2 还是 C5）、版本号、置换次数、归一化方式、报告的 FDR 还是 nominal p，正文一个字都没有；二是代码，从 featureCounts 到 DESeq2 到 GSEA 的脚本未提供。这两样决定了 Fig. 4a 与 "469 genes altered" 能否被复算。

另外，GEO 条目本身需要包含样本元数据（每组几只、性别、周龄、处理时长）。正文没有给出 RNA-seq 的小鼠数，读者只能去 GEO 页面上找；若 GEO 元数据也不完整，这一次"只做一次"的测序就完全不可核查。

### 伦理与生物安全的信息不完整

Methods 的 "Mice" 一节写 "Experimental procedures were approved by the Animal Care and Ethics Committee of Zhongshan School of Medicine, Sun Yat-sen University (SYSU-IACUC)"。这里给了委员会名称，但没有给审批批号与批准日期。对一篇涉及活病毒攻毒（5×LD50 与 20×LD50 的 H1N1 鼻内接种）与活病毒载体疫苗（Ad5-nCoV 在 HEK293A 上扩增）的研究，生物安全等级、动物生物安全柜的使用、病毒操作的设施备案都没有交代。Ad5-nCoV 的制备写 "amplified by serial passage on HEK293A cells and purified chromatographically using Ad5-X Maxi Purification Kit"，但没有说明扩增代次与滴度测定方法，而免疫剂量是按 "1 × 10^10 of Ad5-nCoV particles" 给的颗粒数而非感染单位。

全文不涉及人体样本，因此没有知情同意问题；这一点在文本中没有被明确声明，读者需要自行推断。

### 资助与作者贡献

`## Funding` 列出四项资助（国家重点研发计划 2022YFA1105000 与 2022YFA1104100、国家自然科学基金 92168102 与 82271783、广东省与广州市基础研究项目），并写明 "to C. Xu"，即全部归于通讯作者。全文没有 "The funders had no role in study design…" 这类声明——这不是硬性要求，但在 Nature Communications 的常规体例里通常会出现。

首页标注 "These authors contributed equally: Yiming Zhu, Jun Chen, Haimei Lv"，三位共同第一作者；`## Author contributions` 里写 "YM.Z. designed the experiments, performed experiments, analyzed results, and wrote the manuscript; J.C. and H.L. performed experiments and analyzed results"，贡献描述与"共同一作"的标注之间是自洽的。C.X. 一人承担了 "designed and supervised the study, analyzed results, wrote the manuscript, and obtained funding" 四项，属于通讯作者的常规写法。

### 无法核实（需补充材料）

RNA-seq 的小鼠数与 GEO 元数据完整性；GSEA 的基因集库、版本与置换参数；469 个差异基因的 |log2FC| 与 FDR 阈值；分析代码；每张图对应的独立实验次数；NAC 组与 vehicle 组的分配方式；非肺损伤读数的盲法；SYSU-IACUC 的审批批号；活病毒操作的生物安全等级与设施备案；Ad5-nCoV 的扩增代次与滴度测定；自制流感疫苗的批间一致性与 HA 含量。以上在正文与可见补充材料说明中均未提供，本批判无法核实。

## 版本与同行评审状态

本文元数据中没有 peer_reviewed 字段，所据文本是 PMC 正文 HTML，不是出版方 PDF 排版版，因此没有页码、没有期刊页眉页脚，无法从版式判断所见是出版方定稿还是接收稿。同行评审信息在本文中是本批最明确的一例：`## Peer review` 一节写 "Nature Communications thanks Andrew Getahun, Pascal Schneider and the other, anonymous, reviewer(s) for their contribution to the peer review of this work. A peer review file is available."——可以确认本文经过外部同行评审，至少两位审稿人具名致谢、其余匿名，且评审文件随文公开，属于可核查的透明评审。正文与作者贡献中未见预印本、勘误、更正或版本更新的说明；`## Competing interests` 只写 "The authors declare no competing interests"。期刊的评审报告具体内容需到出版方页面查阅，本批文本中未包含该文件，因此评审意见与作者答复的细节无法核实。

DeepSeek
