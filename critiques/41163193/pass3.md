# 用 FIND 模型在人类近期适应背景下区分变异的有害性与性状调节效应（*Genome Biology*，2025）
证据基础：全文（*Genome Biology*，2025；DOI: 10.1186/s13059-025-03843-9，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 特征数在结果与方法之间差了三倍多

结果一节写"we systematically computed and integrated 289 variant annotation features across the entire genome"，`Fig. 1D` 的图注也是"Heatmap of 289 features"；方法一节的 `Feature integration and engineering` 末尾却写"Features from CADD that expand due to the treatment of categorical annotations. There are a total of 906 features after feature engineering and subsequently utilized for model training."。同一篇论文对"模型输入了多少个特征"给出两个相差三倍的数字，且没有任何过渡句解释从 289 到 906 的映射。更麻烦的是 `Fig. 5` 的 SHAP 归因只提"a union of 15 critical features"，这十五个是在 289 的层级还是 906 的层级上算的，正文没有交代。方法一节还写"All variant annotation data were stored in a tabular format file, which, after compression, exceeds 1.2 TB"，这个体量说明特征矩阵确实很大，但体量大不等于特征数的定义可以含糊。

### 背景一节被截断在半个句子上

`Background` 中的句子以"However, it is exceedingly challenging to compile a 'ground truth' variant set for alleles that are neither unequivocally deleterious nor non-functional. This limitation significantly constrains th"结束，句子断在"th"上。这不是排版换行，因为紧接着出现的不是补完这句话的下文，而是"In this study, we integrated a multi-class ensemble..."，即在"However, it is exceedingly challenging to c…"之后直接接上"we integrated a multi-class ensemble…"，中间缺少过渡。讨论里也有一处类似的截断："Although our tests show consistent classification performance of the FIND model across diverse ancestral populations, we remain concerned"，后面没有宾语。这两处都出现在关键位置——一处是"为什么需要新方法"，一处是"跨人群泛化的担忧"——读者拿不到作者原本要说的那一句。

### 图表标题承担了大部分方法信息，但版本与参数缺失

`Fig. 1A` 的图注占了近三百字，把四类定义、DAF 阈值、颜色编码都写了进去；`Fig. 2D`、`Fig. 3A`、`Fig. 6C` 的图注同样冗长。这种写法本身不坏，问题在于它替代了正文的方法交代，而图注里又没有关键参数。举两处：`Fig. 2A` 只写"ten-fold cross-validation evaluation (micro score was calculated because of four-classification task)"，没有说这十折是如何划分的（按变异随机划分还是按基因组区间划分）；若是随机划分，同一 LD 块内的变异会同时出现在训练与验证集里，AUC 会被高估。`Fig. 3A` 写"446 random variants from each filtered data category"，没有给随机种子或抽样清单。TabNet 的超参数（层数、步数、注意力维度）在正文里也没有集中列出。

### 数据与代码的开放程度值得肯定

`## Data availability` 写得完整："The source code and config file, collected training and testing datasets, and analysis scripts supporting the results of this manuscript are available under the GNU General Public License (GPL) v3.0 at the following repositories: GitHub (https://github.com/mulinlab/FIND), as well as Zenodo (10.5281/zenodo.17359304). The FIND raw prediction scores, and corresponding PHRED-scaled scores can be rapidly queried via our public variant annotation portal (http://www.mulinlab.org/vportal) or downloaded from the public repository"。代码、配置、训练与测试数据、分析脚本、预测分数五位一体，还给了许可证与在线门户，这在同类变异打分工具里属于较完善的做法。`## Funding` 也给了具体编号（"32270717, 32470671 to M.J.L., 82422038 to D.D.H. and 32470719 to X.F.Y."及"2024YFC2707700"），`## Ethics approval` 写"Not applicable"（本研究不涉及人与动物），`## Competing interests` 写"The authors declare no competing interests."。这几项可以作为规范样本记录。

### 术语在同一篇里换着用

评估指标在文中出现四种写法："area under the receiver operating characteristic curve (AUROC)"、"AUROC and AUPR"、讨论里的"performance"、以及 `Fig. 6B` 图注里的"PHRED score distribution"。PHRED 本身也有两种表述："converted into Phred-like scores (PHRED scores)"与"Phred-like"，前者把它当作一个正式名称，后者说明它只是类比。四类标签的写法同样不统一：正文用"Fixed/Nearly fixed variants (F, blue), Intermediate/Trait-modulating variants (I, purple), Neutral variants (N, gray), and Deleterious variants (D, red)"，后文则混用"FIND_F"、"class F"、"F type"三种。对一篇工具论文，术语的稳定性直接影响读者能否准确引用某一类的分数。

### 训练集与测试集的划分没有独立成节

方法里有 `Construction of FIND training datasets` 与 `GWAS causal variant fine-mapping`，但没有一节专门讲"测试集如何与训练集分离"。正文提到"we systematically compiled four independent sample sets corresponding to the biological significance of the four categories in FIND, ensuring these samples had not been encountered in prior training processes"，这句话是关键的独立性声明，却只有一句，且没有给出去重的方法（是按变异 ID 去重、按位置去重、还是按 LD 块去重）。在变异打分任务里，位置相近的变异高度相关，只按 ID 去重不足以避免信息泄漏。这一条不解决，`Fig. 2A` 的 0.970 与 `Fig. 3A` 的排序都难以被独立复现。

### 讨论里的自我批评与摘要的口气不一致

讨论的局限段写得很实在：承认 FIND_D 评估的是"potential of deleteriousness"而非致病性；承认训练标签有"ambiguity and ascertainment errors, such as the inclusion of non-causal GWAS variants in the FIND_I category, functional alleles in FIND_N, and de novo neutral alleles in FIND_D"；承认 GWAS 数据"predominantly sourced from European ancestry studies"。这三条都是真问题。但摘要只写"We introduce the FIND model, which stratifies genetic variants into refined categories based on fitness spectrum and derived allele frequency. FIND demonstrates enhanced resolution ... delivering higher performance over existing genome-wide methods"，一句限定都没有。同一篇论文里，讨论比摘要诚实得多，这种不对称会让只读摘要的读者高估结论。

## 版本与同行评审状态

本文文本取自 PMC 正文 HTML，没有页码、没有期刊页眉页脚，也没有出版方的分栏与图版位置信息，因此无法从版式判断这是出版方定稿还是接收稿。文本中至少有两处句子被截断（`Background` 中"significantly constrains th"一句在此处中断，讨论中"we remain concerned"同样中断），说明这份 HTML 在转换时丢失了内容。正文没有 `Peer review` 小节，末尾只有 `## Authors' contributions`、`## Funding`、`## Data availability`、`## Declarations`（含伦理、发表同意与利益冲突）与 `## References`，期刊采用开放评审、单盲还是双盲，文本中没有任何交代。正文未见预印本、勘误、更正或版本更新声明。元数据没有 peer_reviewed 记录，也没有随文附出的评审报告，故评审意见是否公开、审稿人是否要求过校准分析或跨人群独立验证，均无法核实。

### 图注里的样本量写成了区间，读不出实际数

`Fig. 3E` 的图注写"Performance of the FIND model in three four-class test sets: AUROC and AUPR scores across ancestry-specific and admixed ancestry"，并列出"H represents variants derived from HAQER data, G represents significant variants from GWAS Catalog, T denotes variants filtered from the T2D full summary statistics"，但每一组的变异数只在正文分散出现（"1,435, 64,950, 17,983, and 94,764 such variants"对应 AFR、EUR、EAS 与多祖源），图注里一个都没有。读者要在三张图、四个祖源、七类数据来源之间自行拼出样本量矩阵。同一节的另一处写"we observed that FIND achieved slightly higher performance on the AFR ancestry dataset compared to the EUR and EAS datasets"，"slightly"没有量化，也没有给差异的检验。

DeepSeek
