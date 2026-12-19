# PINA 3.0：癌症相互作用组的挖掘平台（*Nucleic Acids Research*，2021）
证据基础：全文（*Nucleic Acids Research*，2021；DOI: 10.1093/nar/gkaa1075）

## 第三遍：写作、报告规范与可复现性

### 可得性声明只有一个网址

能读到的可得性信息是摘要末尾一句 "PINA is freely available at https://omics.bjcancer.org/pina/"，以及 Discussion 里 "the cancer datasets integrated in PINA will be updated quarterly"。就数据库论文的标准而言，这五点都缺：其一，没有批量下载入口的说明，用户能否取走整合后的边表与注释表不得而知；其二，没有 API 或程序化接口的文档引用；其三，没有数据与代码的许可证；其四，没有归档快照（例如存入公共仓库并附 DOI），所有内容只存在于一台服务器上；其五，没有版本号命名规则，"quarterly 更新"意味着读者在 2021 年跑出的结果，到 2022 年无法重放，也无法确认差异来自新数据还是新规则。数据库论文的"可复现"不是"网站能打开"，而是"某一版的结果能被重新生成"，本文在前一层合格，在后一层不合格。

### 基金与利益冲突节在抽取文本中缺位

文本在 ACKNOWLEDGEMENTS 处结束，该节只感谢 Man Wang、Yanru Hai 对网站教程的意见与 Huan Yu 对示意图的建议。全文没有 Funding 节，也没有 Conflict of interest 或 Data availability 节。按这类期刊的通行要求，资助与利益冲突声明属必填项；两者缺失，读者无法判断该平台的长期维护是否有资助支撑（这与 "updated quarterly" 的承诺直接相关），也无法判断作者与所整合的商业数据库之间是否存在关系。

### 图注很长，却没有一个统计量

Figure 2 与 Figure 3 的图注逐块解释了面板内容、配色含义与交互行为，信息密度不低，但缺最要紧的几项：Figure 3F 的 KM 曲线没有标每组人数、中位随访时间、风险比与置信区间；Figure 3B 的节点着色没有说明显著性阈值在图内如何呈现；在只有 8 个癌种有蛋白数据的情况下，Figure 3D 的热图没有标出哪些格子是空白、哪些是样本过少不可算。图注的功能是让读者不看正文也能读懂图，本文的图注做到了"读懂在画什么"，没做到"读懂数据有多可靠"。

### 界面标签与正文名称不一致，术语有拼写错

正文写 "Tumor type-expression specificity"，界面标签在 Figure 2 的图注里写成 "Tumor type specify"，在 Figure 3C 的相关描述里又写成 "Tumor type Specificity"。同一功能三种写法，其中一种在语法上不成立。另有一处术语错：正文描述网络布局为 "a force-direct layout by default"，标准说法是 force-directed（力导向）。这类不一致在工具类论文里不只是文字问题——用户按图注去找界面上的标签，找不到就会怀疑版本不对。

### 七物种库与"human interactome"的关系没有交代

Methods 明确说合并后的非冗余库覆盖七个模式生物：Homo sapiens、Mus musculus、Rattus norvegicus、Drosophila melanogaster、Caenorhabditis elegans、Saccharomyces cerevisiae、Arabidopsis thaliana。摘要与结果却只讲 "the unified human interactome"。非人部分的边界（是原样保留供跨物种查询，还是经同源映射并入人网络）从未说明；若经同源映射，映射规则与一对多处理同样没有交代。这一处含糊直接影响用户对网络边的解释：一条边到底是人蛋白之间的实测互作，还是由小鼠同源基因推断而来，界面与正文都没有给出区分标记。

### 数字在 Methods 与 Results 之间无法对接

Results 第一段抛出 9870 与 936 两个样本量，但 Methods 的 "Integrated cancer datasets" 一节只写了数据来源与归一化方式，没有写这两个数是怎么数出来的：CPTAC version 20200511 包含哪些 study、去重与配对正常样本如何处置、质控后剔除多少例，均未说明。TCGA 侧同样如此，"Only primary tumors were included" 是一句排除规则，但没有给排除前后的例数。结果是读者能抄到 9870 与 936，却无法验证它们，也无法在更新后判断差异来源。

### 无法核实（需补充材料）

批量下载与 API 的具体形态；数据与代码的许可证；是否有归档快照；版本号命名规则；基金与利益冲突声明；Figure 3F 的每组人数、随访时间、HR 与 CI；非人蛋白组在最终网络中的处置方式；9870 与 936 两个数的构成——均无法从现有文本核实。

## 版本与同行评审状态

本文在元数据中没有 peer_reviewed 记录，本批判不据此推定其已通过同行评审。所据文本为 PMC/Europe PMC 形态的 JATS 全文抽取件，含摘要、正文、图注与致谢，但止于 ACKNOWLEDGEMENTS，缺基金、利益冲突与数据可得性三节，因此无法判断所据是出版方排版版本还是接收稿。期刊的同行评审类型在正文中没有交代；NAR 是否对数据库类稿件采用不同的评审流程（例如要求可访问性核查），文本亦未提及。是否存在预印本、勘误或版本更新，文本中没有相应标记，无法核实。

DeepSeek
