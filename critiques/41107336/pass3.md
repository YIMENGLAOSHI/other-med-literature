# 胃液拉曼光谱结合机器学习用于胃癌与幽门螺杆菌的早期检测（*Scientific Reports*，2025）
证据基础：全文（*Scientific Reports*，2025；DOI: 10.1038/s41598-025-20270-9）

## 第三遍：报告规范与可复现性

### 诊断准确性研究该有的条目缺了几项

本文实质是一项诊断准确性研究，却没有声明遵循 STARD。对照该规范的最低要求，缺的是：受试者流程图（文中只在文字里给了 133→131 的数字，没有图）、待测与参考标准之间的时间间隔说明、参考标准判读是否对索引试验设盲、不可判读结果的处理规则（2 例因强荧光被排除这点写了，值得肯定）、以及样本量依据。病理判读的医师人数与意见分歧的裁决方式也没有交代。这些不是格式问题：DYS 与 EGC 的病理边界本身存在观察者间差异，若判读不设盲、无双人复核，参考标准的不确定度就无法估计。

### 预测模型部分没有按 TRIPOD 报告

本文训练了 12 个模型并做了堆叠，属于预测模型研究，但缺少 TRIPOD 的核心条目：模型的具体结构（MLP 的层数、激活函数、正则化；GRU 的单元数与序列长度）、变量选择过程（用了哪些峰或全谱）、乐观度校正（optimism correction）、校准（calibration）与决策曲线。补充表 S3、S4、S5 列了超参数与各模型结果，但正文没有说明堆叠的元学习器是什么、"majority vote" 是对四个模型的类别投票还是对概率投票。以"辅助诊断"为目标的模型，校准比 AUC 更重要：一个 AUC 0.95 但校准差的模型，在低患病率人群里会给出大量假阳性。

### 数据与代码都不可得

Data availability 只有一句："The data that support the findings of this study are available from the corresponding author upon reasonable request."。3887 条光谱的原始文件、预处理后的矩阵、分组标签、训练/测试划分记录、以及 12 个模型的代码，全部没有公开。对机器学习研究，这几乎等于不可复现：即便拿到光谱，也无法复原划分与调参过程。补充材料给的是超参数表，不是可执行流程。至少应把光谱与划分脚本存到公共库（如 Figshare/Zenodo），并在正文给出 DOI。

### 队列数字与摘要口径

Methods 先写 133 例分为 EGC 35、DYS 31、IM 28、CSG 39，HP 阳性 27、阴性 106；随后写最终队列 131 例（排除 2 例荧光过强），分组变为 CSG 38、IM 28、DYS 30、EGC 35，HP 阳性 27、阴性 104。两段的差值（CSG −1、DYS −1、HP 阴性 −2）与"排除 2 例"自洽，逻辑上没有问题；但摘要只写 "133 patients... were involved"，没有提最终分析的是 131 例，读者若只看摘要会对分母产生误解。表格与摘要之间还有一处更实质的不一致：摘要的 "96% sensitivity" 在 Table 2 里对应的是准确率，分类型的敏感度是 89% 与 98%。

### 文字层面的疏漏

结果段有两处明显的排版错误："To demonstrated whether the gastric juice Raman spectroscopy could be used to screen the intraepithelialneoplasia"（intraepithelial 与 neoplasia 之间缺空格），以及 "Taken togetherthe gastric juice Raman spectroscopy..."（缺空格）。缩写表把 HP 列了两次。这些不影响数据，但在一个以方法学严谨为卖点的稿子里，会让读者对细节核查打折扣。

### 伦理、知情与资助

伦理披露是本文最完整的一块：研究经北京大学第三医院伦理委员会批准（No. IRB00006761-M2017414），所有参与者签署书面知情同意，声明遵循赫尔辛基宣言，并在 Declarations 中单列 "Ethics approval and consent to participate" 与 "Consent for publication"。资助来自中国健康与医疗发展基金会合作项目（正文写明资助对象为 WF 与 SD）。Competing interests 声明无。这几项没有可挑剔之处。

## 版本与同行评审状态

所据文本为 PMC 全文 HTML 形态，对应 Scientific Reports 的期刊版本，含 Abstract、Introduction、Methods、Results、Discussion、Conclusion、Abbreviations、Declarations、References 各节。文本不含投稿与接收日期，也不含公开的评审意见、作者回复或 "Peer Review History" 链接，外审轮次与审稿人身份无法核实。期刊是否对本文发布评审文件、是否存在预印本版本、发表后有无更正或撤稿，均无法从本文本判断。可以确认的只有：伦理批号、知情同意、资助与利益冲突四项披露完整。

DeepSeek
