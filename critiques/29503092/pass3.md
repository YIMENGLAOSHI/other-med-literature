# YY1 经 BAF 复合物靶向启动子与超级增强子正向调控胚胎干细胞转录（Stem Cell Reports，年份未在元数据中给出）
证据基础：全文（PMC 正文；DOI: 10.1016/j.stemcr.2018.02.004）

## 一、写作结构：亮点式摘要与线性结果

文章采用 Stem Cell Reports 的标准体例：Summary、Highlights、Graphical Abstract，然后是 Introduction—Results—Discussion。Highlights 四条与摘要三句高度重叠，几乎是同一内容的两种排版。这种重复在期刊格式里常见，但对本文这类"结论强度分层明显"的论文有副作用：读者先读到四条斩钉截铁的亮点（"YY1 is enriched at the ESC-specific super-enhancers to promote gene expression"），再回到结果部分，会发现支撑这条亮点的只有公共数据的峰分布统计，心理落差被格式掩盖了。

结果部分按"YY1 在 ESC 中的表达与互作—敲低表型—与 OCT4 的关系—染色质结合—超级增强子—机制模型"线性推进，每节末尾都用一句小结把该节结论升格为机制断言。这种写法在文章内部制造了"层层递进"的阅读体验，实际上各节之间是并列的证据类型（表达、表型、定位、互作），并非严格的因果递进。

## 二、术语与措辞

三个词用得偏松。"Elucidate"（阐明）用于一个以敲低+公共数据为主的机制研究，偏重；"integrate"用于共占据，偏重；"core pluripotency network"的边界未定义（是否仅指 OCT4/SOX2/NANOG 三者及其直接靶基因）。相对严谨的表述应是"YY1 co-occupies with OCT4 and SMARCA4 at a subset of pluripotency-associated regulatory elements"。摘要中的 "The interaction between YY1 and BAF complex promotes mESC proliferation and pluripotency" 把互作的存在与功能的因果压缩在一句里，而互作实验（CoIP、邻近标记）本身不含功能信息。

## 三、图表与统计报告

优点：图注普遍标注了"mean ± SD from three independent replicates"，重复数写得清楚；ChIP-seq 的公共数据来源与 GSE 编号集中列在补充表，这一点比许多同类论文规范；抗体给出了克隆号与供应商（OCT4 sc5279、YY1 sc281），便于复核。

不足：其一，ChIP-seq 密度图与热图缺少生物学重复间一致性的量化（相关系数、IDR），读者无法判断峰的可信度；其二，柱状图的纵轴多处为"relative expression"，未说明内参基因与归一化方法（是否为多个内参的几何平均）；其三，对全基因组差异未报告 FDR，仅以 t 检验标注星号；其四，缺 Western 原图与未裁剪图像；其五，Graphical Abstract 把"YY1 招募 BAF 至 SE"画成箭头，而正文没有招募的直接实验，图示强于数据。

## 四、可复现性的实操层面

材料与方法的可操作性中上：细胞系（J1 mESC）、培养条件、敲低载体与筛选方式、CoIP 的抗体用量与珠子、生物素化标记的流程、qPCR 引物（列于补充表）都具备。缺的是：shRNA 的靶序列与验证（几条、敲低效率定量）、RNA-seq/ChIP-seq 的比对版本与峰 calling 参数（若为自有分析）、统计代码、以及公共数据集的具体版本（GSE 编号有，但下载日期与处理流程未说明）。对以再分析为骨架的论文，后一项尤其重要：同一 GSE 在不同处理流程下会给出不同的峰集合，读者需要知道作者用的是哪一套。

## 五、版本与同行评审状态

本文发表于 Stem Cell Reports，本批判仅基于 PMC 提供的全文文本，无法核实：投稿与修回轮次、审稿人是否要求补做自有 ChIP-seq 或回补实验、预印本（若有）与终稿的差异、补充材料是否在版本间变更。元数据年份字段为空，发表年份无法从文本确定。凡涉及"作者是否已回应某条批评"的判断，本文不作推断。

## 六、伦理与利益冲突

小鼠 ESC 实验涉及动物福利与细胞系来源声明，正文有相应表述（是否含具体批件编号无法核实）。利益冲突声明在文中未见明确段落。载体的来源（是否来自 Addgene 或其他实验室惠赠）在致谢中可能有交代，正文未见，无法核实。

## 七、归属层级的限定

署名单位为中山大学中山医学院（含附属第三医院与干细胞与再生医学项目），署名文本中未出现教研室一级单位。因此本批判的机构归属仅到院系/医院级，科室层面（元数据所记"组织胚胎学教研室"）无法由署名独立核实。

DeepSeek
