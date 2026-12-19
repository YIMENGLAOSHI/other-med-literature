# 成年精原干细胞的化学重编程：真正多能性与印记重建（*Protein & Cell*，2022）
证据基础：全文（*Protein & Cell*，2022；DOI: 10.1093/procel/pwac044）

## 第三遍：写作、报告规范与可复现性

### 正文与补充材料编号互相打架

正文说化合物库列于 "Table S4"，而 Fig. 3B 的 SSLP 引物同样写作 "Primers were listed in Table S4"。一个编号被两套完全不同的内容占用，读者无法确定哪一份是化合物清单、哪一份是引物。Fig. 2H 的撤药组在正文与图注中分别被称作 "5C withdrawing different chemicals" 与 "5C and 5C withdrawing different chemicals"，同一实验两种说法。Fig. 1B 的图注只描述了 day 0、10、19 与 gPSC-1 (p1) 四幅图，正文却据此论证"16–20 天出现 OG(+) 集落"的时间窗，图与论断之间没有一一对应。

### 句子层面的断裂说明校样不严

"Spontaneous SSC-reprogramming efficiency has been reported to vary across laboratories, hence we adopted a relatively efficient and reproducible system created by." 一句以 "created by" 结尾，引用编号在排版中丢失；类似的 "performed according to the previously study"、"as previous study" 在多处出现。Fig. 1M 的对照实验（SSC 重编程与 CiPSC、iPSC 的 stage 划分）在 Methods 里只有一段说明，没有给出三个阶段的分界依据。这类问题不影响数据，但让"方法可复现"打折扣：读者无法确认所依据的究竟是哪一套培养方案。

### 统计报告只给星号

除 Fig. 3J 把 P 值直接标在连线上，其余所有比较都是 *、**、***、**** 或 ns，没有精确 P、没有效应量、没有置信区间。以 Fig. 3G 的新生仔体重为例，各组样本是个位数的幼仔，均值差用一个星号表达，读者无法判断差别的量级。图注也没有说明误差棒是 SD 还是 SEM，只说 "mean"。

### 数据可得性只做了一半

Data availability 写 "The scRNA-seq and WGBS data are deposited in the Gene Expression Omnibus (GEO) under the accession code GSE186260"，并称 "All other data supporting the findings of this study are available from the Lead Contact upon reasonable request. All codes in this study are available upon reasonable request." 单细胞甲基化（scTrio-seq2，1,089 个细胞）是否在同一登录号下没有交代；分析代码以"合理请求"代替公开仓库，与当前期刊对代码的要求不符。原始图像（免疫荧光、SSLP 胶、Western blot 未裁剪图）、流式原始文件、四倍体胚胎的逐枚记录均未提供。

### 动物实验的报告要素

伦理声明只给出一句 "Animal procedures were performed according to the ethical guidelines of the South Medical University Animal Ethics Committee (L2016149)"，而 Methods 首句又写小鼠来自 "Southern Medical University" 实验动物中心，机构名称前后不一。四倍体补偿涉及超排、电融合、假孕受体与剖宫产，这些环节的受体数量、术后护理、安乐死标准、胚胎丢弃标准一项未写；随机化、盲法与样本量依据同样缺失。按 ARRIVE 的关键条目逐项对照，本文能对上的是品系、性别（B6D2F1 雄）、年龄（PND5.5）与饲养条件，其余多为空白。

### 值得肯定的报告细节

并非全部缺失：细胞株身份用 SSLP 覆盖多条染色体做了验证（Fig. 3B），Oct4-EGFP 基因型用 PCR 复核（Fig. 3C），畸胎瘤做了三个胚层取材，核型与生殖系传递都有交代。这些是干细胞领域最容易被省略的身份与多能性证据，本文给得比多数同类论文完整。问题在于这些证据的呈现方式（图、表、补充表）没有统一的清单，读者需要自己在正文、图注与补充材料之间拼接。

## 版本与同行评审状态

所据文本为 PMC 全文，对应 *Protein & Cell* 的期刊版本，含 Abstract、Introduction、Results、Discussion、Materials and methods、Supplementary information、Conflict of interest、Data availability、Author contributions 各节。文本内没有投稿、修回、接受的日期，也没有公开的评审意见、作者回复或编辑决定信；评审轮次、审稿人身份、是否经过外审，均无法从文本确认。文中未出现预印本声明，也未见更正（correction）或撤稿（retraction）记录；期刊是否发布过针对本文的评论或勘误，无法核实。DOI 为 10.1093/procel/pwac044，与文本一致。

DeepSeek
