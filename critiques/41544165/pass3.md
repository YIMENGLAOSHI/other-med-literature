# 巴豆酸经 ACSS2 介导的 EZH2-K348 巴豆酰化抑制乳腺癌转移并提升免疫治疗反应（*Science Advances*，2025）
证据基础：全文（*Science Advances*，2025；DOI: 10.1126/sciadv.aea9892）

## 第三遍：写作、报告规范与可复现性

### 全篇没有一句数据可得性声明

RNA-seq、H3K27me3 CUT&Tag、粪便宏基因组三类数据都在文中承担关键论证（Fig. 3E、3F，Fig. 5K，Fig. 8I–8L），但正文与 Methods 都没有 GEO/SRA/ENA 登录号，也没有"数据可向通讯作者索取"的常规表述；参考文献栏之前的 Supplementary Materials 只列出标题与参考文献，没有补充图表清单。*Science Advances* 对原始测序数据有明确存放要求，此处缺失使第三方无法复核差异基因列表、峰值调用与物种注释，而这三项恰恰是全文推断链最依赖的部分。

### 组织芯片的来源与判读规则都没有落地

人乳腺组织多重免疫荧光（Fig. 3J–3M）用的是商业组织芯片：Methods 写明购自"National Human Genetic Resources Sharing Service Platform 2005DKA21300（上海芯超）"，许可号 SHYJS-CP-1807002，肿瘤 22 例、癌旁 40 例。伦理链条因此落在供方许可而非本院批件上，这一点可以接受，但需要交代的临床信息全部缺失：肿瘤的分子分型、分期、治疗史、癌旁与肿瘤是否来自同一患者、22 与 40 的配对关系。图注只写"n = 22"与"n = 40"，而正文用二者做 EZH2/H3K27me3 与 ACSS2 的负相关（fig. S3C–S3F），若 40 例癌旁并非 22 例患者的配对组织，相关性分析的自相关结构就写错了。

### 一个单位错到两个数量级

Methods 的 Reagents 段写 crotonyl-CoA"60 μg/kg, once every 2 days"（灌胃），而 Fig. 6P 的图注写"Cr-CoA (60 μg/mg) by gavage"。μg/kg 与 μg/mg 相差三个数量级，且以体重计的灌胃剂量不可能用 μg/mg 表达。这是全篇最容易被读者照抄进方法学的一段，错误必须更正。同类问题还有 Fig. 5 的"KR, Lys (K) mutated to Arg (R)"缩写说明放在图注末尾，而正文首次出现 K348R 时未解释。

### 统计报告只有阈值，没有不确定度

全文的显著性一律以 *、**、***、**** 呈现，例外极少；没有给出任何一个 95% 置信区间、效应量或精确 P 值（Fig. 1A 的代谢物筛选与 Fig. 3F 的 2.22×10−16 除外）。Methods 只写"means ± SD 或 means ± SEM"，未说明选择规则，因此同一张图里不同面板的误差棒含义可能不同。动物实验的 n 在图注中多数给出（n = 5、8、10），但免疫印迹的"three independent experiments"与流式的细胞数没有对应说明；抗体、批次与成像参数也未逐项列出。

### 自制定量抗体的验证只到"能用"

EZH2-K348cr 的兔多克隆抗体是本文自制的（正文称"we developed a rabbit polyclonal antibody specifically recognizing crotonylated EZH2 at K348 (fig. S5L)"），验证方式是 K348R 突变后信号消失。这一条能排除"识别总 EZH2"，但不能排除识别其他巴豆酰化蛋白或批间差异；多克隆抗体尤其需要给出批号、dot blot 与竞争肽实验。全篇的巴豆酰化定量都压在这支抗体上，验证强度与结论权重不匹配。

### 动物实验的报告项缺口

ARRIVE 要求的样本量依据、随机化实施者、盲法、排除标准、安乐死与福利终点、以及"每组 n 的计算"均未系统报告；仅见"the tumor-forming mice were divided evenly into different groups based on the size of the tumors"这一句关于区组的说明。伦理信息是清楚的：小鼠实验经北京大学医学部伦理委员会批准（BCJB0071），并声明遵循赫尔辛基宣言——但把人体研究宣言用于动物实验的表述本身是模板残留，宜改为 ARRIVE 或机构动物福利指南。

## 版本与同行评审状态

所据文本为 PMC 全文 HTML，对应 *Science Advances* 的期刊版本，正文含 INTRODUCTION、RESULTS、DISCUSSION、MATERIALS AND METHODS、Statistical analysis、Supplementary Materials、REFERENCES 各节。文本中没有 peer review 栏目，也没有致谢审稿人的段落，因此该刊是否公开评审文件、评审轮次与审稿人身份均无法核实；文中亦未见预印本声明、更正（Correction/Erratum）或撤稿记录，这些状态无法从本文本确认。Supplementary Materials 一节在本文本中只保留了标题与参考文献列表，补充图（fig. S1–S8）的图注未随正文出现，因此凡依赖补充图的结论（如 TRAF6 过表达、CUT&Tag 峰值统计）本批判只能依据正文转述，细节无法核实。期刊分区与影响因子不在批判范围，无法核实。

DeepSeek
