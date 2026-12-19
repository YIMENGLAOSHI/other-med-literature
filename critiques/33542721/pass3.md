# 血浆TNFSF13B和TNFSF14作为儿童重症腺病毒肺炎的炎性指标（*Frontiers in Immunology*，2020）
证据基础：全文（*Frontiers in Immunology*，2020；11:614781；DOI: 10.3389/fimmu.2020.614781）

## 第三遍：写作、报告规范与可复现性

### STROBE声明了但关键条目缺失

文中明确写"This study was conducted in accordance with the Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) guidelines"，但STROBE checklist的多个关键条目没有满足：①流程图（Figure 1）没有给出各步排除人数——566 evaluated到80 enrolled之间，混合感染排除了多少、结核排除了多少、严重共病排除了多少、免疫缺陷排除了多少、"meeting inclusion criteria"的具体判断者是谁、是否有独立复核，全部缺失。②参与者选择：没有说明是否连续入组、是否同期入组、入组时间范围（2017年12月–2018年12月）只出现在Methods节的第一句，但没有说明是否有时间截断（如排除了最初3个月的病例）。③变量测量：severe分类依据2011年IDSA/PPID指南，但作者只用了major criteria里的两条（invasive mechanical ventilation、fluid refractory shock）和minor criteria里的多条，没有说明"满足多少条major + 多少条minor"才算severe——Table 1的severe组有39例，但判定规则的精确阈值缺失。④偏倚处理：文中完全没有讨论选择偏倚、信息偏倚、混杂偏倚的可能来源。这些都是STROBE要求的核心内容。

### 流程图（Figure 1）只有框，没有数字

Figure 1的标题是"Inclusion criteria of the study cohort"，图中画了一个漏斗：566 evaluated → 80 enrolled → severe/non-severe/control，但漏斗中间没有任何数字，读者看不到566到80之间经过了哪些排除步骤、每一步排除了多少人。PDF抽取后Figure 1可能是个占位符或简化版——在正式发表的Frontiers期刊PDF里，Figure 1应该有清晰的数字标注，但本文的可访问版本里没有（至少PDF抽取后丢失了）。STROBE checklist要求流程图里每一步的数字都必须标注，这一点本文没有达标。

### 细胞因子数据的呈现方式存在误导性

Table 2用median(range)报告了37种细胞因子在plasma和BAL中的水平，以及control vs HAdV pneumonia的P值（非参数Mann-Whitney U检验，Bonferroni校正）。但这里有一个呈现方式的问题：Table 2的BAL fluid列和Plasma列是并排的，同一行上半部分是BAL、下半部分是Plasma，而P value列被放在最右侧，对应HAdV vs control的比较。但在PDF抽取文本里，这个表格的排版出现了严重混乱——同一细胞因子（如IFN-b）的control值、HAdV值、P值被排成了不同行，读者很难看清哪个P值对应哪个部位的哪个比较。Table 2的BAL fluid部分有37行细胞因子，Plasma部分也有37行，这意味着该表应有74行数据，而PDF抽取文本里某些行号的列对齐明显错误。

### Figure 2B的相关性分析样本量前后矛盾

正文说"the correlation between TNFSF13B, TNFSF14, sTNF-R1, and CRP in the plasma of children with HAdV pneumonia (n = 35)"——这里的n=35比80例入组病例少了一半多。这是为什么？是因为只有35例有CRP数据？还是因为BAL+plasma配对样本只有35例？Figure 2B的图注只标注了n=35，没有解释为什么是35而不是80。Table 1里CRP的severe组有数据（median 28.10）、non-severe组也有数据（median 0.78），理论上所有80例都应该有CRP。这个样本量缩减的原因完全没有解释。

### 细胞因子单位缩写的一致性

Table 2的底部注释a写"For all the cytokines tested, the unit is pg/ml"——但作者在文中讨论TNFSF13B cut-off值时写的是"11324 pg/ml"，在Figure 2A的lollipop图注里没有写单位，在Figure 4A/B的ROC图注里也没有写单位。不同部位的TNFSF13B水平量级差异很大（BAL里是ng/ml级还是pg/ml级？Table 2里BAL的TNFSF13B control median是4,555.35 pg/ml，而plasma的control TNFSF13B是2.02 pg/ml）——BAL里TNFSF13B是plasma的2000倍，如果单位都是pg/ml这完全不可能，除非是检测方法或稀释倍数不同。但正文没有说明BAL和plasma是否用了相同的检测稀释比、单位是否需要换算。

### 数据可得性声明形式正确但实质不足

Data availability写"The original contributions presented in the study are included in the article/supplementary materials; further inquiries can be directed to the corresponding authors"——形式上符合Frontiers的开放获取要求，但实质上：①没有任何补充材料链接可见，说明是否真的有补充材料随投稿提交；②没有提供原始数据仓库（如GEO、Zenodo）；③37种细胞因子的原始测量值、每个样本的临床数据、基因型数据都没有公开，第三方无法独立复算。对于Bio-Plex这种高通量检测，原始数据的可复现性对读者判断结果的可靠性至关重要。

### 伦理与知情同意的表述

Ethics statement写"Written informed consent was obtained from all the participants' guardians"——这在儿科研究里是标准做法，但作者没有说明是否做了"豁免书面同意"的申请（如回顾性研究）、是否做了数据匿名化处理、以及BAL支气管镜检查是否由专门的伦理委员会单独审批。Figure 1的严重程度分类里包含机械通气、PaO2/FiO2<250等——这些是临床事件，不是研究干预，所以理论上不需要研究伦理审批，但"从566例中选取80例入组"的过程是否经过伦理批准、是否有样本量计算依据，正文没有说明。

### 无法核实（需补充材料）

Figure 1流程图各步排除人数及排除原因的详细数据；TNFSF13B/14/CRP相关性分析只用n=35的具体原因；BAL与plasma检测的稀释倍数差异及单位换算规则；补充材料的实际内容（是否存在、有哪些数据）；Luminex检测的原始吸光度值及每个样本的个体细胞因子数据；severe分类的精确判定阈值及判定者；是否存在未发表的勘误或版本更新——正文及可见补充材料均未提供，本批判无法核实。

## 版本与同行评审状态

本文元数据中没有peer_reviewed记录。所据文本来自Frontiers出版的PDF版本（含期刊排版页眉页脚、DOI: 10.3389/fimmu.2020.614781、Article number: 614781、接收日期2020年12月3日、在线发表日期2021年1月19日）。期刊Frontiers in Immunology为开放获取期刊，采用"specialty chief editor + associated editors + multiple reviewers"的同行评审模式，PDF版本显示三位审稿人（Remo Castro Russo、Giacomina Brunetti、Silvia Ricci），但本文正文中没有声明是否经过多轮修改、是否有审稿意见与作者回复随文公布（Frontiers部分期刊会开放审稿流程）。PDF版本为最终出版稿，未见预印本或勘误记录。在线发表日期早于接收日期（1月19日在12月3日之前）可能是排版错误，无法从公开渠道核实接收时间与审稿周期。

DeepSeek
