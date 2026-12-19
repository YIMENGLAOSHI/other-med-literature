# Drug-Path：一个药物诱导通路数据库（*Database*，2015）
证据基础：全文（*Database*，2015；DOI: 10.1093/database/bav061）

## 第三遍：写作、报告规范与可复现性

### 全文两张图，没有一张字段表

数据库论文的骨架应是"架构图 + 数据字典 + 界面截图"。本文只有 Figure 1（流程图）与 Figure 2（每条通路对应的药物数柱状图），没有表结构（table schema）、没有字段含义与取值说明、没有检索界面的实际截图、没有一条药物—通路记录的样例。结果表被描述为 "Each row in the search result table included eight items: drug name, KEGG pathway ID, KEGG pathway name, the amount of genes in the pathway, the amount of overlaps, up-regulated or down-regulated genes, P value and the corrected FDR value"，这八个字段只以一句话列出，读者无法知道基因是以 Entrez ID 存还是以 Symbol 存（后者在下载页才提到 "overlap genes characterized by Entrez Gene IDs"），也无法知道空值与多重映射如何处理。

### 三处近乎重复的句子承担了同一段介绍

摘要写 "Drug-Path provides user-friendly interfaces to retrieve, visualize and download the drug-induced pathway data in the database"；引言写 "Drug-Path provides interfaces to freely retrieve, visualize and download the drug-induced pathways"；Methods 的 "Database organization and web interface" 一节又写了一遍几乎相同的句子。同一句功能描述出现三次，而真正需要重复的信息（版本号、更新频率、数据规模随时间的变化）一次都没有。同类问题还有 "All data were organized using SQLite" 与 "The web site was implemented using Django, a Python web framework" 这两句，在摘要、引言与 Methods 中各出现一次。

### "Pythonweb" 连写与若干语法错误

Methods 两处写作 "Pythonweb framework"（缺空格），另有一处 "we believed it present a simple and valuable resource for understanding drug mechanisms"（应为 presents），以及 "After being clicked" 式的被动结构缺失。这些不影响理解，但对一篇要被引用的资源类论文，语言粗糙会削弱读者对数据质量的信心。更值得注意的是 "user-friendly" 一词在全文出现三次，属自我评价而非可核查属性：界面是否友好，应由可用性测试或用户反馈支撑，本文没有任何使用统计、访问量或用户调查。

### 参考文献表没有随文本提供

正文的引用编号排到 (12)，涉及 CMap、DrugBank、KEGG、SMPDB 与若干药物重定位研究，但所据文本在 "Conflict of interest. None declared." 处结束，参考文献表未包含在内。因此本批判无法核对任何一条引用，包括"多数现有库的通路是药物作用与代谢通路"这一全文立论前提究竟引自何处、CMap 的原始文献是否被正确引用。对数据库类论文，这一点尤其要紧：读者需要按引用回到 CMap 的原始描述，才能判断 1294 种药与 MCF7 子集的选取是否与原文一致。

### 数据可得性只给了一个网址

可用性一栏只有 "Database URL: http://www.cuilab.cn/drugpath" 与 "All data can be freely downloaded from the website"。没有版本号、没有 CMap 的 build 编号、没有 KEGG 的发布日期、没有数据快照的归档（如 Zenodo/figshare 的 DOI）、没有许可协议。这类资源站的平均寿命有限，一旦域名失效，库内容就无从追溯；而本文的核心贡献恰恰是这个库。可复现性的最低要求是"给定同一份输入与同一版注释，能重建同一张表"，本文对输入版本与注释版本都未锁定。

### 结果与讨论合并，关键数值只给了两个

全文把结果与讨论压在一节（"Results and Discussion"），篇幅不到一页，只给出三个数字：243 272 对、1294 种药、94 条通路，外加 daunorubicin 的 40 条与"嗅觉转导由 1000 多种药诱导"。没有一张表列出各类通路的富集分布，没有报告 P 值与 FDR 的中位数或四分位，没有报告每个药的显著通路数的分布（除了最大值 40）。对一个以"数据资源"为核心的文章，数据本身的描述性统计反而最少，读者的判断只能依赖作者的两句概括。

### Methods 里混入了用户手册内容

"Data search" 一节写的是界面操作："the 'quick search box' can be found at the search page by inputting the name of a drug"、"when users click 'Click here to show the full drug list'"。这属于用户文档，不是方法。真正的方法细节——富集分析用的是双侧还是单侧检验、多重检验校正的具体算法（Benjamini-Hochberg 还是 Storey）、FDR 的计算是在每个药内部做还是在全库做、基因 ID 如何从探针映射——全部缺失。方法节被手册内容挤占，正是这篇论文可复现性最薄弱的信号。

### 无法核实（需补充材料）

数据表结构与字段取值规范；CMap build 编号与下载日期；KEGG 注释版本；FDR 校正算法与计算层级；1294 种药的完整清单及各自 instance 数；Figure 2 的原始数值；网站当前可访问性与数据是否仍与文中一致；参考文献表——以上均无法核实。

## 版本与同行评审状态

元数据中没有 peer_reviewed 字段，本批判不把"已通过同行评审"当作既有事实。所据文本是 XML 全文形态（PID 头标注 SOURCE: xml），结构为 ABSTRACT、Introduction、Methods（含四个子节）、Results and Discussion、Funding、Conflict of interest，标题与段落完整，图以 "Figure 1.The flowchart of Drug-Path." 这样的行内说明出现而没有图文件本体，参考文献表缺失。文中没有任何评审信息：没有评审人致谢、没有评审报告链接、没有"Peer review"小节，也没有编辑姓名。可以确认的只有 Oxford 出版的 *Database* 在 2015 年采用的常规流程，以及本文有明确的基金号（NSFC 91339106）与"无利益冲突"声明。是否存在预印本、是否另发勘误或版本更新，文本中没有线索，本批判无法确认；数据库本身是否仍在维护、URL 是否仍然可用，同样无法确认。

DeepSeek
