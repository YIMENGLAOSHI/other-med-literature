# TRIM28 作为 IRP2 的 E3 连接酶抑制缺血/再灌注诱导的心肌铁死亡（*Circulation*，2025）
证据基础：全文（*Circulation*，2025；DOI: 10.1161/circulationaha.125.077782）

## 第三遍：写作、报告规范与复现

### 方法被压在补材料里，主文只剩骨架

正文 METHODS 只有六段（数据可得性、动物、人样本、统计），手术操作、AAV9 注射、超声采集、TTC 染色、细胞培养与转染全部指向 "Supplemental Material"。Circulation 的格式允许这样做，代价是主文无法自证：读者在正文里找不到缺血时长以外的任何手术参数（麻醉、体温、结扎位置），也找不到超声由谁判读、是否知晓分组。Expanded Methods 在补充材料中列出，本批判可及的文本未包含其内容，故这些参数只能记为不可核。

### 声明了 STROBE，却没有 STROBE 的最小件

人样本部分明确写 "The study conforms to the STROBE reporting guidelines, and the corresponding STROBE checklist is provided in the Supplemental Material"。STROBE 的核心条目包括受试者流程图、基线特征表、缺失数据处理与偏倚讨论。本文正文没有流程图，5 例与 3 例的年龄、性别、射血分数、合并用药全部收在 Table S1；正文也没有一句关于样本量如何确定的说明。清单交了就当作合规，是这类声明最常见的空转。

### 动物实验没有出现 ARRIVE 的任何要素

全文检索不到随机化、盲法、样本量依据、人道终点、排除标准、饲养环境细节中的任何一项；连小鼠性别都没有交代（"male/female" 在全文零出现）。Methods 只写温度控制、12 小时光暗、自由饮水与标准饲料，以及动物伦理批号。对一篇以小鼠遗传学为主证据的论文，这些是审稿与复现都必须的项，缺失使第三方无法判断梗死面积与超声的组间差是否受到性别、批次或术者偏倚影响。

### 图注比正文诚实

八张主图的图注逐项给出 n 与检验方法（例如 Figure 3L 的 TTC n=10、Figure 3K 的超声 n=8），这在同类论文中属于较好的一档。问题在结果句：正文大量使用 "dramatically ameliorated"、"robustly rescued"、"markedly reduced"，几乎不落到具体数值、效应量与置信区间。读者若想知道 LVEF 从多少升到多少、梗死面积缩小几个百分点，只能回到图里目测。图注给了统计方法，正文没有给统计结果，两者不匹配。

### 数据与代码：目前少见地完整，但只覆盖一半

RNA-seq 三个登录号（GSE295546 用于 erastin vs vehicle，GSE295617 用于 Ad-Trim28 vs Ad-β-gal，GSE295525 用于 PHX vs vehicle）与质谱的 ProteomeXchange 编号 PXD072478 都在 Methods 第一段给出，补充图 S1–S30、表 S1–S5 齐全。缺的是另一半：人心脏组织的免疫印迹原图、超声原始曲线、流式 fcs 文件、以及任何分析脚本。以本文的核心主张依赖多张免疫印迹灰度定量为例，没有未裁剪原图，第三方无法复核 Figure 8J 的三区条带是否来自同一张膜、上样是否一致。

### 伦理批号横跨两个机构，文中没有解释

动物实验写 "approved by the Animal Care Committee at Capital Medical University (No. 20-2019)"，人样本写 "approved by the Ethics Committee of Tongji Hospital (No. 20250896)"，而作者单位列的是北京大学基础医学院。三处机构不一致本身不构成问题（多中心合作常见），但文中没有一句说明样本从同济医院转运至北大、或两地各自审批的关系；人样本批号年份为 2025，而样本取自心脏移植，采集时间跨度也未交代。资助来源在本文本中找不到独立段落，Disclosures 只写 "None."。

### 术语与编号的细节

正文与图注对同一指标使用两套写法：正文 "infarct size"，图注缩写 "IF"；正文 "area at risk"，图注 "AAR"。这不算错误，但 Figure 3L 图注同时出现 IF、AAR、LV 三个缩写而只在图注末尾统一解释，读者需要在长图注里来回查找。另外，正文把 CMap 筛出的三个候选药写作 "3 overlapping drugs"，未列出除 PHX 外的另外两个名称与筛选分数，这段在结果与讨论中都只服务于 PHX 的合法性，透明度不足。

## 版本与同行评审状态

所据文本为 PMC 全文 HTML 形态，对应 Circulation 期刊版本，含 Structured Abstract、Clinical Perspective、ARTICLE INFORMATION、Supplemental Material 清单与参考文献表，未见预印本标记。文本不含投稿/接收日期、评审意见、作者回复或任何 "Peer Review History" 链接，因此外审轮次、审稿人身份、修改幅度均无法核实。期刊是否公开评审文件、本文是否存在更正（Correction）或后续撤稿，同样无法从本文本判断。可以确认的只有：Disclosures 声明无利益冲突，动物与人样本各有一个批号，数据登录号齐备。至于这批数据在投稿前是否经过独立重复、是否有第三方验证，文本没有提供任何线索。

DeepSeek
