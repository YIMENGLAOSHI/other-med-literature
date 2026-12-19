# SPAGRM：纵向性状全基因组关联分析中控制样本亲缘关系（*Nature Communications*，2025）
证据基础：全文（*Nature Communications*，2025；DOI: 10.1038/s41467-025-56669-1）

## 第三遍：材料、代码与文字的一致性

### 代码与结果的可获得性做得比同类工作好

Code availability 给出三层入口：R 包站点、GitHub 仓库、Zenodo 存档（10.5281/zenodo.14619471），并注明用于生成模拟与真实数据分析的脚本在 Zenodo 上；结果侧另有一个 Zenodo 记录（10.5281/zenodo.14633793）存放 GWAS 汇总统计。对照工具也标了版本：TrajGWAS 0.4.6、GRAB 0.1.1、GCTA 1.94.1。这在方法学论文里属于较规范的一档。欠缺的是：仓库是否打了与论文对应的 release tag、模拟脚本的随机种子、GRM 与 IBD 中间文件是否随存档发布，文本中都没有交代；读者能拿到代码，未必能逐位复现表 1。

### 数据与伦理链条完整，可核对

UK Biobank 申请号 78795，伦理批号为 North West Centre for Research Ethics Committees 的 11/NW/0382，并写明依据赫尔辛基宣言、参与者签署知情同意并可经国家记录链接随访。个体级数据需另行申请，符合 UKB 的规则；汇总统计公开，二者搭配合理。利益冲突声明"无"。这几项没有可挑剔之处。

### 表与正文的三处不一致

其一，Table 2 脚注写"each trait ... greater than 100 000"，正文却写最小样本量为 CA125 的 6 163。其二，Table 1 的表头"Empirical type I error rates ... at significance level and based on simulation replications"在纯文本里两个阈值与重复次数都是空白，读者无法知道每个格子对应哪个 α。其三，摘要写"identified 7,463 genetic loci"，未带"across 79 traits"的限定，容易被读成唯一位点数；实际的 7 463 是 79 个性状位点数之和，同一个位点在多个性状中出现会被重复计数。

### 术语与符号

缩写体系偏乱：正文定义 SPAGRM(INT) 为对残差做秩逆正态变换后的版本，讨论里又出现 "SPAGRM-PGS"（两阶段并入多基因评分），紧接着写成 "SPAGRM-PRS had superior performance"，同一方法两个名字。摘要里的 "GRM-free models" 也容易被误读为"不用 GRM"，实际含义是不需要把 GRM 作为随机效应写进零模型。图注中 WSalt/BSalt、WSnull/BSalt 等符号在纯文本中全部丢失，只能靠上下文猜，这对二次阅读（例如做系统综述的人）不友好。

### 计算成本的自述是诚实的，但与"scalable"并列时需限定

Fig. 5 报的数是：175 443 人、2 300 万变异，SPAGRM 302 CPU 小时，TrajGWAS 188 CPU 小时，SPAGRM(CCT) 408 小时；峰值内存 2.7 GB，优于 TrajGWAS。作者主动写出 TrajGWAS "was approximately 1.6-fold faster than SPAGRM"，没有掩饰。但摘要与讨论用 "scalable" 描述时没有带这个前提，读者若据此选工具，需要知道它在时间上并不占优，优势在内存与可处理相关个体。

### 选样与代表性

Table 2 标题是"31 selected longitudinal traits"，正文说"Table 2 presents basic summary information of 31 selected longitudinal traits"，但"selected"的依据没有说明——是按样本量、按临床重要性，还是按结果显著性挑的。若为后者，表 2 会误导读者对整体性状谱的印象。79 个性状的完整信息在 Supplementary Table 4，本文本未附。

## 版本与同行评审状态

本文本来自 PMC 全文 HTML（SOURCE: fulltext，DOI: 10.1038/s41467-025-56669-1），对应 *Nature Communications* 的正式版本；Peer review 一节写明"Nature Communications thanks the anonymous reviewers ... A peer review file is available"，说明该刊已公开评审文件，但文件内容不在本文本内，具体轮次、审稿意见与作者答复无法核实。文中引用了 Nature Portfolio Reporting Summary，其内容同样无法从文本核实。是否曾以预印本发布、发表后有无更正或撤稿，无法核实。文本未标版本号，故本文批判针对首发版。

DeepSeek
