# 六种法医常见体液/组织 small RNA 图谱的大规模平行测序表征（*Genes*，2022）
证据基础：全文（*Genes*，2022；DOI: 10.3390/genes13091530，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 正文的分组计数与 Table 2 的清单差一条

正文写"followed by the SE group (a total of 25 with eight miRNAs, 11 piRNAs, and six snoRNAs)"。Table 2 的 SE 行"This study"栏里列出的 miRNA 是 miR-891a-5p、miR-888-5p、miR-12136、miR-122-5p、miR-202-5p、miR-4477b、miR-509-3-5p、miR-890，共 8 条；piRNA 是 piR-001089、piR-004800、piR-005660、piR-005816、piR-006557、piR-012901、piR-013521、piR-015150、piR-019823、piR-020247，共 10 条；RF 编号 6 条。8+10+6=24，与正文的 25 不符，piRNA 一栏也差一条。其余各组可以自行对上：VB 19+8+14=41，MB 6 条，SK 10 条（全为 RF），VS 8 条（3 个 miRNA + 2 个 piRNA + 3 个 RF），SA 为"-"。合计 41+25+10+6+8=90，恰好等于摘要的 90，说明差额出在 SE 一行的清单漏列，而非作者的统计口径。这类"总数对、明细少一条"的差异在标志物论文里不是小事：读者据此清单去订 qPCR 引物，会少买一条。

### Table 3 与正文对同一个标志物的特异级别描述相反

正文举 miR-144-3p 为例："its specificity reached level IV in four of the five pairwise groups (MB_SA, MB_SE, MB_SK, MB_VB, MB_VS) and reached level III in the remaining group"。Table 3 中 MB 行 miR-144-3p 的记录是"1 4"，即 level I 有 1 组、level IV 有 4 组，没有 level III。按 Table 3 的注，level I 对应"1 < log2FC ≤ 2"，level III 对应"3 < log2FC ≤ 4"。也就是说，正文说剩下的那一组是 3–4 倍差异，表格说那一组是 1–2 倍差异。同一处还有括号内的枚举把五组全部列进去（MB_SA、MB_SE、MB_SK、MB_VB、MB_VS 恰好是五个组），读起来像"四组为 IV、五组中的其余一组为 III"却把五组全数点名。这段是全文中唯一一处手把手教读者读分级表的示范，示范本身出错，表 3 的可信度就无从建立。

### 工具名与"默认参数"三处失准

方法写"The analysis of differential expression was performed using DEGseq2 with default thresholds (q-value < 0.05 and the absolute value of Log2 Ratio >1 (two folds)"。DESeq2 的默认判据是 padj < 0.1 且不设 log2FC 阈值，DEGseq 则是另一套（基于 MA-plot 的 Poisson 模型），"DEGseq2"把两者混成一个名字；括号里给出的阈值也不是任何一个工具的默认值，而是作者设定的。参考基因筛选写"were screened by ERgene using default parameters"，但未给 ERgene 的版本与稳定性指标（如 geNorm 的 M 值或 CV）。比对写"mapped ... with Bowtie2 using default parameters"：Bowtie2 的默认 end-to-end 模式对 18–30 nt 短读并不合适，且全文没有交代多重比对读数如何处理——一个 miRNA 家族的成熟序列常同时比对到多个前体，计数时按全部、按最佳还是按随机分配，会直接改变 ASM 的倍数变化。三处合起来，使 2.4 节无法被第三方照做。

### 命名与编号系统不统一

同一批标志物在两张表里用了两套写法：Table 2 写作"piR-005660""piR-020247"，Table 3 写作"piR_005660""piR_020247"，连字符与下划线混用；snoRNA 在 Table 2 里一律写作 RF 编号（RF00285、RF01297、RF00026(U6)），没有给出对应的 SNORD 名称，而讨论里又用 SNORD115、SNORD116 这样的基因名，读者无法在两套命名之间建立映射。miRNA 一侧同样不统一：Table 2 的已发表栏写"miR-144、miR-214"，本文栏写"miR-144-3p、miR-144-5p、miR-214-3p、miR-214-5p"，成熟链的标注口径只在本文栏出现。这些不一致会被下游使用者直接继承。

### 图注不承担统计学说明

图注全部只描述画了什么，不给检验、不给 n、不给误差。Figure 1 的注是"A comparison of the RIN value with the corresponding concentration (A), read count (B), and mapping rate (C)"，没有相关系数或拟合线；Figure 4 的注是"The expression distribution in 30 forensic related samples"，未说明 B 面板为什么要以"average EXP > 1"作筛选；Figure 5 的注写"revealed by hierarchical clustering based on Euclidean distance (A) and unsupervised t-SNE method (B)"，t-SNE 本身就是无监督方法，"unsupervised t-SNE"是冗余表述，且未给困惑度与随机种子；Figure 7 的注只有一句"The expression level of the 11 reference genes screened in this study"，没有任何稳定性指标。图 3A 的"RNA class percentage"与图 3B 的"intersection distribution"之间的关系也没有文字说明。

### 解释性句子的逻辑质量

若干处解释无法成立或近乎同义反复。"One possible reason is that venous blood carries more important physiological functions while skin does not"——用"血液功能更重要"解释静脉血高表达 RNA 更多，既无机制也无文献。文中还有"the read counts of the clean segments were in the 1.00 × 106, which fluctuated up and down in most samples"，"in the 1.00×10^6"缺单位与主语，读者不知道这是每类片段的读数还是总读数。3.2 节写"we utilized the BGISEQ-500 as a sequencing platform, which could minimize the replication errors and make the read distributions more even"，这是一个平台层面的性能主张，却没有任何平台间比较数据支撑（参考文献里有一篇 BGISEQ-500 与 HiSeq4000 的植物转录组比较，但本文未做同类实验）。

### 数据可得性、补充材料与伦理

数据可得性写"The data presented in this study are available on request from the corresponding author. The data are not publicly available due to the restriction of privacy and law"。small RNA 表达矩阵本身不含可识别个人信息，完全可以去标识后存入 GSA 或 GEO 的受控访问区；以隐私与法律为由完全不公开，使"5204 个 small RNA、90 个 ASM"这一核心产出无法被任何人复核。补充材料共 5 项（Table S1–S3、Figure S1–S2），在 PMC 正文 HTML 的"Supplementary Materials"里只有题名与一句说明，链接为空，因此 Table S1 的逐样本信息实际上不可得。伦理部分达标：写明经中山医学院伦理委员会批准（No. [2022]026）、遵循赫尔辛基宣言、全体志愿者知情同意，作者贡献与利益冲突声明齐备，资助写在 Author Contributions 的"Funding Acquisition, H.S."，但正文没有独立的资助段落与项目编号。

## 版本与同行评审状态

本文所据文本为 PMC 正文 HTML，不是出版方 PDF 排版版，因此没有页码与期刊页眉页脚，无法据版式判断它是出版方定稿还是接收稿。元数据中没有 peer_reviewed 字段；正文未附审稿历史、编辑姓名或评审报告，MDPI 采用何种同行评审模式（单盲、双盲或开放评审）在文本中无法确认——文中只有一句"Publisher’s Note: MDPI stays neutral with regard to jurisdictional claims"。是否存在预印本、勘误或更正，正文未提及。可确认的是 DOI 10.3390/genes13091530 与 2022 年的卷期信息缺失；其余版本信息无法核实。

DeepSeek
