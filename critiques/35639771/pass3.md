# PCGA：表型—细胞—基因关联分析综合网络服务器（*Nucleic Acids Research*，2022）
证据基础：全文（*Nucleic Acids Research*，2022；DOI: 10.1093/nar/gkac425，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 前端框架精确到小数点后两位，核心算法一个版本号也没有

正文把技术栈列到了罕见的细度：Vue（version: 2）、Element UI（2.15.7）、vxe-table（3.4.10）、ECharts（4.8.0）、PHP（7.3.23）、MongoDB（4.4.10）、Nginx（1.18.0），连 biomaRt 都给了 2.34.2。但真正决定结果的一组版本全部缺席："The main program for calculating phenotype-associated tissues, cell types and genes in the back-end is in KGGSEE"，KGGSEE 没有版本号；DESE 自 2019 年提出后是否改动过、迭代收敛判据、ECS 与 REZ 的参数，均未交代。换句话说，这篇文章为界面层提供了可复现的一切，为计算层什么也没提供。若第三方想复算 Figure 4 或 Table 2，需要的是 KGGSEE 的构建号与 DESE 的默认参数，而不是 ECharts 的版本。

### 案例研究的证据是一条会过期的任务链接

哮喘案例给出的"结果"是一个带任务号的网址：https://pmglab.top/pcga/#/results/phenotype_task?task_id=edd59e0b827974dc64a755d46dc1c59f。PTPN22 的例子同样以链接代替表格。任务记录存放在 MongoDB 的队列库里，这类记录通常按周期清理；正文没有承诺该任务号永久可访问，也没有把结果以表格形式落入文中或补充材料。于是全文最具体的两个演示（哮喘的 whole blood P=4.8×10⁻¹⁰、spleen P=2×10⁻⁷、lung P=8.3×10⁻⁶，T 细胞 P=6.6×10⁻⁹，118 个显著基因）在服务器清理任务或改版后将无法被任何人复核。作为对比，Figure 5 的散点与 Table 2 的清单是静态的，可复核；恰恰是最能说明服务可用性的部分，被交给了一个易失的地址。

### 上传数据的处置规则完全空白

服务的第一个操作是"users should upload a GWAS summary statistics file firstly"，文件需含染色体号、碱基位置与 P 值三列，且必须包含全部变异。GWAS 汇总统计源自个体基因型，多数队列的数据使用协议限制再分发，把它上传到第三方服务器涉及保存期限、访问控制与删除机制。正文对这三项没有任何说明：上传文件保存多久、是否被用于其他分析、用户能否删除、服务器在何司法辖区。这一条不在期刊格式要求之内，但对一个以接收用户数据为核心的功能而言，是唯一完全缺失的治理信息。方法处只提醒"the variants in the GWAS summary file must be full"，提示的是技术风险，不是数据风险。

### 同一个细胞类型总数有三种写法

摘要写"54 human tissues, 2,214 human cell types and 4,384 mouse cell types"；讨论写"54 tissues and 6,598 cell types"；Table 1 写"6,598 cell types (human and mouse)"。三种写法在数值上相容（2,214+4,384=6,598），但在信息上不等价：讨论与 Table 1 抹掉了人与小鼠的拆分，读者无法判断与 FUMA 的 2,679 相比时，比较的是人源单侧还是人加鼠。同一段引言还引用了 Human Cell Landscape 的"over a half million"细胞与 PanglaoDB 的"over 1 million human cells and around 4.5 million mouse cells"，这些是文献公布量，不是过滤后实际使用的细胞数；把它们与过滤后的 2,214 簇并置，容易让读者误以为本文处理了百万级细胞。

### 图注里有一个不可能成立的 P 值区间

Figure 4 图注末句写"To improve visualization, P-values are thresholded at 10–20"。按字面读，这是把 P 值截断在 10 到 20 之间，而 P 值不可能大于 1；作者的意思显然是 -log10(P) 的上限取 20。这一句在热图里承担的是色彩标尺的定义，写错方向会让读者无法还原色块对应的显著性。同一图注说"asterisks indicate Bonferroni-adjusted P< 0.05"，却没有给出校正所用的检验数，而这一数字在全文任何位置都找不到。相对而言 Figure 5 的图注是合格的：坐标轴含义、y=x 参考线、虚线代表的 Bonferroni 阈值、点的颜色编码与 Spearman 相关都写清楚了——同一篇文章里两张图的自明性差距，说明问题不是能力而是校对。

### 数据可得性只到网址一级

"DATA AVAILABILITY"写"The expression data and phenotype-cell-gene association data are available at https://pmglab.top/pcga/#/download"。没有版本号、发布日期、文件格式与体积、许可条款、校验值，也没有说明 1,871 套 GWAS 汇总统计本身是否随资源一并再分发（这些数据来自 GWAS Atlas 与 Neale Lab，各自的再分发条件不同）。同一节的优点是明确区分了"服务"与"数据"两类可得物，并给了具体路径。FUNDING 与利益冲突交代完整：国家自然科学基金 32100503、32170637，广东省项目 2017GC010644，广东省科技厅 2018B030322006，开放获取费用由 32100503 支付，"None declared"。这部分的规范度高于平均。

### 无法核实（需补充材料）

KGGSEE 的版本号与 DESE 的运行参数；服务承诺的维护期限与归档方案；任务号 edd59e0b… 的保存政策；用户上传数据的保存、访问与删除规则；1,871 套 GWAS 是否可再分发及其许可；Figure 4 中 Bonferroni 校正的检验总数；10–20 这一截断值的真实含义。以上在正文与可见补充材料中均无对应文字，本批判无法核实。

## 版本与同行评审状态

本文元数据中没有 peer_reviewed 记录，本文所据文本为 PMC 正文 HTML（经 DOI 回验与 metadata 一致），不是出版方 PDF 排版版，因此没有页码与期刊页眉页脚，也无法从版式判断这是出版方定稿还是接收稿。正文中没有交代期刊采用何种同行评审模式（开放评审、单盲或未声明），也没有出现审稿意见、作者答复或编辑决定记录。文本中未见预印本、勘误、更正或版本更新的任何声明，因此是否存在这些记录无法核实。可以确认的只有一点：文章的资助信息、利益冲突声明与数据可得性声明均已完整给出，且未提及任何更正历史。

DeepSeek
