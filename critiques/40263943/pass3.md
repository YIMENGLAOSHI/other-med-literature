# 多病共存模式与躯体衰弱、认知损害发生顺序的关联：前瞻性队列研究（*Age and Ageing*，2025）
证据基础：全文（*Age and Ageing*，2025；DOI: 10.1093/ageing/afaf101）

## 第三遍：写作、报告规范与可复现性

### 声明遵循 STROBE，但有四项核心条目没有落到位

Methods 写 "This study followed the STROBE reporting guideline"。逐条核对：受试者流程（Fig. 1，有）、纳入排除（有）、缺失数据处理（有，"<1% 且符合 MCAR，不插补"）、敏感性分析（有，四项）、资助与利益冲突（有）。缺的四项是：样本量依据（为何是 7,522 人，未讨论效能）、失访原因的说明（只说"更年轻更健康"，未给失访者的基线对照表，Table S1 只对照了被排除者）、竞争风险模型的假设检验（未检验子分布风险的 proportionality）、以及研究规模与注册信息（NHATS 本身不是本分析的注册研究，但二次分析通常应说明分析计划是否预先设定）。

### LCA 的报告不完整

潜在类别分析的可核查性依赖三组数字：各模型的拟合指标（BIC、aBIC、cAIC、LMRA）、分类质量（entropy、平均后验概率）、以及类别指标的条件概率。文中对第一组只写"four-class model yielded the relatively optimal fit"并把细节放进 Fig. S1，第二组完全没有报告，第三组只以 Table S5 的"类别内患病率与总体患病率比较"代替。没有 entropy，读者无法判断 891 人的"精神/多系统"类是否只是把一群异质的"其他"病人强行归并；而后文所有 SHR 都建立在这个归类上。

### 表格与图注的呈现顺序

Table 2 的脚注（a–e）承担了全部模型定义：三个结局各自的竞争事件、Model 1 未调整、Model 2 调整六项协变量。这是规范的写法，值得肯定。但也带来一个问题：脚注里的 "aFrailty-first competing risks: CI-first, frailty-CI co-occurrence, death" 与正文对竞争风险的解释（"accounting for frailty-and-Cl-free death as competing risks"）并不完全一致——正文只说死亡是竞争事件，脚注说另两种顺序也是竞争事件。两种说法在方法上都成立，但读者会困惑于"到底谁是谁的竞争事件"。同一段里 "frailty-and-Cl-free death" 的 "Cl" 是 "CI"（cognitive impairment）的排版形变，全文多处出现 "Cl"，属抽取/排版问题，但会影响检索与引用。

### 数据可得性与代码

Data Availability 写 "The data relevant to this study are available from NHATS (https://www.nhats.org/)"。这是可接受的最低标准：NHATS 是需要注册申请的公开数据。缺的是分析代码与派生变量定义——多病共存 12 个变量的具体编码、PHQ-2/GAD-2 的切点、握力与步速的百分位算法、LCA 的起始值与随机种子、Fine-Gray 的实现（cmprsk 还是 Stata stcrreg）。文中只写 "Data analyses were performed R 4.3.1 and StataSE 16.0"，没有包名与版本。对一篇结论依赖多步派生变量的二次分析，这些信息决定了能否复算 7,522 与 5,545 这两个数字。

### 伦理审批缺位

全文没有伦理审批与知情同意的声明。NHATS 由 Johns Hopkins 相关 IRB 监督、访谈前取得口头知情同意，这是公开可查的背景，但论文本身应当写明"本研究使用去标识的公开数据，原队列已获伦理批准与知情同意，本分析经某机构豁免"。Age and Ageing 通常要求这一句；缺失时读者无法判断作者所在机构是否对二次分析做过审查。

### 语言与措辞

若干处措辞值得商榷。"Clinician should be aware of multimorbidity clusters" 用单数 clinician，且把"知晓模式"直接等同于"能提供更有效的预防策略"，中间的干预有效性没有证据。"To our best knowledge, this was the first longitudinal study to investigate..." 这类首创声明，在没有系统检索的情况下宜改为"据我们所知，此前未见……"。"The associations were attenuated but still significant in the adjusted model" 只给方向不给数值，读者需自行到 Table 2 找 Model 2 的估计。Key Points 三条与摘要高度重复，可考虑改为方法学要点（如竞争风险、顺序拆分），信息量更大。

## 版本与同行评审状态

本文本取自 PMC 收录的 *Age and Ageing* 全文 HTML（2025；DOI: 10.1093/ageing/afaf101），为 Oxford University Press 排版版本，含结构化摘要、Key Points、Introduction、Methods（Study design and participants/Statistical analysis）、Results、Discussion（含 Limitations）、Conclusions、Supplementary Material、Declaration of Conflicts of Interest、Declaration of Sources of Funding 与 Data Availability。文本内没有随文公开的评审历史、轮次、审稿人意见或作者回复；OUP 一般不公开评审记录，故评审轮次与审稿人身份无法核实。是否先发预印本、是否存在更正（Correction）或撤稿，文本内均无记录，无法核实。可确认的是：文章为 2025 年发表，补充材料以 Table S1–S9 与 Fig. S1 形式被正文引用，但清单未随文本提供。期刊分区与影响因子本批判不作判断。

DeepSeek
