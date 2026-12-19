# 光疗对卒中后抑郁患者生物蝶呤、新蝶呤、色氨酸及行为学神经炎症反应的影响（*Scientific Reports*，2024）
证据基础：全文（*Scientific Reports*，2024；DOI: 10.1038/s41598-024-68799-5，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 一篇随机对照试验，没有 CONSORT 的任何要件

这是一项声称随机、双盲、平行对照的干预研究，四份文件里找不到 CONSORT 的任何一项核心要素：没有受试者流程图（筛查、随机、接受干预、完成随访各多少）、没有随机序列的产生与分配隐藏、没有盲法的实施细节、没有主要结局的预先指定、没有样本量计算、没有脱落与依从性报告、没有不良事件表、没有意向性分析。摘要写「There involved a total of 100 hospitalized patients」，`## General information` 写两组各 50 例，8 周干预期内零脱落、零剔除、零退出——在一个卒中后抑郁的住院队列里，这样的完整性本身需要一个解释，而文中没有。研究也没有在任何试验注册平台登记，正文与文末均无注册号，这对 2022 年完成的干预研究是硬性缺项。

### 表 3 缺单位、缺列、还有拼错的变量名

表 3 的列头是「GAPA | Glu | Asp」，其中 GAPA 应为 GABA；三个变量全部没有单位，读者不知道数值是 ng/mL、μmol/L 还是相对丰度。表 3 只有对照组与实验组两行数值，却有 T 值与 P 值各三列，与「before and after」的标题不符——没有治疗前那一列，前后比较无从核对。表 6 的单位同样存在问题：SOD 与 GPx 标为「U/g Hb」，这是溶血全血的常用单位，而 `## Analysis of oxidative stress level` 明写样本是血浆；CAT 用「U/mL」、MDA 用「μmol/L」，四个指标分属两套体系，却未在表注中说明换算。表 1 的表头「T value /χ² value」把两种检验统计量写在同一列，读者无法知道哪一行用的是 t、哪一行用的是 χ²，而这一列里的数值与计数本身也彼此不符（前述）。

### 图注只有标题，没有 n、误差与检验

图 1 至图 7 的图注一模一样地只写一句标题，例如「HAMD and BDI scores」「Detection of plasma inflammatory factors by ELISA」「Comparison of oxidative stress level」。没有一份图注说明每组例数、误差棒是 SD 还是 SEM、统计检验的名称与两两比较方式、显著性标记的含义。正文则把全部结论都写成「(P < 0.05)」或「(P < 0.01)」，把读者引向图与表，而图与表又不承担解释义务。这种分工的结果是：任何一位想复核数据的人都必须同时打开正文、表格与图，并且仍无法确定误差棒代表什么。

### 两份伦理声明、两种表述、没有一个批号

`## Medical ethical issues` 写「approved by the Hospital Ethics Committee of our hospital」，`## Ethics approval and consent to participate` 写「approved by the Ethics Committee of The First Hospital of Hebei Medical University」。同一项研究的两处伦理描述指向不同名称的委员会，且两处都没有给出批准号与批准日期。知情同意的表述也不一致：一处写「all patients provided written informed consent」，另一处写「patients and their guardians provided informed consent」，后者引入了监护人同意，却没有说明哪些患者需要监护人、依据是什么。对一项入组标准为「能够完成所需评估与干预」的研究，监护人同意的出现需要解释。

### 摘要与正文的干预时长不一致，局限段又重复了两遍

`## Abstract` 写「the experimental group received 30 min of phototherapy daily for 8 weeks」，而 `## Patient treatment plan` 写「The duration of each phototherapy session was 30 to 40 min」。同一个干预，摘要给固定 30 分钟，正文给 30 至 40 分钟的区间，读者无法确定哪个是方案规定、哪个是实际执行；结合同节「physician made adjustments ... according to individual needs」，实际剂量范围可能更宽。局限段落也有重复：`## Discussion` 先写「it is important to acknowledge the limitations of this study, such as the small sample size and short duration of the research」，紧接着下一段又写「The very small sample size of this study is one restriction that may affect the generalizability of the results」。同一个局限连写两遍，措辞还从 small 升级为 very small，而两次都没有说明样本量究竟限制了哪一类推断。摘要中另有数处单词粘连与非规范表述（如「All participantsvoluntarily participated」），与正文同类问题一致，提示全文未经一轮完整校对。

### 缩写表重复、正文粘连、术语自造

`## Abbreviations` 一节把每个缩写都写了两遍：Asp 后面「Aspartic acid」重复两次，BDI、BH2、BH4、GABA、Glu、HAMD、SF-36、Trp 全部如此，说明这一段是从两处复制拼接的。正文里存在多处单词粘连：「All participantsvoluntarily participated」「The levels of BH4 and Trp in experimental group」「the levelsof BH2」「the levels of SOD, GPx, and CAT in the experimental group」「enhancedantioxidant capacity」「withoutmoderate indoor lighting」「the treatment plan ... was determined aftera comprehensive evaluation」「the scoresby adding up」。这些不是排版软件的问题，而是从别的文档粘贴后未校对留下的痕迹。术语层面，「behavioral neuroinflammatory reaction」在文献中并非常用表述，本文既没有定义，也没有对应的测量。数据可得性写「available from the corresponding author on reasonable request」，没有存储库、没有数据集编号、没有分析代码；资助只列一项（河北省卫健委医学科学研究项目 20231055），这一点交代得清楚。

## 版本与同行评审状态

本文元数据中没有 peer_reviewed 字段，无法据此确认评审结论。所据文本是 PMC 正文 HTML，不是出版方 PDF 排版版，因此没有页码与期刊页眉页脚，也无法从版式判断文本属于出版方定稿还是接收稿；文本保留了 Springer Nature 的 Publisher's note 与「These authors contributed equally」脚注，可确认已进入正式出版流程。期刊采用何种评审形式（开放评审、单盲或未声明）在正文中没有交代。是否存在预印本、勘误或更正，正文与元数据均未提供，无法核实。

DeepSeek
