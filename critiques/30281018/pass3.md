# 隐球菌减数分裂与担子成熟的遗传协调基础（*eLife*，年份无法核实）
证据基础：全文（*eLife*，年份无法核实；DOI: 10.7554/elife.38683）

## 第三遍：写作、报告与可复现

### 图注里 n 的写法有五种

同一篇文章里出现 "n = 150 for each strain"、">50 cells in each morphotype"、"Thirty-seven sporulated basidia"、"at least three independent mutants"、"Bars show the mean ± SD of three independent experiments"。读者无从判断哪张图的误差棒对应生物学重复、哪张对应被数出来的个体。eLife 的图注惯例要求把 replicate 与 measured object 分开写，这里没有分。

### 精确 P 与效应量普遍缺席

除少数几处给到 p=9.1×10⁻⁵、p=3.95×10⁻⁷ 之外，主图几乎只剩 ***p<0.001。像"晚期担子由 61.9% 掉到 2.7%"这样的百分比，最需要的是差值与区间，而不是星号。全文找不到一处效应量或置信区间。

### 自定义术语缺判定标准

BMS、pattern I–IV、snake-head、cup-shaped 都是本文自造的分类。Methods 只说"随机挑 >100 条菌丝"量直径，没交代由几人判读、是否盲法、分歧如何裁定。形态分类一旦缺盲法，很容易朝预期方向漂移；这一点必须在写作层面写清楚，因为它决定了 Fig 2C–E 和 Fig 6B、6C 的可信度。

### 数据与代码

RNA-seq 已交 GEO（GSE111975），而且图后附有 source data（Figure 4—source data 1/2），这两项是加分。缺的是：每个担子的直径原始测量表（也就是 BMS 的全部数值）、显微图像的原始文件、以及从 counts 走到 2228 个差异基因的脚本与参数。既然只用两个生物学重复做 DESeq2，counts 表更应公开，方便他人按同一参数复算。

### 披露栏目的空白

Funding Information 只剩"to Linqi Wang""to Guang-Jun He"等受资助人，基金编号在文本里为空；Author contributions 只有 Conceptualization、Formal analysis 之类的角色标签，没有对应姓名；Competing interests 声明无。这三处很像 HTML 转换掉的，但按现有文本，读者无法核对谁做了什么、由哪些项目出钱。研究对象是真菌，不涉及动物或人体伦理审批，这一项无需苛责。

### ## 版本与同行评审状态

本文本取自 PMC 全文 HTML，对应期刊的正式发表版本，页内含 eLife 的 DOI 与 decision letter 片段。文本可以直接读到审稿意见原话（例如"Figure 5B shows expression of WT Csa1 and Csa2 are only different at 24 hrs…"）以及逐条 Author response，可见至少经历过一轮实质性修回：作者说明标题由"coupling"改为"coordination"，并补做了七个时点的 RT-PCR 与系统发生分析。至于审稿人身份、审稿轮次、编辑最终决定、是否曾以预印本先行发布、发表后有无更正或撤稿，均无法从本文本核实；期刊分区与影响因子同样无法核实。

### 一处可以改进的写法

Results 从"建立 BMS"到"锁定两个基因"跨了五节，中间 840 个基因如何收窄到 8 个只在正文一段里交代，审稿人也提了同一问题（"where do these other co-expressed genes fit"）。作者以"inappropriate time point used in the previous microarray assay"作答，属于对自身方法局限的说明，但没有给出收窄过程的可复核表格，读者仍难以判断候选集是否被事后挑选。

DeepSeek
