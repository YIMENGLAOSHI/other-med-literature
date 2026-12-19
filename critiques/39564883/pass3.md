# 整合转录组分析揭示精神分裂症表征的新分子标志（*Advanced Science*，2025）
证据基础：全文（*Advanced Science*，2025；DOI: 10.1002/advs.202407628，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 摘要把 AUC 写成了特异度

`## Abstract` 的原句是 "The DREG-based SVM model demonstrated high performance (AUC 85% for SCZ characterization, 79% for specificity)"。回到 `## 2.4.` 与 Figure 7C，79% 是"区分 SCZ 与非 SCZ 精神障碍"的 AUC，不是特异度。特异度与 AUC 是两个不同量纲的概念：前者是某一截断下的真阴性率，后者是全阈值范围内的排序能力；把后者写成前者，读者会以为模型在 79% 的特异度上运行，而全文没有给出任何工作点的敏感度/特异度对。这类术语置换在机器学习论文里并非无伤大雅，它直接影响临床读者对"能不能用"的判断。同一摘要还把人群写作 "144 recruited subjects (59 SCZ patients, 6 non-SCZ psychiatric patients, 79 controls)"，而分节给的是 Dataset 1 的 43+59、Dataset 2 的 10+20、Dataset 3 的 6+6，三组相加才等于 144——摘要没有提示这一加总关系，读者无法从摘要判断 85% 的 AUC 到底建立在多少人身上。

### 关键方法被外置到补充材料

纳入与排除标准、样本处理细节、RFE 的参数、模型超参搜索空间，正文一律写 "Supplementary Methods (Supporting Information) providing detailed information and inclusion/exclusion criteria"。补充材料承载细节是常规做法，但当"谁被纳入、谁被排除"这类决定选择偏倚方向的条目也全部外置时，正文的 Methods 就无法自明。`## 5. Experimental Section` 只交代了三套数据的例数与来源医院，没有说明：对照是否经过结构化访谈排除精神障碍家族史、病例是否合并物质使用、样本是否配对年龄性别、有无重复采样者。这四项中的任何一项改变，都会改变 184 个基因的名单。期刊层面这属于可接受的形式，审稿层面这属于把可评价性让渡给了附件。

### 机器学习报告缺了半套必需项

本文既未声明遵循 TRIPOD、TRIPOD+AI 或 CLAIM 中的任何一份清单，正文也缺这些清单的核心条目：没有报告校准（Figure 7 只有 ROC）、没有报告任何性能指标的置信区间、没有报告类别不平衡的处理方式（Dataset 1 为 43 对 59，Dataset 2 为 10 对 20，Dataset 3 为 6 对 6，比例各异而流程相同）、没有报告缺失值与异常样本的处理、没有做决策曲线或净获益分析、没有说明特征选择是否在交叉验证的每一折内独立重做。最后一条尤其关键：如果 RFE 是在全训练集上一次性完成后才做十折交叉验证，交叉验证的准确率就会被特征选择的信息泄漏抬高，89.21% 这个数字即不可信。正文对此的表述是 "RFE with a SVM model was employed to identify characteristic DREGs"，未说明嵌套与否。

### 图注的不确定度定义前后不一

Figure 7A 图注写 "All values are presented as mean ± SEM of accuracy values obtained from 10-fold cross-validation"。十折交叉验证的十个准确率之间是相关的（训练集重叠九成），其标准误既不是独立重复的标准误，也不能用来构造对新样本的预测区间；把它画成误差棒，会让读者以为模型性能有一个窄的置信带。Figure 2O 的 RFE 曲线又写 "The shaded area depicts the 95% confidence interval"，同样是在折间变异上做区间。Figure 6 图注给 "means ± SEM (n = 8 per group)"，但同一图里既有人血、人脑数据（合并自 Dataset 1/2 与 CMC/LIBD/HBCC），又有小鼠数据，n=8 只对鼠成立，人数据的 n 未在同一处标注。三处图注各自定义不同，读者无法横向比较。

### 数据可得性的落点与可复算性

`## Data Availability Statement` 写 "The data that support the findings of this study are available on request from the corresponding author. The data are not publicly available due to privacy or ethical restrictions."。这一表述对受试者数据是合理的，但本文的结论并不只依赖受试者数据：PsychENCODE、GTEx、BrainSpan、HBT、Allen、PGC3 都是公开或受控访问资源，UKB 亦有申请号（"approved application No. 86920"）。真正缺的是三样可以公开而无隐私风险的东西：184 个 DREGs 的名单（Table S4 有，但需附件）、训练好的模型参数或至少完整的特征清单与超参、以及分析代码。没有这三样，89.21%、AUC 85%、AUC 79% 都无法被第三方复算；"on request"在实践中通常意味着不可得。

### 伦理批件的管辖与多中心结构不匹配

`## 5. Experimental Section` 写研究经 "the Medical Ethics Committee of Xi'an Jiaotong University Health Science Center (approval number: NO. 2017030)" 批准，动物实验经 "the Institutional Animal Care and Use Committee of Xi'an Jiaotong University (approval number: No. 2022680)" 批准。但样本来自 "Yingtan Mental Health Hospital"、"Shandong Mental Health Center" 与 "Qilu Hospital of Shandong University" 三家机构。跨省多中心研究由单一机构伦理委员会批准，在中国的实际惯例中存在，但正文没有交代各采样点是否备案、是否有本地伦理审查、知情同意由谁执行。同一段还两次写入赫尔辛基宣言（"followed ethical principles outlined in the 2002 Declaration of Helsinki" 与 "conducted in accordance with the ethical principles outlined in the 2002 Declaration of Helsinki"），属重复；而"2002 年版本"这一限定本身需要说明为何引用该修订版。

### 以未发表数据支撑关键论断

`## 2.2.3.` 在讨论 SYT11 时写 "another noteworthy gene linked to SCZ in our unpublished study, playing a role in mediating SCZ-like behaviors through dopamine overtransmission"，`## 3. Discussion` 再写 "our unpublished study suggests that abnormal SYT11 expression contributes to SCZ-related behaviors"。把一个未被同行评审、无法被读者核查的内部结果用于解释本研究的通路结论，属于论证链上的黑箱；SYT11 并未出现在 184 个 DREGs 的核心名单叙述里（`## 2.2.5.` 明确 19 个关键基因中 10 个既往已报道、9 个为新），它与本文结果的关系只在这一处被提及。若这条内部证据重要，应当随文提供；若不重要，不应在讨论中承担解释功能。

### 缩写、拼写与小节编号

正文有若干处术语未统一：Figure 5A 图注写 "GTEx" 而正文同一段写 "TGEx"；Figure 5A 图注的 "brain spinal cord (vervical c‐1)" 应为 cervical；Figure 6 图注写作 "DOTIL"，而正文与 `## 2.2.5.` 均为 DOT1L；`## 3. Discussion` 末句 "Give of our preliminary results, future studies, would be required" 应为 "Given"。小节结构上，`## 5. Experimental Section` 之下把统计内容拆成 "Statistical Analysis—Pre-Processing""Data Presentation""Sample size""Statistical Methods""Software" 五个同级小标题，其中 "Sample size" 一节只复述了各数据集例数而未给出任何样本量估算依据，标题与内容不符。此外全文大量结论以 "Table S1–S17""Figure S1–S2" 承载，正文对补充材料的交叉引用密度高于对主图的引用，使主文难以独立阅读。

### 无法核实（需补充材料）

RFE 与交叉验证是否嵌套（决定 89.21% 是否含信息泄漏）；四个内部测试集的组织归属与样本量；Dataset 3 中 6 例非 SCZ 的具体诊断构成；模型的工作点、校准曲线与阈值选择规则；184 个 DREGs 与既往报道清单的重叠；各采样点的本地伦理备案与知情同意执行主体；qRT-PCR 的内参与 ΔΔCt；分析代码与模型文件——正文与可见补充材料均未提供，本批判无法核实。

## 版本与同行评审状态

本文元数据中没有 peer_reviewed 记录，本批判所据文本是 PMC 正文 HTML（PMC11727269），不是出版方 PDF 排版版，因此没有页码、没有期刊页眉页脚，也无法从版式判断所见是出版方定稿还是接收稿。正文与致谢中未见预印本、勘误、更正或版本更新的说明，`## Conflict of Interest` 仅写 "The authors declare no conflict of interest"，未涉及评审历史。期刊的同行评审类型（开放评审、单盲或未声明）在正文中没有任何交代，无法核实。`## Acknowledgements` 列出多项国家与省级基金及 "Mentored Scientist Grant in Henry Ford Health"，并声明资助方未参与设计、分析与投稿决定，这一声明属常规表述，无法独立核实。

DeepSeek
