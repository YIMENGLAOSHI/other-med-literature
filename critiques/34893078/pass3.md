# 应用纳米孔测序快速鉴定呼吸机相关性肺炎相关病原体（*Respiratory Research*，2021）
证据基础：全文（*Respiratory Research*，2021;22:310；DOI: 10.1186/s12931-021-01909-3）

## 第三遍：写作、报告规范与可复现性

### 未声明任何报告规范，诊断准确性研究的条目缺项明显

这是一项诊断准确性/方法学比较研究，对应 STARD 2015；若按观察性研究处理，至少应对照 STROBE。全文没有出现任何一个清单名称，也没有随文清单。STARD 要求的几项关键内容恰好都缺：受试者流程图（Fig. 1 给了 105→89→83 的流程，但没有每例"测序失败/结果不可判读"的计数）、指标试验与参考标准的执行时序、判读者是否对参考标准设盲、以及无法判读结果的处理。摘要按 Background/Methods/Results/Conclusions 四段式写作，符合期刊要求，但摘要里没有任何一个 95% CI，而正文与 Table 4 都有区间——这是在摘要层面主动放弃了不确定性信息。

### 数据可得性在同一篇里有两条互斥的声明

Methods 的 "Data availability" 写 "All clinical samples metagenomic sequencing datum are available via China National Center for Bioinformation (www.cncb.ac.cn) under Project PRJCA006892"；文末 Declarations 的 "Availability of data and materials" 写 "The datasets used and/or analysed during the current study are available from the corresponding author on reasonable request"。一条说已存入公共库，一条说需向作者索取。两者不能同时为真，读者无法判断到底能拿到什么。此外没有分析代码、没有 Kraken2 数据库版本、没有流程脚本的存放说明；对一篇以"构建了适合临床科室的本地数据分析方法"为主要贡献的文章，流程的可移植性比数据本身更重要，而这一层完全没有交代。

### 摘要里的两个时间数字在正文找不到出处

摘要写 "the average sequence time decreased from 19.6 h to 3.62 h"。正文对应位置的说法是：未去宿主时 "no clear pathogen causing VAP was found after sequencing for 15–23 h"，去宿主后 "After sequencing for 2–5 h ... pathogen detection results consistent with the clinical culture results were obtained"。正文只给区间，摘要只给均值，且没有表格把每例的测序时长列出来，19.6 与 3.62 无法从正文复算。同样，摘要的 "Saponin depletion eﬀectively removed 11 of 12 human genomes" 与正文的 "11 of them showed signiﬁcant diﬀerences in the content of the host genome between the depleted group and the undepleted group" 不是同一件事：前者说"去除了"，后者说"差异显著"。Table 1 中 S15 的人源基因组 P 值为 0.097，按文中 P<0.05 的标准并不显著——即 12 例里有 1 例未达显著，摘要的"11 of 12"恰好用了一个模糊的动词把这个区别盖住。

### 表格自明性不足，部分行无法复算

Table 1 的列名在排版中被拆成 "Human depletion [△Ct (CT meanUndepleted−CT meanDepleted)]" 与 "Bacteria concentration change"，含义需要读者自行拼合；更要紧的是有多行只给 △Ct 与 P 值而没有原始 Ct（S03、S05、S08、S10、S12、S14 等），读者无法核对 △Ct 的算法。Table 2 分左右两块（Depleted 与 Undepleted）但列头只出现一次，行与值的对应关系需要靠位置推断。Table 3 与 Table 4 的列在 PDF 中发生错位，本批判据 Table 4 中位置明确、且可与正文"37.77%""89.15%"相互验算的数值引用，未据错位处的推断作结论。这一点应记在"可读性"账上而不是"数据"账上：版面问题可以在排版阶段解决，但表注若不写清"n 是多少、CI 怎么算、配对与否"，即使排版正确也无法自明。

### 术语在同一篇里两套写法

"CT" 与 "Ct" 混用（正文 "The results were analysed using CT values"，表格列头写 "Ct mean ± SD"）；"Homo genome" 与 "Homo sapiens" 混用（Fig. 5 图注与 Discussion 各用一套）；"metagenomic sequencing" 与 "metagenomic next-generation sequencing" 未统一；"VAP" 在摘要定义一次、在 Background 再定义一次。缩写表（Abbreviations）本身是齐全的，这一点做得规范；问题出在正文没有回头统一，尤其在表格列头这种最需要精确的位置。

### 伦理、知情与遗传资源：这一节是本文最规范的部分

两项伦理批号（Peking University Health Sciences 的 IRB00001052、北京大学第三医院的 M20200352）、人类遗传资源管理批件（[2021] GH3154）、以及 "All patients or families of unconscious patients were informed and agreed to participate in this experiment" 都在。不足之处是知情的形式未写明：是书面签署、口头同意，还是伦理委员会批准豁免签字？对一项采集气道分泌物并做全基因组测序的研究，这一点不是形式问题。资助写 "University of Michigan Health System-Peking University Health Science Center Joint Institute for Translational and Clinical Research"，无编号；两位作者来自 University of Michigan，属明确的国际合作，利益冲突声明为无，作者贡献按角色逐条列出（含 "NW had access to the study results and takes responsibility for the results"），这部分是加分项。

### 无法核实（需补充材料）

STARD 清单是否提交；每例测序时长与 19.6/3.62 的计算方式；PRJCA006892 中实际可获取的数据范围与"合理请求"的边界；Kraken2 数据库版本与阈值；每病原四格表；测序失败或不可判读的例数；知情同意的具体形式；资助项目编号——正文与可见表注均未提供，本批判无法核实。

## 版本与同行评审状态

元数据中没有 peer_reviewed 记录。所据文本为出版方 PDF：页眉为 "Wu et al. Respiratory Research (2021) 22:310"，页脚为 "https://doi.org/10.1186/s12931-021-01909-3"，每页标 "Page X of 14"，首页有 "Open Access"、CC BY 4.0 声明与通讯作者信息，末页给出 "Received: 8 June 2021 Accepted: 26 November 2021"，可确认为出版版本（version of record），不是接收稿。文末附有 BMC 的征稿广告页，属排版附带内容。期刊的同行评审类型（单盲、双盲或开放评审）在正文中没有交代；全文未见预印本编号、勘误或版本更新说明。接收与出版的时间差无法从文本判断，是否有过实质性修回亦无法核实。

DeepSeek
