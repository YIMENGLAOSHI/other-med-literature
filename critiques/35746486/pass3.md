# 灭活 SARS-CoV-2 疫苗 CoronaVac 免疫特征的综合分析（Vaccines，2022）
证据基础：全文（Vaccines，2022；DOI: 10.3390/vaccines10060878）

## 第三遍：结构、报告规范与数据可复现

### 观察性研究该有的骨架缺了几块

按 STROBE 的常规条目逐项对照：受试者流程图有了（Fig. 1a），纳排标准有了（2.1 节），缺失数据处理有交代（退出原因、样本耗竭），但基线特征表没有——年龄与性别只以图示散点出现，无法计算组间差异；样本量依据没有；混杂因素（年龄、性别、采血月份、既往暴露）既未列出也未调整；敏感性分析没有。讨论中的局限性段落提到"age and gender should be analyzed"，等于承认这一项缺席。

### 图表编号出现重复

结果 3.5 节依次写"human serum proteomics (Figure 5)、plasma lipidomics (Figure 6a,b)、plasma metabolomics (Figure 6c,d)"，随后又说"the hierarchical genome-wide overview of the reactome of serum proteins ... (Figure 6a)"与"complement-related pathways (Figure 6b)"。同一组字母同时被指派给蛋白通路图与脂质组热图。图注侧也能看到两段几乎相同的标题"Human serum proteomics of vaccination-related or COVID-19-recovered samples"，说明编号在排版或改写过程中被复制过。读者无法据此定位任何一张子图。

### 名称拼写与术语一致性

疫苗名在正文写作 CoronaVac，但在 Fig. 1b 与 Fig. 2d 的图注、以及讨论中多处出现"ConoraVac"。这类错误出现在关键名词上，会让检索与引用变得不可靠。术语方面，"in vitro immune features"在摘要中被用来统摄全部结果，但其中包含血清抗体滴度与血浆代谢组——这两项并非体外实验。摘要第一句"in vitro SARS-CoV-2 vaccine-specific immune features remain elusive"把研究缺口也框在体外，与实际做的内容不符。

### 数据可得性：一处到位，多处悬空

做得好的地方很明确：单细胞数据与报告上传至 figshare，给出了 DOI（10.6084/m9.figshare.19808818），这是本文最实在的可复现措施。悬空的地方同样明确：蛋白组、代谢组、脂质组的原始质谱文件没有存入 ProteomeXchange、MetaboLights 或同类公共库，只在 2.10 节写"available from the corresponding authors on request"；而文末的 Data Availability Statement 又写"available in the article and Supplementary Materials"。两处说法互相矛盾，且都与实际情况（组学原始数据既不在正文也不在补充）不一致。

### 伦理、知情与利益关系

伦理信息是本文的强项：北京大学医学部伦理委员会与佑安医院联合审批，批号 LL-2020-041-K 明确给出，书面知情同意、赫尔辛基宣言、中国 GCP 与国际协调会议要求均被援引。不足有两点：其一，作为一项前瞻性采集人体样本的观察研究，文中未见任何注册号（引用的 NCT 编号均属他人已发表试验）；其二，利益冲突声明写"The authors declare no conflict of interest"，但作者贡献段落写明通讯作者"contacted the vaccines and samples from Sinovac Life Sciences"，且中和抗体检测由 Sinovac 完成（2.5 节）。与疫苗厂商的实质性协作未在利益冲突中体现，属于披露不完整。资助信息在本抽取文本中亦未见。

### 补充材料的组织

Supplementary Materials 列出 Figure S1 至 S16，覆盖 scRNA-seq 的 UMAP、各细胞类型的差异基因与 GO/KEGG 富集。索引清楚，但每张图的统计方法与阈值未在图注中重复，读者需回到正文 2.8 节，而 2.8 节恰恰没有写方法与阈值。

## 版本与同行评审状态

所据为 PMC 提供的期刊排版全文，对应 Vaccines 第 10 卷第 6 期第 878 篇（2022 年），文末保留 MDPI 的"Publisher's Note: MDPI stays neutral with regard to jurisdictional claims"字样，可确认这是正式发表版本而非作者手稿。文本中没有随文公开的审稿意见、作者答复或编辑决定信；MDPI 是否公开该篇评审报告取决于作者授权，本批判可及的材料中不含此类文件，故评审轮次、审稿人身份与修改要求无法核实。未见预印本声明，也未见更正、表达关注或撤稿记录；发表后的引用与勘误情况不在文本内。可以确认的只有版本形态与章节结构：这是一篇完整的研究论文，含 Introduction、Materials and Methods（2.1–2.10）、Results、Discussion、Supplementary Materials、Author Contributions、IRB、Informed Consent、Data Availability 与 Conflicts of Interest 各节。

DeepSeek
