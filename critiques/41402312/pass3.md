# 油酸—HOXB9—ODC1 轴促进代谢综合征相关子宫内膜癌（Nature Communications，2025）
证据基础：全文（Nature Communications，2025；DOI: 10.1038/s41467-025-67083-y）

## 第三遍：写作、报告规范与可复现性

### 稿件的骨架是齐的，但小节功能重叠
Results 的每个小标题都是一句结论（如"HOXB9 is required for OA-induced accumulation of ODC1 and EC progression"），正文再复述一遍标题，读到第三节时读者已经知道第八节的结局。这在 Nature 系列的生命科学稿里常见，不算错，代价是关键对照被埋在叙述里：Fig. 4a 的框选 rescue 组只在图注出现，正文没有解释为何挑这两组做互补，读者要自己从图注倒推实验逻辑。

### 语言上的两处越界
一是情绪词："Excitingly, we applied DFMO to patient-derived tumor cells"（Fig. 7 一节），实验报告里出现这类副词，会把可行性观察读成突破。二是术语混用：正文用 "MS"、"ECWMS"、"metabolic syndrome-related"，而 Methods 的入组标准实际上比 CDS 2013 更严（四项全满足），摘要却仍写 "patients with metabolic syndrome"。术语与操作定义之间的这层滑动，是读者判断外推范围时最容易踩空的地方。

### 报告规范：STROBE 与 ARRIVE 各有缺口
人体部分属回顾性观察，按 STROBE 应报告流程图、各阶段排除人数与原因、缺失数据处理。文中给了五个子队列的年份区间与总例数，但没有纳入排除流程图，也没有说明 156 例靶向验证队列与 62 例发现队列之间是否有重叠个体——这直接关系到两组结果是否独立。动物部分按 ARRIVE 应报告随机化、盲法、样本量依据、排除标准；文中给了饲养条件、人道终点（最大瘤径 2.0 cm）、"randomly selected"与"randomly divided"，但随机化的具体方法、实施者、病理判读是否盲法均未写，样本量依据只以"power analysis"一句带过。

### 统计报告的粒度不够复核
全文给出具体 P 值的地方约十余处（如 Fig. 6b 的 p < 0.05、TCGA 的 HR = 3.32、p = 0.008），其余大量比较以星号表示，未给效应量、未给置信区间、未给每组的独立样本数（多处写"same group sizes as (f)"）。对一篇以"多胺升高幅度"为核心证据的论文，缺少均值差的 CI 意味着读者无法判断 30 例对 32 例的血清差异有多稳。

### 数据与材料的可得性：一半到位
到位的一半：代谢组数据存入 MetaboLights，编号 MTBLS13106；论文附 Source Data；有 Nature Portfolio Reporting Summary 链接。不到位的一半：TCGA 生存分析未给队列筛选条件、表达分组切点与代码；SPR 传感图只给"corrected response curves"，未给原始 sensogram 与 KD 拟合；WB 未提供未裁剪原图；质粒与寡核苷酸写"可从商业公司购买或联系通讯作者"，即并非无条件可得。对以"新机制"为卖点的稿件，结合实验的关键质粒（Flag-HOXB9、HA-Ub 等）若能存 Addgene 会更可复现。

### 伦理、同意与利益冲突
三个批号齐全且分别对应人体（2022PHB372-001）、动物（2020PHE094）与 IACUC（BCJF0170），这在同类稿件里属规范。但 2012–2018 年的存档血清、2014–2020 年的石蜡组织属回顾性使用，文中只写"All patients provided written informed consent"，未说明是当初的前瞻性同意还是豁免后补；商业组织芯片（Zhuohao EMC1351）的来源伦理与供者同意没有交代。利益冲突声明为"no competing interests"，全文未见基金资助与致谢小节（可能为文本抽取缺失，需比对 PDF）。

### 图与补充材料的自洽
Fig. 1 的图注把多胺、丁二胺、精胺分别标注 t 检验与 Mann-Whitney，Fig. 1e 的分层例数与 Fig. 1d 的队列总例数不吻合（详见第一遍），这类分母问题在图注层面就会暴露。补充材料编号 Supplementary Fig. 1–11、Supplementary Table 1–12 连续，但与正文的引用顺序不完全对应，读者核对某张补充图时需反复翻页。

## 版本与同行评审状态
本文本取自 PubMed Central 的全文 HTML，对应 Nature Communications 的已发表版本（DOI: 10.1038/s41467-025-67083-y），非作者手稿。正文末尾载明"Nature Communications thanks the anonymous reviewer(s)…A peer review file is available"，说明该刊公开了评审文件，但评审轮次、审稿人身份与具体意见无法从本文本核实。是否为预印本先行发布、发表后有无更正（correction）或撤稿，本文本均无法核实。所引期刊分区与影响因子亦无法核实。

DeepSeek
