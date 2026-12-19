# 超级增强子介导的 circRNA 呈现高环化剪接多样性与转录活性（*Nucleic Acids Research*，2025）
证据基础：全文（*Nucleic Acids Research*，2025；DOI: 10.1093/nar/gkaf505）

## 第三遍：报告、术语与可复现性

### 全文没有一节谈自己的局限

讨论用大量篇幅论证新指标的必要性，却始终没有一段收束本文的边界。唯一出现 "limitation" 的地方是在批评领域现状："These limitations fundamentally compromise circRNA detection sensitivity"，主语是别人的方法，不是本文的插补与单尾检验。对一篇以公共数据再分析为主、核心指标依赖插补的论文，缺这一节意味着读者要自己拼出风险清单：样本深度不一、细胞系为主、无外部验证、功能实验仅一株细胞。

### 自建流程没有一行代码

方法学部分列出了 CIRIquant、CIRCexplorer3、CIRI-long、HISAT2、BWA、Bowtie、ROSE、deepTools、RNAfold 等工具及多数版本号，参数则时有时无：KNN 插补给了 k、d、seed，ROSE 的 stitching 距离、TSS 排除窗口、H3K27ac 阈值一概未写，而 SE 的界定恰恰决定全文分组的起点。全文没有 GitHub、Zenodo 或任何脚本仓库，"circRNA isoform count"、"PSS（pan-cancer suppress score）"、"CIRSE 评分"三个自定义指标的计算公式只以文字散落在方法与图注中，没有可执行的伪代码或公式编号。第三方要复现，必须从零重建这三个分数。

### 数据公开了一半

自有 Nanopore 数据存于 GEO（GSE262357），公共 RNA-seq、ChIP-seq、CLIP-seq 的来源列在 Supplementary Table S2，circBase、SEdb 2.0、CircFunBase、Lnc2Cancer、CircNet、TCGA 的调用路径都写清了。这些都是加分项。缺口在于中间产物：插补前后的表达矩阵、每个基因的 isoform 列表、SE/TE/NE 的分组表、CIRSE 基因清单均未作为可下载文件提供，读者只能看图，不能重算。对以"资源"自我定位的论文，这等于把资源留在了图里。

### 术语自造，前后不统一

作者引入 "splicing circularization diversity" 与 "circRNA isoform count" 两个说法，摘要、结果与讨论交替使用，读者需要自己确认二者是否同义。类似地，"CIRSE" 展开为 "CircRNA Isoform Reduction for Shortened Enhancers in cancer"，而与之对照的 "CIILE" 只在对图注中出现一次解释。缩写密度偏高（SE、TE、NE、BSJ、CIRSE、CIILE、PSS、FSJ），图注中部分给出全称、部分没有。另有一处明显笔误："we got 101 BSJ-related RPBs"（应为 RBPs），出现在讨论段，说明语言校对不充分。

### 图表信息密度高，但缺少效应量

图注写得相当细：每张小图说明比较对象、检验方法与显著性标记（"****P < .0001"），部分给出基因数。缺的是效应量：箱线图只给中位数与四分位，没有组间差值或比值；生存分析给了 HR，却没给 95% 置信区间与校正前后的对比；热图的 z-score 未说明按行还是按列标准化。读者能判断"显著"，不能判断"多大"。

### 细胞与试剂的可追溯性

H1975 购自 ATCC，培养条件、传代间隔（2–3 天）、"After three passages" 取材都写了，这些是常规做法。未写的是 STR 鉴定、支原体检测与胎牛血清批号；三条 siRNA 的序列只在 Supplementary Table S1 中列出（正文未给）。没有人体或动物材料，因此不涉及伦理审批，文中也没有伦理声明——对纯细胞系工作这是合规的，但应有一句"无需伦理审批"的说明以免读者误解。

### 资助与利益冲突

Funding 列了五项：国家自然科学基金 32270603、82170512，中央高校基本科研业务费 BMU2021YJ057，广州国家实验室重大专项 GZNL2023A02009，北京市自然科学基金 5242010。Conflict of interest 声明 "None declared"。这两处披露是完整的，与多数同类论文相比没有隐瞒。

## 版本与同行评审状态

所据文本为 PMC 全文 HTML 形态，对应 Nucleic Acids Research 的期刊版本，含 Abstract、Graphical Abstract、Materials and methods、Results、Discussion、Supplementary data、Conflict of interest、Funding、Data availability 各节。文本中没有投稿与接收日期，没有随文公开的评审报告、审稿人意见或作者回复，也没有 "Peer Review History" 链接，因此外审轮次与修改内容无法核实。NAR 是否对本文采用透明评审、是否发布评审文件，同样无法从本文本判断。文本未见预印本声明，也未见更正（Correction）或撤稿通知；期刊后续是否发布勘误，无法核实。

DeepSeek
