# 全表型分析识别出亲源效应依赖的甲基化组与人类衰老速率之间的关联（*Genome biology*，2023）
证据基础：全文（*Genome biology*，2023；DOI: 10.1186/s13059-023-02953-6，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 摘要的样本量与正文差六例与五例，而且与总人数对不上

摘要写"We perform a phenome-wide association analysis for the POE-influenced methylome using GS:SFHS (Ndiscovery = 5087, Nreplication = 4450)"。`Background` 的末段与 `Methods` 都写 5081 与 4445（"for 5081 participants in 2016–2017 (batch 1) and 4445 participants in 2019 (batch 2)"）。

两组数相加：5087+4450=9537，5081+4445=9526。`Methods` 另有一句"Genome-wide DNA methylation data ... was also available for 9526 participants"，与后者吻合。也就是说摘要里的两个数各自多了 6 例与 5 例，合计多出 11 例，而这个总数在全文中找不到任何对应。对于一篇以"发现—复现"为核心设计的论文，两个样本量是最需要准确的数字。

同一段的"Ndiscovery = 5081"与 `Results` 里"At the discovery stage (Nsample = 5081)"一致，可见正文是自洽的，错的只是摘要。但这种错法会直接误导读者对复现样本独立性的判断。

### 变量名、统计量名与基因名的错写

`Results` 写"the atypical POE-CpGs (NQCed_typical = 383)"——变量名是 typical，数值是 atypical 的，这处错误让整句的定义读不通。

`Methods` 写"The HEIDI test was applied to distinguish pleiotropy from linkage, with a PHELDI > 0.05 (unadjusted) indicating that the association was not due to linkage"，正文别处与结果段都写"PHEIDI_unadjusted = 0.1"。HEIDI 是该检验的正确名称，PHELDI 只能理解为录入错误，但它是判断 SMR 结果是否可信的那条判据。

基因名方面，"Seven POE-CpGs in the gene CYP1A1/CYP1A2"把两个基因写成一个符号；"A POE-CpG in the gene DNTBP1"所用的符号在常用基因命名中不存在（与 dysbindin 相关的标准符号是 DTNBP1，但本文未给别名或 Ensembl ID，无法确认指的是哪一个）。这些名字出现在 Fig. 5 的解读里，而 Fig. 5 是"单个 CpG 关联多个性状类别"这一论点的唯一图示。

### 图注与正文的分工倒了

Fig. 2 的图注几乎是一段方法说明："b,c Normalized counts. This was calculated by normalizing the raw counts by the total number of POE-CpGs in the atypical or typical group, and the correlation structures between POE-CpGs (multiple correlated CpGs were only counted as one). The number of the associated POE-CpGs was counted separately in the atypical and typical groups."

归一化的具体做法理应写在 `Methods`，图注只需说明"图上是归一化后的计数"。现在方法段没有这一段，读者要回到图注里去找；而同一批图注又没有给出图注真正该给的东西——Fig. 3、Fig. 4、Fig. 6、Fig. 7 的图注都没有写每组的样本量，也没有写误差棒代表什么（Fig. 7a 的括号区间是置信区间还是四分位距，正文与图注都没说）。

Fig. 1 的图注只有一句"An overview of the study design. The illustrations of POE patterns are adapted from Zeng et al."。全文的分析流程都靠这一张图，而它没有一个字说明方框之间的关系与各步的样本量变化。

### "POE-CpG"始终没有可操作的判定标准

三个核心术语在全文中反复出现：POE-CpG、typical POE-CpG、atypical POE-CpG。定义散在 `Background` 与 `Results` 里，说法是"regions enriched for genetically controlled imprinting effects"、"have POE-mQTLs detected"、"are not enriched for imprinted regions and have no POE-mQTLs detected"。

但"enriched for imprinted regions"的富集倍数阈值是多少、"POE-mQTLs detected"用的是哪个样本、哪个显著性水平、哪个效应量门槛，一处都没有。这几个词决定了 560 与 383 这个划分，而整个 atypical 组的特殊地位完全依赖这个划分。方法段没有给判定规则，只在 `Results` 里给了一句"as revealed previously"，把定义推给了上一篇文献。

### 报告规范：这一部分做得好，但仍有缺口

需要先肯定：本文在报告规范上明显高于同批多数论文。`Ethics approval and consent to participate` 给了具体批号（"Tayside Research Ethics Committee (reference 05/S1401/89)"）并说明参与者书面同意；`Availability of data and materials` 给了 Zenodo 的具体记录号（7807379）、GS:SFHS 数据字典的链接，并解释了受试者同意条款下的受控访问流程；`Funding` 逐项列出十余个基金与项目号并标注了各自支持的作者；`Authors' contributions` 用 12 个缩写交代了每个人的角色；利益冲突声明为无。

缺口有三处。其一，全文没有声明遵循任何报告规范（STROBE 或类似的观察性研究报告清单），也没有给出样本筛选流程图——从 19,994 名参与者到 9526 名有甲基化数据者、再到 5081 与 4445 两批、再到 934 个可用 CpG，每一步损失多少、为什么损失，正文没有任何交代。其二，`Methods` 写甲基化数据的处理"based on a pipeline proposed previously"，质量控制的阈值给了（"more than 0.5% of measured sites had a detection p value > 0.01"、"more than 1% of samples were missing or had a bead count ≤ 3"），但两批数据（2016–2017 与 2019）是分别处理还是合并归一化、批次效应如何进入下游模型，只有一句"the normalized M values were adjusted ... for technical variables including sentrix variables ... processing batches"。其三，补充材料共 Additional file 1（Fig. S1–S6）与 Additional file 2（Table S1–S20）两个文件、二十六项，正文对这些项的引用密度极高（几乎每个段落三到五处），但没有一处说明读者应当先看哪一张、各表之间如何对应。

### 语言与概念在不同位置上漂移

"the rate of aging"这个短语在标题、摘要、结论三处出现，在 `Results` 与 `Methods` 里对应的却是"DNAmTL acceleration"、"PhenoAge acceleration"与"parental lifespan"三种互不相同的东西。前者是速率，后两者是横断面的位置量，第三种是死亡年龄。四者被统称为"aging"类别（`Methods`："The aging category comprised four variables"），但它们的测量层级完全不同，Fig. 3 与 Fig. 4 把它们合并成一类来比较富集强度，读者无从判断"衰老富集"里各占多少。

另一处漂移是"POE-influenced methylome"与"POE-CpGs"：前者是一个集合概念，后者是 943 个具体位点。摘要写"the POE-influenced methylome"时读者会以为讨论的是一个甲基化组层面的性质，实际检验的是 943 个位点各自的关联再汇总。

## 版本与同行评审状态

本文所据文本为 PMC 正文 HTML，不是出版方 PDF 排版版，因此没有页码、没有期刊页眉页脚，无法据版式判断它是出版方定稿还是接收稿。元数据中没有 peer_reviewed 字段；正文未附审稿历史、编辑姓名或评审报告，*Genome biology* 采用何种评审模式（该刊通常公开评审报告）在本文文本中查不到交代，也没有审稿历史文件的链接。是否存在预印本、勘误、更正或版本更新，正文一字未提。可确认的是 DOI 10.1186/s13059-023-02953-6、Zenodo 记录 7807379、伦理批号 05/S1401/89 与补充材料入口；其余版本信息无法核实。

DeepSeek
