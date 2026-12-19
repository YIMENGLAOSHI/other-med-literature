# 多组学驱动的精准医学（iMeta，2025）
证据基础：全文（iMeta，2025；DOI: 10.1002/imt2.70165）

## 第二遍：证据等级、因果措辞与结论边界

### 摘要里的一串动词是承诺，不是已发生的事实

摘要收尾写"MODPM enables finer molecular stratification, the identification of pathway-dominant disease states, improved response prediction, and dynamic treatment monitoring"。四个动作在这篇综述里都没有对应的前瞻队列、随机对照或头对头比较；支撑它们的是回溯性建模加若干机制研究。can enable 与 did improve 在英文里只差一个时态，在读者心里差一个证据层级，而摘要没有给这些动词配任何限定语。

### BAG3 那段证明的是人类遗传学，不是多组学整合

正文以"GWAS 发现 BAG3 罕见变异导致扩张型心肌病，进而催生基因治疗候选物 RP‐A701，并已获 FDA 批准进入临床研究"作为多组学价值的例证。三点需拆开：其一，这条链条的主干是罕见变异关联与功能验证，属单基因遗传学，多组学只承担辅助定位；其二，"获准进入临床研究"只意味着监管方允许给药，与疗效、剂量、适用人群无关，放在"精准医学成效"段落里会产生效果暗示；其三，罕见变异的外显率与人群归因风险未讨论，读者无从判断这条路径能覆盖多少病人。

### 75% 缺分母，也缺选择过程的说明

血液多组学那段称九个基因的突变"在超过 75% 的患者中被检出"，并以此支撑"多组学检测显著优于单组学"。缺两样：健康或良性疾病对照的检出比例；这九个基因是预先设定，还是从同一批数据里挑出来的。若是事后挑选，75% 几乎必然偏高，因为面板本身就是按检出率筛的。缺这两项，"优于单组学"只能读成作者对这组数据的解释。

### 监管叙事把机制解释写成了审批原因

后文两例值得单独讨论。everolimus 一段写多组学分析把少数应答者与 TSC1 突变联系起来，这些结果"partially contributed to the approval of everolimus for various cancers irrespective of TSC1 status"；teplizumab 一段写 III 期未达主要终点后，多组学显示免疫通路持续调节与 C 肽保留，"supported the eventual approval"。审批的依据是确证性试验的疗效与安全性数据，组学分析提供的是机制解释与再分层线索。把两者写成支撑关系，等于让读者以为监管决定建立在组学证据之上；而综述未给任何审评文件、适应症范围或时间线，这一因果链在本批判所及的文本中无从检验。

### 对冲写得很好，但只对冲领域，不对冲例子

值得肯定的是，作者对基础模型的总体判断相当克制："Their advantage over well-tuned baselines is nonetheless limited, and accuracy can decrease sharply on external cohorts that differ substantially from..."。这句话若跟在每一项具体研究的转述之后，全文证据等级会高一档。实际情况相反：领域层面的段落通篇设防，个案转述一律以"显著优于""更可靠""更准确"收束，两者之间没有过渡。读者得到的具体印象是"每个例子都赢了"，作者自己写下的警告被留在方法学讨论里。

### 把伦理立场写成方法学结论

正文有一句称多组学的分析能力"directly aligns with the 3Rs principle by replacing traditional large-scale studies with data-rich analyses on fewer animals"。这是价值判断，却用了因果动词。要成为结论，至少需要同一类课题在引入多组学前后动物使用数量的对比；文中没有这类数据。

### AIVC 在正文是愿景，在摘要成了能力

正文对 AI 虚拟细胞的定位很清楚："remains an aspirational framework rather than a mature clinical tool"，并列出四项制约（多组学覆盖不全、配对扰动数据稀缺、时空分辨率不一致、算力成本）。摘要却仍把"perturbation-oriented prediction"与"cross-modal representation learning"并列为现有功能。同一篇文章对同一件事用两种时态，只读摘要的引用者会把路线图当工具箱。

### 与既有文献的关系：只呈现同向证据

关于基础模型相对传统机器学习的增益，本文表述与领域内独立复现的方向大体一致（分布漂移时更稳，但对调好的基线优势有限），这一点可信。问题在于全篇没有一项负面复现、失败案例或前瞻验证落空的报告。一篇覆盖药物开发全链条的综述，若连一个"多组学分层未能在 III 期改善入组效率"的反例都不提，读者对失败率的估计会系统性偏低。

### 本遍无法核实（结论层面）

各具体研究的效果量、置信区间与检验阈值；"significantly"所指的统计程序；外部验证队列的构成；everolimus 与 teplizumab 两处审批表述所依据的审评文件与时间线；上述均无法核实。

DeepSeek
