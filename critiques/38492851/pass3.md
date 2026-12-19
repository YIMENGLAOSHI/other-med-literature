# 前核心（precore）突变增强病毒复制、促进 HBeAg 阴性患者持续感染（*Virologica Sinica*，2024）
证据基础：全文（*Virologica Sinica*，2024；DOI: 10.1016/j.virs.2024.03.003）

## 第三遍：报告规范、数据公开与写作

### 八张图，没有一个例数

这是本文最硬的报告缺陷。逐个图注读下来（Fig. 1 至 Fig. 8），只给了统计符号（∗P<0.05 至 ∗∗∗∗P<0.0001、n.s.）与检验类型，没有一处写 n。细胞实验是几次独立转染、每次几个复孔；HDI 小鼠每组几只；Hu-URG 嵌合鼠每组几只——全部缺失。前临床研究按 ARRIVE 报告时，样本量、排除标准、随机化与盲法是必填项；本文只有病理评估一处写了盲法（"a pathologist ... who was blinded to grouping of mice"），其余（动物分组、取材、IHC 视野选择）均无。

值得注意的是，IHC 一节写"Ten fields of IHC-stained liver sections were selected randomly for each sample"，这是随机取样，但没有说由此得到的 IOD/area 是以视野为统计单位还是先按动物取均值。若以视野为 n，同一只动物的十个视野会被当作十个独立观测。

### 测序数据声明与事实不符

Data availability 只有一句："All the data generated during the current study are included in the manuscript."但本文确实做了肝组织 RNA 测序（Fig. 7B、7E、7F 与 Supplementary Fig. S6–S8），并把 reads 分别比对到人与小鼠基因组。这类原始数据按惯例应存入 GEO 或 SRA 并给出编号，而全文没有任何登录号。"包含在论文中"这句话对一份没有补充数据表、只有富集图的稿子而言，等于没有公开。同一节里 Supplementary data 只给了一个 DOI 链接，读者无法据此取得 counts 矩阵。

### Meta 分析部分未按 PRISMA 报告

作为一项在 PROSPERO 注册（CRD42022352392）的系统评价，本文缺少 PRISMA 2020 的多项要素：检索式在正文中不可执行（括号不闭合，且原始检索记录在 Supplementary Table S1）；筛选流程图放在 Supplementary Fig. S1；纳入研究的特征表在 Supplementary Table S3；风险偏倚用"modified ROBINS-E"，改动内容未描述，两名评价者之间的一致性（如 kappa）未报告；没有任何一个亚组的 I² 数值；未做敏感性分析、未做证据分级（GRADE）。这些不是形式问题——每一项缺失都对应一个读者无法核实的判断。

### 伦理链条只到一半

动物部分写"approved by the Institutional Review Board of Peking University (No. LA2022396)"，编号前缀 LA 表明这是实验动物福利审批，写法上把"IRB"与动物伦理混为一谈，措辞不准确。人肝细胞来自商业供应（Beijing Vitalstar 构建的 Hu-URG 小鼠），但未说明原始供者的知情同意与伦理审查归属。这类商业嵌合鼠在合规上通常有完整链条，但论文有义务交代一句。

### 图注被误粘进正文，小节标题即结论

Results 第一段的标题是"HBeAg-negative patients with PC mutation have higher HBV DNA level than those without mutation while the opposite is true for HBeAg-positive patients"，紧接着正文第一句就把 Fig. 1 的图题粘了进来："...while the opposite is true for HBeAg-positive patients WMD for HBV DNA level with or without PC mutation under different HBeAg status. Fig. 1"，句子在这里断裂。同类问题在 Fig. 2 段落也出现一次（"PC mutation enhances HBV replication in the cell transfection model"连写两遍，后接图注内容）。这说明排版环节没有做过一次通读。

另外几处文字问题：摘要"7.41-fold"与结果段"0.87 log10 copies/mL (7.41-fold)"重复表述但未给区间；正文把发表偏倚写成"publication of bias"；单位在 copies/mL 与 IU/mL 之间没有换算说明，而不同年代的文献多用 copies/mL、现行临床检测多用 IU/mL，二者的换算系数随方法而变。基因型标注为"genotype D"，但 meta 部分纳入研究的基因型构成没有列表。

### 结构与论证的衔接

全文按"临床 meta → 细胞 → HDI 小鼠 → 嵌合鼠 → 机制（preC RNA 的 pgRNA 样功能）→ 细胞病变"排列，每一节都能独立读懂，这是优点。缺点在于临床与机制两半之间没有桥：meta 分析的结论是"HBeAg 阴性者 PC 突变携带者病毒载量更高"，机制部分的结论是"preC RNA 可翻译 core 与 P、维持 cccDNA"，但文中没有把两者接起来的实验——例如在 HBeAg 阴性条件下（即 HBeAg 表达缺失时）比较 WT 与 PC 的 cccDNA 衰减，正是最能同时服务于两半的设计。讨论里用"favored the maintenance of cccDNA pool under HBeAg-negative status"一句把两者缝合，但实验条件并非 HBeAg 阴性状态，而是 HBeAg 缺失的突变体本身。

### 亮点也应记下

方法学上有两处做得比同类研究细：一是用 prcccDNA/Cre 体系生成 rcccDNA，避免 1.0×、1.2×、1.3× 构建体重复调控元件带来的复制高估；二是用种属特异引物把 cccDNA 归一化到人肝细胞数，而不是按肝组织总 DNA 归一化。这两步直接决定了嵌合鼠数据能否解释，作者在方法里写清了原理，值得肯定。免疫印迹所用的 anti-HBc 抗体与 p22cr 存在交叉反应，作者也主动注明（"the antibody of HBc could also detect p22cr via cross-reaction"），这种自我披露在本文里不多见。

## 版本与同行评审状态

本文本取自 PMC 全文 HTML，对应 *Virologica Sinica* 2024 年卷（年份依 DOI 中的 2024 标识；档案元数据的年份字段为空）。HTML 版含正文、图注、方法与补充材料清单，未见投稿日期、修回轮次或审稿意见，评审历史无法核实。是否为预印本、是否发布过更正或撤稿，无法核实。期刊分区与影响因子无法核实。Supplementary Table S1（检索式）、S3（纳入研究特征）、S4（风险偏倚）与 Fig. S1（筛选流程）的具体内容不在本批判可读范围，凡依赖其细节的判断均标注为无法核实。

DeepSeek
