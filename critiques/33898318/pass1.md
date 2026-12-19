# 未选择中国肺癌患者致癌驱动基因胚系突变图谱（*Frontiers in Oncology*，2021）
证据基础：全文（*Frontiers in Oncology*，2021；DOI: 10.3389/fonc.2021.647598，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 流程图的加减法在每个节点都对不上

`## Study Design and Patients' Information` 一节写"Of the 36,813 patients, 10,856 had no germline variants detected in any of the eight driver genes and were excluded. Of the remaining 25,948 patients harboring driver gene germline variant(s), 14 patients were identified with a likely pathogenic/pathogenic (LP/P) germline variant. Germline variants of uncertain significance (VUS) were identified in 10,512 patients."把这三个数放在一起，25,948 减去 10,512 再减去 14，剩下 15,422 人无处安放。作者把这 25,948 人定义为"携带驱动基因胚系变异者"，却又只交代了其中 10,526 人的变异性质，中间 15,422 人既不属于 LP/P 也不属于进入筛选的 VUS，按常理应是良性/可能良性变异，但正文从未说明。后果不是排版问题：所谓"未选择"队列的实际分析基数因此有三个候选值——36,813、25,948、10,526，而全文所有百分比（0.03%、0.3%、0.084%）统一用 36,813 做分母。一个在方法开头就无法闭合的流程图，使读者无法判断后续每一个患病率的分母究竟是接受测序者、胚系变异检出者，还是通过质控者。

### 基因层面的人数相加是 133，正文写 131

`## The Prevalence and Spectrum of Germline Mutations in Driver Genes` 一节给出的分布是 ROS1 31、MET 23、EGFR 22、ALK 22、RET 17、ERBB2 9、BRAF 9，七项相加等于 133。同一段的第一句却写"A total of 32 different germline mutations (seven LP/P or 25 VUS) were identified in driver genes from 131 lung cancer patients"。如果 P97（MET 与 ERBB2 各一个 VUS）与 P126（ALK 一个 VUS、RET 一个纯合 VUS）确实各带两个变异，那么 131 名患者对应 133 个变异实例是可以自洽的；问题在于作者从头到尾没有区分"患者数"与"变异实例数"，却在同一段里用患者数当分母计算基因分布：ROS1 的 26%、MET 的 18%、ALK 的 18%、RET 的 12%、EGFR 的 10%、ERBB2 的 8%、BRAF 的 8%，只有把 117 当分母才能凑出这套百分比，而 31+22+22+14+12+9+9 等于 119。也就是说 VUS 的总数在正文里同时存在 117 与 119 两个版本，相差的 2 例恰好是两名双重携带者。对一篇以"谱系"为核心贡献的论文，变异计数错 2 例意味着谱系图（Figure 2）与 Supplementary Table S1 至少有一处需要重算。

### 胚系判定规则把肿瘤等位频率写成了必要条件

`## Sequencing and Germline Variant Calling` 定义"Variants with allele frequency >10% in both WBC and tumor were determined as germline."这条规则只有下界没有上界，且把肿瘤组织的等位频率设为判定胚系的必要条件。它同时打开两个错误方向。第一个方向是把克隆性造血当成胚系：白细胞中 10%–30% 的变异完全可能来自 DNMT3A、TET2、ASXL1 等基因的克隆扩增，尤其在 62 岁中位年龄的肺癌队列里极为常见，而全文没有任何 CHIP 过滤步骤，没有提及这三个基因，也没有要求胚系变异落在 40%–60% 的杂合区间。第二个方向是把真胚系变异判成体细胞：肿瘤内发生杂合性缺失时，肿瘤等位频率可以低于 10%，按此规则会被直接排除出胚系集合。由于后文"Germline Mutations Also Occurred Somatically"一节的全部论证都建立在同一套判定之上，这一条规则的两个错误方向会原样传导到 Table 3。

### 三种样本类型混用，却只给了一套固定过滤阈值

同一节写"The sequencing depth was 1,000× for both tissues and their matched WBC samples, as well as 10,000× and 5,000× for plasmas and their matched WBC samples, respectively."组织 1,000×、血浆 10,000×，两种基质的背景错误率、DNA 投入量、白细胞污染比例完全不同；而过滤条件是"Variants with depth <50× or mutated allele reads <8× were filtered out"，一个固定的绝对读数阈值。在 1,000× 下，1% 等位频率的变异只有约 10 条支持读段，刚好贴着 8 条的边界；在 10,000× 下同样的 1% 有 100 条读段。于是同一批 36,813 人里，来自血浆的样本对低频胚系变异的灵敏度显著高于组织样本，而正文从未报告组织与血浆各占多少例。这个缺失直接决定了 Table 3 中"体细胞中也出现"的计数是否可比：若某个变异的携带者多数来自组织样本，它在体细胞列表中出现的机会本就更低。

### 统计检验与数据结构不匹配，且没有一处效应量

`## Statistical Analysis` 只有一句"Differences in groups were compared using Fisher's exact test, paired two-tailed Student's t-test or analysis of variance, as applicable."这里有三个具体错配。其一，年龄比较（61.0 岁 vs 64.0 岁）是两组独立患者之间的比较，配对 t 检验在结构上不成立；若作者真的用了配对检验，则 P 值无效，若实际用的是独立样本检验，则方法描述错误。其二，Table 1 的年龄以中位数[四分位间距]呈现（62.00 [54.00, 69.00] vs 62.00 [54.75, 68.25]），却配了一个参数检验的 P=0.76，正文没有正态性检验，也没有说明何时改用秩和检验。其三，Table 1 的性别是三分类（男 18,295、女 15,525、不详 2,993），Fisher 精确检验用于 2×3 表在技术上可行，但三个类别中"不详"占 8.1%，把缺失值当作一个水平参与检验会稀释真实差异。此外，Table 1 有五個变量、年龄另有三组对比（56.5、55.5、64.0，P=0.11 与 0.19），全文没有一处多重比较校正，也没有任何一个置信区间。

### 14 个人被拆成 7 对 7 之后仍在报告 P 值

`## The Association of Mutation Status With Clinical Characteristics` 与 Figure 4B 把 LP/P 携带者按是否合并体细胞驱动突变分成两组，中位年龄 56.5 岁与 55.5 岁，再与 64.0 岁比较，得到 p=0.11 与 p=0.19。以 14 名携带者计算，两组各约 7 人，其中还有 2 人无任何驱动突变、1 人携带 G719A，实际每格只有个位数。在这个样本量下，P=0.11 与 P=0.19 既不能排除也不能支持任何效应；更关键的是正文没有给出这两组的 n，也没有给出年龄的分布形态。Figure 4C 的 VUS 对比同样如此。把这种量级的检验结果写进摘要级别的论证链，读者无法据此判断"胚系突变是否提前发病"这一本可回答的问题。

### 人群频率用了两个互不衔接的阈值

测序一节写"Variants with population frequencies over 0.1% in the ExAC, 1,000 Genomes, dbSNP, or ESP6500SI-V2 databases were grouped as single nucleotide polymorphisms and excluded"，而 VUS 纳入标准写"major allele frequency (MAF) ≤0.01%"。这意味着 0.01%–0.1% 这一区间的变异既不被当作多态性排除，也不进入 VUS 分析，被静默丢弃。其次，四个数据库中 dbSNP 是归档库而非频率库，ESP6500 是旧版外显子计划，缺 gnomAD 东亚人群频率，对于一个全部由中国人组成的队列，这是最关键的一条参照缺失。第三，"MAF"在 Methods 被写成"major allele frequency"，在 Figure 1 图注被定义为"minor allele frequency"，同一个缩写指向两个相反的统计量。

### Table 3 只给计数不给分母，8.65% 算不出来

Table 3 的列是 Gene、Exon、Variant、No. of germline、No. of somatic、ACMG classification，例如 EGFR p.T790M 为 3 与 3,164、MET p.R1148Q 为 4 与 4、ROS1 p.R1948C 为 8 与 2、BRAF p.M564V 为 9 与 1。没有一列是"该位点可评估的患者数"，因此无法计算体细胞发生率，也无法做任何比较。正文"Germline Mutations Also Occurred Somatically"一节写"Somatic EGFR gatekeeper mutation exon20 p.T790M was seen in 3164 patients (8.65%)"，而 3,164 除以 36,813 等于 8.59%，正文没有交代 8.65% 的分母，两者相差约 0.06 个百分点，说明分母并非 36,813，但具体是多少读者无从得知。

### 无法核实（需补充材料）

Supplementary Table S1（逐患者变异清单，含转录本与 HGVS 命名）在 PMC 正文中只有外链，无法核对 131 与 133 的差额；36,813 例中组织样本与血浆样本各占多少；WBC 中等位频率的分布与 CHIP 过滤规则；15,422 名"其余胚系变异携带者"的变异性质；527 人筛选至 131 人的逐步剔除数；ACMG 分类是否经人工复核、使用了哪些证据码；是否有任何变异经 Sanger 或第二平台验证；Intervar 的版本与打分阈值；R 的版本与所用包；IRB 批号与批准日期。以上信息正文均未提供，本批判无法核实。

DeepSeek
