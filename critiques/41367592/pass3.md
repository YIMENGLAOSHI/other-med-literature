# 基于区域健康大数据与机器学习的卒中风险预测模型开发与验证（*International Journal of Nursing Sciences*，2025）
证据基础：全文（*International Journal of Nursing Sciences*，2025；DOI: 10.1016/j.ijnss.2025.10.011）

## 第三遍：写作、报告规范与可复现性

### 声称遵循 TRIPOD-AI，但清单里的核心条目缺了一半

Methods 开篇写"reported in accordance with TRIPOD-AI and STROBE"。对照 TRIPOD-AI 的条目逐项看，缺的恰是最容易被审稿人要求的部分：模型方程或预测公式（13 个变量的系数、树的深度与节点数、随机森林的树数与最大特征数）、AUC 的 95% 置信区间、校准斜率与截距、决策曲线分析、以及"模型如何处理类别不平衡"在最终模型中的具体实现。文中给出的 AUC 全是点估计（0.988、0.980、0.958 等），没有一处区间，读者无法判断 0.988 与 0.980 的差别是否稳定。

### 附录承担了正文的全部细节

正文反复写"Appendix A/B/C/D/E"：研究设计流程图在 A，病例筛选流程在 B，基线特征在 C，单因素结果在 D，特征重要性排序在 E。TABLE 1 与 Fig. 1、Fig. 2 只保留性能与校准。这种把方法学骨架整体外推的做法，使读者在不打开补充材料的情况下无法判断纳排是否合理、基线是否可比。尤其 Appendix C 的基线表——本文没有一个基线表在正文——是判断"两组是否可比"的唯一依据，却在附录里。

### 术语在"内部验证"与"外部验证"之间滑动

全文的 validation set 指随机 30% 的内部划分；Limitations 又说"subsequent studies will employ multi-regional data to iteratively optimize the model, strengthening its external validity"。两处并不矛盾，但标题与摘要里的"development and validation"容易被读成"已获外部验证"。建议明确写作"internal random-split validation"，并在摘要中一句话说明"无外部验证"。

### 生成式 AI 声明与实际使用不匹配

文末有一节"Declaration of generative AI and AI-assisted technologies in the manuscript preparation process"，内容却是"the authors utilized machine learning techniques in the field of artificial intelligence to develop a predictive model for stroke risk assessment"。该声明针对的是写作过程中的生成式 AI 使用，而作者填写的是研究本身的机器学习方法，两件事被混在一栏。此外，作者在同一段写"the authors thoroughly reviewed and edited the generated content"，措辞像是承认使用了生成式工具，但没有说明用在哪一步，读者无法判断。

### 数据与代码：数据受限可理解，代码缺失不可理解

Data availability 写数据来自 CHERRY，受许可限制不能公开，可向作者申请——这在区域健康大数据研究中是常见且可接受的处理。缺的是代码：R 4.2.2 与 Python 3.8.10 只给了版本号，没有给出随机种子、重采样的实现库（如 imblearn）、SMOTE 的近邻参数 k、以及五个模型的调用与参数文件。对一篇以"方法可复制"为核心的预测模型论文，代码缺失使"0.988"这个数字无法被任何人复算。

### 方法段内部有一处逻辑断裂

Data analysis 一节先写"we deliberately refrained from further multivariable analysis for variable selection, as our study primarily leveraged ML approaches"，理由是避免"premature information loss"；但紧接着的变量纳入又依赖单因素 P < 0.05 这一纯统计门槛。也就是说，作者拒绝了多变量筛选，却接受了单变量筛选，两者都会造成信息损失，而后者的假阳性率更高（25 次检验，未校正）。这段自辩读起来像是事后补写的合理性说明，而不是预设的分析计划。

### 伦理与利益冲突披露完整

研究经北京大学生物医学伦理委员会批准（IRB00001052-22108），文中声明无利益冲突，基金信息在 Funding 一节列出。伦理部分只给批号而未说明是否豁免知情同意——对回顾性电子病历研究，这是需要写明的关键一项（通常为豁免），建议补上。

## 版本与同行评审状态

所据文本为 PMC 全文 HTML，对应 *International Journal of Nursing Sciences* 的期刊版本，含 Objectives、Methods、Results、Conclusions、Introduction、Discussion、Data availability statement、Funding、References、Supplementary data 各节，并附"What is known?/What is new?"专栏（该刊的固定格式）。文本中没有 peer review 栏目、审稿人致谢或评审文件链接，因此评审轮次、审稿人身份与是否存在公开评审记录均无法核实；亦未见预印本声明、更正或撤稿记录，这些状态无法从本文本确认。文中所引 Appendix A–E 与 Supplementary data 的具体内容不在本批判可及的文本内。期刊分区与影响因子不在批判范围，无法核实。

DeepSeek
