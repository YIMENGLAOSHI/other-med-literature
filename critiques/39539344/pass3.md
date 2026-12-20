# NLRP3 缺陷保护脑周细胞并减轻 tau 转基因小鼠的阿尔茨海默病理（Frontiers in cellular neuroscience，2024）
证据基础：全文（出版社网页全文；DOI: 10.3389/fncel.2024.1471005）

## 版本与同行评审状态

期刊为 Frontiers in cellular neuroscience，2024 年，DOI 10.3389/fncel.2024.1471005。文本呈现的是该刊正式排版稿：含 Publisher's note、Author contributions（CRediT 分类）、Ethics statement、Data availability statement，正文无"Preprint"或预印本服务器标识，据此可判断为已发表版本而非预印本。但收稿日期、接受日期、卷期与页码、以及许可协议（该刊通常采用 CC BY）在提取文本中均不可见，无法核实。Publisher's note 中提到"the editors and the reviewers"是该刊固定模板措辞，不能作为本文经过同行评审的独立证据；公开评审报告亦未在文本中出现。

## 数据可得性与"data not shown"的冲突

Data availability 声明写"the original contributions presented in the study are included in the article, further inquiries can be directed to the corresponding author"，即数据已随文发表。但至少两处关键材料不在文内：cleaved caspase-3 的全脑阴性结果以"data not shown"处理；AngioTool 的分析参数只声明"所有样本保持一致"，未给阈值、最小血管长度、忽略小孔洞的设定值。定量图像的阈值直接决定血管长度与分支点，不给数值即无法复现。此外没有原始图像、没有分析脚本、没有逐只动物的计数表，第三方无法重算任何一个面板。

## 伦理批准的覆盖范围

方法段写"authorized by Landesamt für Verbraucherschutz, Saarland, Germany (registration numbers: 16/2018) and Tongji University, China"，即两家机构都批过；但独立的 Ethics statement 只列了萨尔州的一个批号 16/2018，同济大学的批准编号与批准范围缺失。实验实际在两地进行（P301S 品系与部分试剂来自德国，周细胞培养与染色体系在国内完成），哪一部分由哪一家委员会批准、动物是否跨境运输，文本没有交代。在两个法域之间做动物实验，麻醉、安乐死与组织采集的标准可能不同，这一点不是形式问题，而是方法一致性的前提。

## 资助声明整段缺失

Author contributions 里 YL 的角色包含"Funding acquisition"，说明研究有资助来源；但全文没有 Funding 小节，也没有 Acknowledgements。该刊稿件模板要求单独列出资助机构与项目号，此处缺失意味着读者无法判断资助方是否与 NLRP3 抑制剂开发存在关系。利益冲突声明写"不存在任何商业或财务关系"，在资助来源不明的前提下，这句话的可核性被削弱。

## 试剂与方法书写的可复现性

优点先记：抗体信息相当完整，胶原 IV（ab6586）、PDGFRβ（克隆 28E1）、Iba-1（019-19741）、GFAP（Z0334）、AT8、cleaved caspase-3（克隆 5A1E）、isolectin B4（B-1205）、4HNE（HNE11-S）都给了货号或克隆号；Opn 与 Vegf 的引物序列逐字给出；周细胞分离的筛网区间（通过 100 μm 而截留于 20 μm）、酶组合（Collagenase B、Dispase II、DNase I）、Matrigel 货号、培养基配方（20% 小牛血清、2 mM 谷氨酰胺、50 μg/mL 庆大霉素、1 ng/mL bFGF）都可照做。缺口在别处：Taqman 只写"gene expression assays"，未给 assay ID；Z-stack 写"40× 物镜、2 μm 间隔、5 层、最大强度投影"，却未给激光功率与曝光；流式的补偿、同型对照、门控策略全未描述；ImageJ 测量是否包含阈值化步骤未说明。

## 写作层面的不规范

摘要把方法压成"immunohistological and molecular biological methods"，读者从摘要无法判断用的是原代细胞还是细胞系、小鼠还是人。结果段出现"0.05 < p < 0.01"这一不可能成立的不等式，正确写法应是 p 值介于 0.01 与 0.05 之间。拼写与用词错误多处：nucleu（应为 nuclei）、suspentions（suspensions）、isofluorane（isoflurane）、Collegen I（Collagen I），"Cat.-No," 与 "Catalog-No:" 两种写法混用。统计描述里"Bonferroni 或 Tukey"从未说明选择依据，读者无法判断每个面板用了哪一个。摘要与正文对同一发现的措辞也不统一：摘要称"未显著改变炎症基因转录"，总结段却称"减轻神经炎症"。

## 图与图注的编排

五张主图均为多面板合并图（Figure 1 自 A 至 J 共十个面板、Figure 2 五个、Figure 3 八个、Figure 4 六个、Figure 5 七个），图注给出每组的 n，但没有逐面板标注统计方法与比较对象；Figure 2E 只写"p<0.05"，没有效应量；Figure 4A 与 Figure 5B 的形态学图未标物镜与标尺；Figure 5A 的 4HNE 染色作者自己写"难以定量"，却仍作为氧化应激证据放在图内，属图文功能不匹配。Figure 3 的骨架化图以红蓝两色区分血管与分支点，却未说明颜色映射是否经过统一阈值，三组图像是否可比无法判断。

## 关键细节外置在"as previously described"之后

水迷宫、胶原 IV 染色、AT8 染色、qPCR 至少四处仅写"as previously described"或"our established protocol"，具体步骤留在作者既往论文里。对于一篇以方法新颖性（血管骨架化、周细胞覆盖比）为卖点的论文，把方法主体交给另一篇文献，读者需要跨文献拼装才能复制。与之相对，一些次要信息反而写得过细，例如透析用葡聚糖的分子量约 70000、Basal Medium Eagle 氨基酸浓度 2%，信息密度的分配与论证重要性不成比例。这种"细节错位"是典型的模板化写作痕迹：方法段按试剂清单展开，而不是按"读者能否重做"展开。

## 术语与统计表述的一致性

同一篇里"NLRP3−/−""NLRP3 ko""Nlrp3 knockout""Nlrp3-deficient"四种写法交替出现，基因名与蛋白名的大小写规则（鼠基因斜体 Nlrp3、人基因 NLRP3）在正文中未统一，读者需要靠上下文判断指代的是基因型还是蛋白。图注把"one-way ANOVA followed by Bonferroni post-hoc test"粘在同一段叙述里，而方法段说"Bonferroni 或 Tukey"，两处不闭合。统计软件版本写作"Prism 5 version 5.01"，属冗余表达。摘要写"nine-month-old"而结果段写"9-month-old"，单位与数字风格未统一。这些不影响结论，但会累积成"未通读校样"的印象，而校样质量与数据质量在读者心中往往被一并评估。

## 引用与归属

文末四十余条参考文献在文本中只保留题名，作者、刊名、年份与卷页缺失，正文上标亦不可见，因此任何一条具体论断都无法回溯到具体文献。这对一篇以"我们此前发现""已有研究显示"为论证骨架的论文影响很大：读者只能依赖作者自述，无法核对自引是否被准确转述。作者贡献采用 CRediT，但通讯作者 YL 同时承担 Conceptualization、Funding acquisition、Supervision、Validation、Visualization、Writing 等十项角色，第一作者 WQ 仅承担数据与方法类角色，实际贡献权重无法从声明中读出。文本未列全部作者单位，单位信息层级只能到院系或医院一级，具体科室归属未获独立核实。

DeepSeek
