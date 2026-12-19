# ATOH8 结合 SMAD3 诱导细胞衰老并阻止 Ras 驱动的恶性转化（*Proceedings of the National Academy of Sciences of the United States of America*，2023）
证据基础：全文（*Proceedings of the National Academy of Sciences of the United States of America*，2023；DOI: 10.1073/pnas.2208927120，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 同一批 LUAD 样本，在正文里是 463 例，在图里是 458 例

正文写「In contrast to a well-known tumor suppressor CDKN2A, whose methylation was only 0.66% in 463 LUAD specimens, high levels of ATOH8 gene methylation were found in 11.8% of these specimens」。Figure 7H 的图注写「Aggregated methylation values of ATOH8, RASSF1, and CDKN2A in LUAD (n = 458) and normal lung tissues (n = 30)」，Figure 7I 的图注写「The proportion of 458 LUAD patients according to the β-values of methylation levels of indicated genes」。同一项甲基化分析，正文的分母是 463，两张图的分母是 458，相差 5 例，文中没有解释。11.8% 这个数字本身也需要分母才能复算：若分母是 463，则对应约 55 例；若分母是 458，则对应约 54 例。此外，"0.66%"与"11.8%"并列比较时，两个数字的性质是否相同（都是"超过某一 β 值阈值的患者比例"，还是一个是平均 β 值、一个是比例）没有交代；若前者是 β 均值、后者是患者比例，这一句比较在方法上不成立。

### 人体样本没有伦理批号，也没有知情同意声明

「Methods」一节的全部内容是：「Lung cancer clinical samples and information were collected from the Sun Yat-sen University Cancer Center. All animal experiments were approved by the Sun Yat-sen University Institutional Animal Care and Use Committee. Details of materials regarding cell lines, plasmids, human tissue specimens, antibodies, and reagents used in this study are provided in SI Appendix」。动物伦理有明确的批准机构，人体样本只有"从某中心收集"一句：没有伦理委员会名称与批准编号，没有知情同意的形式（书面、口头还是豁免），没有说明样本是新鲜组织还是石蜡块、是前瞻收集还是回顾存档，也没有说明数据是否去标识。研究涉及 143 例 LUAD 与 45 例 LUSC 的免疫组化、41 例的 p-SMAD3 相关分析、6 例的甲基化特异性 PCR，以及 8 例的蛋白检测——这些都需要对应的伦理授权。对一篇要提出"ATOH8 甲基化可作为液体活检早筛标志物"的文章，样本的来源与授权方式正是读者评估其能否走向临床的前提。

### 方法与材料几乎全部放在 SI Appendix，正文无法自证

正文的「Methods」篇幅很短，先交代样本来源与动物伦理，随后写「Details of materials regarding cell lines, plasmids, human tissue specimens, antibodies, and reagents used in this study are provided in SI Appendix」，最后写「Detailed methods of cell culture, plasmid transfection, RNA extraction, and real-time PCR, IP, SPR, IF, PLA, WB, IHC, EMSA, ChIP, clonogenic assay and soft agar colony formation assay, cell cycle analysis, mouse models and treatments, and data analysis can also be found in SI Appendix」。也就是说，十四个技术门类的参数全部不在正文。PNAS 的体例允许这样做，但本文正文中仍有多处需要方法自证的表述无法核对：ChIP-seq 的抗体与重复数、RNA-seq 的差异基因阈值、EMSA 的探针序列、SPR 的固定方式与拟合模型、PLA 的抗体对与阳性判定、流式细胞周期的门控策略、Ad-Cre 的滴度与肺部感染效率。这些不是"补充信息"，而是判断结论是否成立的必要条件。文末的「Supplementary Material」之下只有一句「This article is a PNAS Direct Submission.」，SI 本体在文本中不可见；正文引用 SI Appendix 图 S1 至 S8 达三十余次，读者在只读正文的情况下无法核查其中任何一张。

### 统计描述的措辞不可核查

八张图的图注统一写「Error bars represent mean ± SD derived from at least three or four independent experiments」。"at least three or four"是一个区间式的模糊表述：读者无法知道某一具体面板究竟做了三次还是四次，也无法知道"独立实验"是指独立传代的细胞、独立批次的转染还是独立的动物。t 检验与双因素方差分析的分工也没有统一逻辑：Figure 4 的图注写「Two-tailed Student's t test was used for statistical analysis in B, C, and H」，而 B 与 C 涉及多个处理组（对照、Ras、Ras + siATOH8 等），在多于两组时用 t 检验需要说明比较的是哪两组、是否做了校正。Figure 8 的图注中 "ns" 与星号并存，但没有给出各比较的具体 P 值。

### 术语、排版与引用的细节

正文出现「which potently accelerates tumorigenesis of lung cancer that usully bears intact TGF-β signaling components」，"usully"应为 usually；Figure 5 的图注写「Tumor Burden Score2 (TBS) = (maximum tumor diameter)2+ (number of tumors)2」，两处上标在文本中丢失，读者会读成"Score2"这一名称而不知其含义。ATOH8 的缺失突变体在正文中写作「ATOH8-△PRR」（三角符号）与「ATOH8-ΔbHLH」（希腊字母 Delta），两种写法混用。图内引用普遍写成「Fig. 1 C and D and SI Appendix, Fig. S1D」这样的长串，正文与补充图的边界被反复穿越，读者很难建立"哪个结论由哪一张图支撑"的映射。参考文献表只有 46 条标题，没有编号、作者、期刊与年份，正文中也没有任何引文标注，因此"我们的既往研究显示 SMAD3 与 SMAD2 具有完全相反的靶基因谱"这类关键背景陈述无法定位到具体文献。

### 数据可得性的覆盖范围太窄

「Data, Materials, and Software Availability」的全部内容是「RNA seq and ChIP seq data have been deposited in Gene Expression Omnibus (GSE190062)」。这覆盖了两类高通量数据，但没有覆盖：小鼠肿瘤计数与生存的原始记录、免疫组化的全景扫描图、甲基化分析的中间矩阵（β 值）、以及任何分析代码。对一篇核心结论依赖"共占据基因数""差异基因数""甲基化比例"的研究，可复现性取决于这些中间结果能否被重新计算，而目前只有一个 GEO 编号。

### 无法核实（需补充材料）

463 与 458 两个分母的差异；"0.66%"与"11.8%"的指标性质；人体样本的伦理批准编号与知情同意形式；SI Appendix 中十四个技术门类的具体参数；各面板的独立实验次数；t 检验在多组比较中的具体对比；EMSA 探针与 de novo motif 序列；参考文献的编号与出处；甲基化 β 值矩阵与分析代码。以上均无法从所据文本核实。

## 版本与同行评审状态

所据文本为 PMC 正文 HTML 抽取的纯文本，末尾保留了「This article is a PNAS Direct Submission.」这一条说明，指向该刊的直接投稿通道（由作者指定的院士处理稿件），但这一提法本身并不等同于评审类型，正文未进一步说明评审过程；文本亦无 PDF 的页码与期刊页眉，无法据此判断定稿与接收稿的差异。元数据中没有 peer_reviewed 字段，本文是否经同行评审无法由文本单独确认。正文没有出现预印本、勘误、更正或版本更新的说明，也没有致谢与资助声明（资助信息可能随 SI 提交）。通讯作者与单位标注在文本中未保留，责任作者无法确认。综上，本批判只就已见文本立论，不对版本状态作进一步推断。

DeepSeek
