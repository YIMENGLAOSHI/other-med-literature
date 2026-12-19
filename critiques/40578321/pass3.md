# clusIBD：面向低质量样本、基于非定相基因型数据的稳健 IBD 片段检测（*Genomics, Proteomics & Bioinformatics*，2025）
证据基础：全文（*Genomics, Proteomics & Bioinformatics*，2025；DOI: 10.1093/gpbjnl/qzaf055，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 关键公式在正文里是空的，方法节无法自证

「clusIBD algorithm」一节有四处本该出现公式的位置只剩标点：「can be estimated as for each marker, where and are the frequencies of the reference and alternative alleles」「Since the expected He value is , a universal threshold (tuniversal) can be estimated as .」「can be calculated as , where and denote the proportions of the genomes」「Therefore, can be estimated as」。每一个「as .」后面都应当是决定算法行为的等式——Rohg 在无关个体上的期望、tuniversal 的解析式、θ 与 IBD1/IBD2 比例的关系、IBD2 的通用阈值。这些式子缺失之后，正文只剩下定性描述，读者必须打开 GitHub 读源码才能知道阈值怎么算。

这类缺失在 HTML 版本里通常被归因于公式渲染失败，但对读者而言后果是一样的：论文的方法节无法独立复现结果。同一处还叠着 Table 1「Cutoff」整列为空的问题，两者相加意味着「阈值」与「分级」这两块最关键的规则在文本层面都不可得。对于一篇以工具发布为主旨、把「publicly available」写进摘要的论文，方法描述的完整性与代码的可获取性同等重要——代码能跑不等于方法可被评估。

### 指标定义放在图注里，核心比率的分母从未交代

四个评价指标的定义出现在 Fig. 2 的图注中：「Recall is the proportion of ground-truth IBD segments 50% or more of which could be covered by any one reported IBD segment. Power measures the proportion of lengths ... Accuracy is the proportion of reported IBD segments 50% or more of which could be covered by any one ground-truth IBD segment. Len.accuracy is the proportion of the maximum lengths overlapped ... divided by the reported lengths」。定义本身写得清楚，问题在于位置：这些是全文所有数字的度量基础，却只出现在一张图的说明里，方法节没有对应段落，读者若跳过图注就无法理解后面的表格。

「concordance rate」的问题更严重，因为它连定义都没有。「Kinship inference of ancient DNA」一节写「Only one pair of related individuals was correctly assigned, resulting in a concordance rate of 0.50%」，随后是 3.02 % 与 14.07 %。30 名个体两两组合共 435 对，1 对占 0.23 %，与 0.50 % 不符；若分母是「亲属对」，则约为 200 对，1 对正好 0.50 %。两种读法给出的结论差别很大，而文中从未说明分母是 435 还是约 200，也没有说明「related individuals」的判定范围（是否包含七级）。同一节的 14.07 % 与 65.71 % 同样缺分母。比率型指标不写分母，等于把可核对性交还给读者去猜。

### 术语与记号在正文内部不统一

同一个量在方法节叫 Rohg（rate of opposite homozygous genotypes），到讨论节变成 Roph：「clusIBD works by setting a threshold to distinguish IBD segments from non-IBD ones based on difference in Roph (the rate of opposite homozygous genotypes) distributions」。括号里的定义与缩写对不上，读者会误以为是两个不同的量。类似的还有：IBD2 的指标先写作 Rmismatch（rate of mismatches），随后又解释为「Rmismatch (rate of mismatches) or different genotypes」，同一句里给了两个名字。

θ 的使用也不统一：方法节先定义「the kinship coefficient ()」，随后在同一段里用 θ 表示同一概念，Table 1 的列名又是「Expected θ」，而正文叙述「pairs with ____ were assigned as unrelated」时用的还是空位。图注里的缩写同样随意：Fig. 4 的图注写「ID, identical sample; UN, unrelated individual」，但「ID」在遗传学语境中通常指 identity/identifier，用作「同一样本」的缩写会造成误读。这些不统一单独看都是小事，叠在一起会让一份以算法为核心的文稿在术语层面失去可检索性——读者按 Rohg 检索会漏掉讨论节，按 Roph 检索会漏掉方法节。

### 可复现性只做到「代码在 GitHub」，运行环境与版本一概未提

「Code availability」写得相当规范：GitHub 仓库地址、NGDC BioCode 编号 BT007882、以及「All the source codes for data analysis and figure generation are also available in the GitHub repository」，数据也存入了 GVM000992。这在同类工具论文里属于较好的一档，但仍缺三项让第三方能真正复跑的信息。

其一是运行环境：Implementation 只写「We have implemented clusIBD in Python, including support for multithreading」，没有 Python 版本、没有依赖库（numpy、scipy、scikit-learn 中的 KDE 实现）及版本、没有 conda 环境文件或容器镜像。其二是版本锚点：GitHub 仓库会持续更新，论文没有指明对应哪个 commit 或 release，也没有 Zenodo 归档 DOI，两年后读者拉到的代码未必是本文评测的那一版。其三是随机性控制：tuniversal 依赖「randomly select several samples」，但没有暴露随机种子参数，也没有在 Results 中报告重复运行的稳定性。三者叠加的结果是：即便拿到代码与数据，也无法保证复现出 31.37 %、14.07 % 这些具体数字。

### 把研究参与者的基因型上传到消费级族谱平台，伦理与数据治理没有交代

讨论节有一句很容易被略过、但性质相当严重的话：「We uploaded the genotype files of the 18 poor-quality DNA samples (0.1 ng, 150 bp, and 400 bp groups) to GEDmatch, a well-known third-party service and the main entry point for law enforcement to date.」18 份样本来自「six donors from a multi-generation family」，伦理声明写的是「Written informed consent was obtained from the participating subjects, and this study was approved by the Ethics Committee of Zhongshan School of Medicine ... (Approval No. [2023]016)」。

问题在于，知情同意的对象是「参与一项 IBD 检测方法学研究」，而把全基因组 SNP 基因型上传到一个面向执法检索的第三方族谱数据库，是完全不同性质的二次使用：数据一旦进入该类平台，参与者本人及其生物学亲属都可能被检索到，撤回极为困难，且平台的隐私政策与数据留存期限不受研究团队控制。文中没有说明同意书是否覆盖这一用途、伦理批件是否包含该条款、上传后是否删除、以及是否评估过对亲属的连带风险。对一篇以法医遗传学为应用目标的论文，这一段的数据治理空白比任何统计瑕疵都更需要被指出。

### 补充材料承担了过多结论，正文与附件的对应关系不清

正文对补充材料的依赖密度很高：Table S1 承载断点偏差的明细，Table S2 承载基因型错误率的分组，Table S3 承载七级关系那六个 16–22 Mb 片段的坐标，Table S4 承载 NE4m 与 NC10m 的共享片段，Fig. S1 至 Fig. S16 分别承载单峰情形、窗宽扫描、断点分布、各群体表现、r² 对比、GLIMPSE 前后对照等结果。也就是说，本文几乎每一个二级结论都要靠附件支撑。

这在方法学论文里可以接受，但需要正文把「哪张附件支持哪句话」写清楚。实际情况是，多处结论只以「(Figure S12A and B)」这样的括注出现，括注里没有任何数值；而正文又不提供附件的图表标题列表，读者只能逐个打开。Fig. 5A 的图注是唯一写得比较完整的（「Scatter plot showing IBD segment lengths estimated by clusIBD vs. IBIS, TRUFFLE, and IBDseq. Dotted line represents a line with a slope of 1」），其余如 Fig. 3 只有一句「Recall rate is the proportion of cases in which a relationship is correctly assigned as the true relationship」，没有说明样本量、重复次数与误差范围。

### 无法核实（需补充材料）

Rohg 期望值、tuniversal、θ 与 IBD1/IBD2 比例关系、IBD2 通用阈值的四个公式；Table 1 的三档 cutoff；「concordance rate」的分母与「related individuals」的判定范围；Python 版本、依赖库版本与容器镜像；对应本文结果的 commit 或 release 号；随机种子的设置方式与重复运行方差；18 份样本上传 GEDmatch 的知情同意条款与伦理批件范围；补充材料 Fig. S1–S16 的完整图注与数值。以上信息在正文与可见补充材料中均未给出，本批判无法核实。

## 版本与同行评审状态

本文所据为 *Genomics, Proteomics & Bioinformatics* 2025 年在线版本（DOI: 10.1093/gpbjnl/qzaf055），文本内可见 Ethical statement、Code availability、Data availability、CRediT 与 Competing interests 各节，属较完整的出版版本结构，但未见投稿/接收日期与评审模式说明。全文未提及预印本、勘误或版本更新；GitHub 仓库与 BioCode 条目均无版本号对应，故无法核实本文评测所用代码是否为当前公开版本。公式在 HTML 中的缺失（多处「as .」）提示这份文本经过转换而非原始排版，PDF 版是否完整无法核实。因此本批判的结论仅针对这一份文本。
DeepSeek
