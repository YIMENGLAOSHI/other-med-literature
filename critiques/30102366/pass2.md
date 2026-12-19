# 将疾病与基因型、表型及环境暴露相关联的计算资源（*Briefings in Bioinformatics*，2019）
证据基础：全文（*Briefings in Bioinformatics*，2019；DOI: 10.1093/bib/bby071，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 清单只收"有免费网址、有英文论文"的资源，受控访问的数据库被点名后消失

引言把 dbGaP 与 OMIM、ClinVar 并列为代表性数据库（"databases such as Online Mendelian Inheritance in Man (OMIM), ClinVar and dbGAP"），但 dbGaP 在 Table 1 的七个分组里没有出现，在 Table 2 的规模表里也没有出现。它恰恰是受控访问（需要数据使用申请与伦理审批）的代表，而这类资源对临床与研究用户的可用性影响最大。全文只有一处讨论访问条件，即 HGMD 的"the public version is freely available to users from academic institutions and non-profit organizations while the subscription version is available to all users under a commercial license provided by QIAGEN Inc."，其余几十个资源是否需要注册、是否有商用限制、是否限制 API 调用频率，一概未提。结果是这份清单隐含了一个筛选条件：能被免费打开、且有英文论文可引用的资源。对需要判断"我能不能用、能不能商用、能不能批量调用"的读者，这个隐含条件比任何规模数字都关键。

### 表中出现作者自己开发的资源，却以第三人称介绍，且全文无利益冲突声明

VarCards 在正文中的介绍方式是"To provide standardization of annotation and improve accessibility of genomic variants, Li et al. developed VarCards…"，Table 1 与 Table 2 都把它列入"Genomic variants"组并给出一亿一千万个 SNV 的规模，正文还把它归入"comprehensive resources of genomic variants"的正面叙述中。作者列表中有一位 Miaoxin Li，文中没有任何说明这两者是否为同一人，也没有出现利益冲突或竞争利益声明——全文只有 Funding 一段（2016YFC0901604、31771478）与作者简介，没有 "Competing interests" 或 "Conflict of interest" 字样。综述推荐资源时，作者自有工具的定位需要显式披露，否则读者无法判断推荐的中立性。同一篇里对 KGGSeq 的处理也值得对照：它只出现在 Table 3 的一行里，没有被单独讨论，也没有被推荐。

### 表 3 的"Regular update"栏其实是一份报废清单，结论却没有据此调整

Table 3 有一列叫"Regular update"，填的内容却是各工具的最后更新时间：ANNOVAR "Yes, annually since 2015"、KGGSeq "Yes, bugs fixed monthly"、VEST3 "Yes, quarterly"、DeepSEA "Yes, annually"，而 SIFT 是"Last update in Aug 2011"、LRT 是"Last update in Nov 2009"、IMHOTEP 是"Unknown"、PhenIX 是"-"。也就是说，这张表同时记录了"仍在维护"与"已停更"两类工具，其中 LRT 距本文发表已近十年。综述没有任何一段讨论资源停更的风险，也没有在推荐句里区分"活跃维护"与"仅存档"。对于一份旨在帮人选择工具的文章，这是最实际的一类信息：一个 2009 年后未再更新的预测器，其转录本注释与变异命名很可能已与当前的参考基因组脱节。文中对此只有一句泛泛的担忧（"there is no mechanism for rapid improvement of the content and annotation of genomic variants"），并未把它转化为任何具体判断。

### 面向临床医生的部分没有决策路径

文章开篇设定的问题是"researchers and clinicians are experiencing difficulties in choosing appropriate resources from hundreds of relevant databases and software tools"，落点是"we conclude with a discussion of current challenges and future opportunities"。中间的内容是按数据类型分组的逐条介绍，结尾给出一张"综合平台应有的框架"（Figure 2）与若干"需要更好的平台"的呼吁。也就是说，文章回答了"有哪些"，没有回答"我该用哪一个"。全文没有任何一处按使用场景组织的路径，例如"手上只有 VCF 与一组 HPO 词，该做什么"或"想查某个化学暴露与疾病的关联，该先查哪个库"。Table 1 的勾选矩阵最接近决策工具，但它的维度是"覆盖哪类数据"，不是"解决哪类问题"。对临床读者，后者的价值更大。

### 优先权与"全面"两类措辞都没有被检验

涉及 DIDA 的句子是"Gazzo et al. published the DIDA database as a Nucleic Acids Research breakthrough article in 2016 to offer the first-time detailed information on genes and associated genetic variants involved in digenic disorders"，转述了他人的"first-time"主张而未作任何核查，也没有说明"digenic"与既有的 oligogenic 数据库如何划界。本文对自身的定位则写在 Key Points 的第一条："The present study is a comprehensive review of available computational resources of human diseases"。在一篇没有检索策略、没有纳入标准的综述里，"comprehensive"是不可验证的自评。两处措辞的共同问题是把范围与优先权当成既定事实，而不是需要方法支撑的判断。

### 结论边界

可以支撑的说法：截至 2016–2018 年各资源官网或论文所报的规模，人类疾病相关的基因型—表型、非编码 RNA、基因组变异、群体频率、模式生物、环境暴露与药物七类公开资源各自的主要成员与基本功能；若干工具与平台的输入输出形式。不能支撑的说法：这份清单是"全面"的；某资源优于另一资源；某工具在他人的基准上"最准"这一结论可以外推到新的数据集；以及任何关于资源长期可用性的判断。

### 无法核实（需补充材料）

dbGaP 为何不进入任何一张表；VarCards 与作者 Miaoxin Li 的关系及是否存在需披露的利益；各资源当前（2019 年）的实际版本号与规模；Table 1 与 Table 2 成员差异的原因；CTD 与 MARRVEL 规模数字的口径；工具性能比较的基准数据；检索与筛选流程。正文与可见补充材料均未提供，本批判无法核实。

DeepSeek
