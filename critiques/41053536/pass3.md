# TPRA1 作为溶瘤病毒 M1 的新型受体与疗效预测生物标志物（*Advanced Science*，2025）
证据基础：全文（*Advanced Science*，2025；DOI: 10.1002/advs.202510597，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 亲和力的单位在一段之内出现了三种写法

正文写 "TPRA1‐ECD‐Fc displayed an affinity of ≈91 nm"，Figure 3B 的图注写蛋白浓度为 "(8 µm)"，方法里同一批实验又写作 "8, 4, 2, 1, and 0.5 µm"。按上下文，前者应为 91 nM（纳摩尔），后者应为 8 µM（微摩尔），但字面上 "nm" 与 "µm" 只差一个字母，读者若按字面理解，亲和力会被读成千倍之差。对一篇以"直接结合"为核心证据的论文，这个量级的单位错误足以让读者对结论的强度产生误判，必须在勘误层面更正。

### 图注把检验方法写成"二选一"，没有一个比较被指认

Figure 1 的图注只写 "P values were determined by Student's t‐test or one‐way ANOVA"，没有说明哪几个比较用 t 检验、哪几个用方差分析；Figure 5 的图注写 "Student's t‐test, one‐way ANOVA, or log‐rank test"，同样没有把检验与具体的星号对应起来。读者看到 Figure 5A 里的一排星号，无法知道它是两组比较还是多组比较、有没有做多重校正。相比之下，Figure 1B 标了六个候选基因的过表达比较，这种多组设计若用 t 检验逐对比较，I 类错误会随比较数上升，而图注没有给出任何校正说明。

### 百分比与分母对不上，需要给出分子

Figure 6F 报告 TPRA1 在肺腺癌 76%、膀胱尿路上皮癌 55%、前列腺腺癌 53% 的病例中高于配对正常组织，图注给的分母是肺 n = 68、膀胱 n = 29、前列腺 n = 45。按这三个分母计算，76% 对应约 51.7 例、55% 对应约 16.0 例、53% 对应约 23.9 例，都不是整数。这提示实际分母可能是"可配对病例数"而非 TMA 总例数，或百分比取自另一批样本。正文与图注都没有给出分子与分母的准确组合，读者无法核对这些数字，而这三个百分比正是"TPRA1 在肿瘤中高表达"这一临床论证的全部量化基础。

### 三处排版级错误，加上一个术语混用

正文在讲 RAB8A 时写 "key regulators of intracellular membrane traffickingt"，多出一个字母；"Statistical Analysis" 一节写 "Peason correlation coefficient"，作者姓氏拼错；"Mouse Experiments" 一节出现 "5 × 106control or ΔTPRA1 PC‐9 cells"，数字与单词之间没有空格、上标丢失，按字面读是 5 乘 106 个细胞。Figure 6C 的图注写 "R2: Pearson's coefficient of determination"，把皮尔逊相关系数 r 与决定系数 R² 并列成一个概念；两者相差一个平方，且在相关系数语境下应报告 r 与 P，而不是 R²。这类错误不影响科学判断，但集中出现在统计与剂量两处最需要精确的地方。

### 作者贡献、资助与致谢整体缺席

全文的结构是：Results、Discussion、Conclusion、Experimental Section、Conflict of Interest、Supporting information、Data Availability Statement——没有 Author Contributions，没有 Funding，没有 Acknowledgements。这意味着读者无从知道谁设计并执行了筛选、谁完成了动物实验、经费来自哪里、资助方是否参与分析与投稿决定。对一项使用 30848 条 sgRNA 文库、多个基因编辑细胞系、12 个同种移植模型与三个 TMA 的研究，资助与分工信息的缺失不是格式问题，而是责任归属的空白。

### 利益冲突声明与材料来源之间存在张力

`Conflict of Interest` 仅一句 "The authors declare no conflict of interest"。但 "Cells and Viruses" 一节写明 OVM 由广州 Virotech Pharmaceutical Technology 提供，"Tissue Microarray" 一节写明 TPRA1 抗体 "custom‐developed by Abcam and generously provided by Guangzhou Virotech Pharmaceutical Technology Co., Ltd."，而 OVM 的临床开发（NCT06368921、NCT06046742）与该公司直接相关。材料提供方同时是所评价疗法的开发方，这至少在披露层面应说明角色（是否参与设计、是否审阅稿件），而本文一字未提。对一篇主张"TPRA1 可作为病人筛选标志物"的论文，这一层关系的透明度直接影响读者对结论的信任。

### 伦理与数据可得性：一半很完整，一半很空

伦理一侧做得比多数同类论文细：动物实验给出 IACUC 批号 2024001778；离体病人组织写明 "obtained from patients with informed consent during tumor resection"，伦理批号 2024042；三份 TMA 分别给出 SHYJS‐CP‐1604004、SHYJS‐CP‐1610001、SHYJS‐CP‐1907005。缺口在另一侧：离体样本来自哪家医院、共几例、纳排标准是什么，正文都没有；TMA 的伦理批号来自商业公司（Shanghai Outdo Biotech），与作者单位伦理委员会的关系未说明。数据可得性只有 "available from the corresponding author upon reasonable request" 一句，而本文最该公开的恰恰是筛选的 sgRNA 计数表——没有它，任何人都无法复核那六个候选是怎么被挑出来的。

## 版本与同行评审状态

本文元数据没有 peer_reviewed 记录；所据文本为 PMC 正文 HTML，无页码、无期刊页眉页脚，无法据版式判断所见是出版方定稿还是接收稿。正文没有 "Peer review" 一类小节，也没有开放评审、单盲或评审历史的任何交代，期刊的评审类型无法核实。全文未见预印本、勘误、更正或版本更新的说明；`Conflict of Interest` 一句否认利益冲突，与 OVM 及抗体由同一家公司提供的材料来源形成对照，但正文未提供可据以判断的进一步信息。资助、作者贡献与致谢三个小节整体缺失，使版本与责任归属的回溯都少了一条线索。

DeepSeek
