# 2bRAD-M 揭示三阴性乳腺癌瘤内微生物对新辅助化疗的不同反应（*Journal of Translational Medicine*，2026）
证据基础：全文（*Journal of Translational Medicine*，2026；DOI: 10.1186/s12967-026-07851-7，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 基线表里全队列的均值不是两个亚组的加权平均

Table 1 报告年龄：全队列"47.36 + 9.64"，非 pCR 组"44.84 ± 9.93"，pCR 组"45.48 ± 9.13"。以 19 例与 25 例加权，全队列均值应为（19×44.84+25×45.48）/44≈45.2，而非 47.36；标准差也应落在两组之间而非更大。三个数字无法同时成立。

同一张表还有两处需要核对：淋巴血管侵犯"present 38 (86.36%)"，在 44 例三阴性乳腺癌中属于极高比例，文中未作任何讨论；N 分期 N0/N1/N2/N3 为 11/17/9/7，合计 44 例，与纳入标准中"no signs of cancer spread were detected by imaging at the first diagnosis"的措辞形成张力。

### 组名在正文里前后不一致

`Results` 的 Venn 分析段写"Venn diagram was used to show the unique and shared species between the low and high groups"，本文的分组是 pCR 与非 pCR，没有"低组"与"高组"。这像是从另一份稿件保留下来的句子。同类问题还有 Figure 1 图注中的"pCRC groups"、正文中的"2BRAD"与"2bRAD"混用、"Shanno"（应为 Shannon）、"Vibri alginolyticus"（应为 Vibrio alginolyticus）、"Meiothermu sp.00322653"（物种编号缺位）。

对一个以"发现新标志物"为核心主张的论文，物种名的拼写错误直接影响读者能否在数据库中检索到该物种。Table 2 与 Table 3 中把相对丰度报到小数点后四位（如 0.0011%），在 44 例、低生物量的样本上也超出了数据的精度。

### 十行不同的菌属给出同一个 P 值

Table 2 与 Table 3 中，多个不同菌属与菌种的 P 值都写作 0.0009。在 19 对 25 的非参数检验里，不同变量的 P 值恰好相同并不奇怪（秩和检验的 P 值由秩决定，离散取值有限），但十个以上的变量同时落在同一个值上，提示这些检验共享同一套秩结构，或 P 值经过了某种下限截断。无论哪种情况，表格都应给出检验统计量与校正后的 P 值，而不是只给一个重复出现的数字。

同一批数据先做 LEfSe（LDA≥2）、再做 Wilcoxon，属于在同一数据上两次挖掘；两条路径得到的差异清单若有重叠，也不能互为验证。

### 方法段的顺序与内容缺项

`Materials and methods` 依次写了样本采集、DNA 提取与 2bRAD-M 测序、生物信息分析、细胞实验、统计学。其中"生物信息分析"一段把 α 多样性、β 多样性、LEfSe、随机森林、LASSO、KEGG 预测压缩在十来行里，每一步的参数（距离矩阵、LDA 阈值、树数、mtry、λ 选择方式）只给了一部分。

细胞实验段没有给细胞来源、传代次数、支原体检测、LPS 的血清型与来源，也没有给 CCK-8 的接种密度与检测时间点。这些都属可复现性的基本要素，缺失后其他实验室无法重复"LPS 降低化疗敏感性"这一体外结果。

### 伦理、资助与数据可得性

`Ethics approval` 给出两个批号（第四医院 2017016、唐山市人民医院 RMYY-LLKS-2020-21），并写"informed consent was obtained from all participants"，这部分是清楚的。但 2017016 这一编号形似 2017 年，而 Discovery 队列的采样时间为 2019–2022 年，批准年份早于采样是否符合该院流程，文中未说明。

`Funding` 写"none"，`Competing interests` 写无，`Data availability` 写"available from the corresponding author on reasonable request"。对一项产生了全转录组级别测序数据的研究，只写"应要求提供"而不提供 SRA/ENA 登录号，意味着 Table 2、Table 3 与随机森林结果都无法被独立复算。`Author contributions` 写"CY and ZZ contributed to conception... CY is the main person in charge"，分工描述较粗，"conception and design"与"acquisition of data"的边界不清。

### 图注把统计方法与图的内容混为一谈

Figure 3 的图注写两组之间的差异物种"were identified by LEfSe with LDA > 2"，紧接着又写"P < 0.05 was considered significant"，没有说明这个 P 来自哪一种检验（Wilcoxon？Kruskal–Wallis？），也没有说明 LDA 分数与 P 值是"并且"还是"或者"的关系。

Figure 4 的图注写"Cross-validation error curves showed that five species markers were selected as the best set of markers"，但没有给出交叉验证的折数、重复次数与误差曲线的坐标轴含义；正文写的是"seven species"，图注与正文的差异已在前面指出。Figure 5（KEGG）的图注没有说明富集分析用的是预测的 COG 还是直接注释的 KO，也没有给校正后的 P 值。

### 摘要的方法段压缩过度

摘要的 Methods 只有两句："Pretreatment core needle biopsy samples from 44 TNBC patients were analyzed by 2bRAD-M; a random forest model was constructed and validated in an independent cohort of 43 patients by qPCR."这两句没有交代 pCR 定义、分组人数、随访与伦理，也没有说明验证队列来自另一家医院。

读者从摘要中无法知道 44 例是如何分成 19 与 25 的，也无法知道"独立队列"意味着不同的医院、不同的样本处理与不同的检测平台。这三项差异恰恰决定了 AUC 从 90.3% 降到 84.0% 应当如何解读。

### 无法核实（需补充材料）

两份伦理批号与采样年份的对应关系；去污染流程的完整参数；测序数据登录号；随机森林与 LASSO 的超参数；KEGG 预测所用的数据库版本；细胞系来源与支原体检测；LPS 的血清型、浓度与处理时长；"五个最显著通路"中缺失的第五个；Table 1 年龄三套均值的计算口径——正文与可见材料均未提供，本批判无法核实。

## 版本与同行评审状态

元数据中没有 `peer_reviewed` 记录；所据文本为 PMC 正文 HTML，非出版方 PDF 排版版，因此没有页码与期刊页眉页脚，无法据版式判断其为定稿还是接收稿。正文未交代期刊采用何种同行评审模式（*Journal of Translational Medicine* 通常公开评审报告，但本文 HTML 中未见审稿意见附件），也没有致谢审稿人的段落。文本中未见预印本编号、勘误或版本更新说明；`Funding` 为"none"、`Competing interests` 为无。是否存在随文的补充材料（补充表、补充图）在这份 HTML 中无法确认，只能记为无法核实。

DeepSeek
