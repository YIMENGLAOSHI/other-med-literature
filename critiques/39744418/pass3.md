# ANT3 异常激活经 PINK1 转运促进多发性骨髓瘤进展与硼替佐米耐药（International Journal of Biological Sciences，2025）
证据基础：全文（fulltext；DOI: 10.7150/ijbs.101850）

## 版本与同行评审状态

可用的只有期刊排版后的正文，未见预印本、审稿意见或修回记录，也没有动物实验或研究的方案注册号。文章标称 2025 年发表于 International Journal of Biological Sciences。就本文体量（两个体内模型、一条完整机制链、四个公共数据集）而言，缺少任何形式的方案登记，使得"哪些分析是预设的、哪些是看到结果补做的"无法回溯。讨论中交代 ANT3 最初是从 TRIP13 相互作用蛋白的 LC-MS/MS 中"顺带"发现的，这一发现路径本身提示后续验证带有探索性质，而全文的行文方式却把它写成从假设出发的验证性研究。

## 图注与统计报告的系统性错位

图注里存在成片的符号与阈值不匹配：多处写作"(n = 3, ** P < 0.05)"、"(n = 3, **P < 0.05)"，星号数量与所标 P 值不对应；同一篇文章里既有"* P<0.01"也有"* P < 0.05"，读者无法据星号判断显著性水平。单位有明显笔误："scale bars = 25 μM"应为 µm，"original magnification: ×200 and ×400"与标尺并列却没有说明对应关系。Fig. 1E 的统计标注是"* P<0.01"，正文却只写"tumor signal appeared earlier, grew faster"，没有给统计量。生存曲线只报 log-rank，未报风险比与 95% 置信区间。Table 1 的 P 值没有标注检验方法，也没有说明是否做多重校正，表注还特意声明"p-values represent a comparison between groups, not against the overall population"，这句话本身说明作者意识到比较对象的问题，却没有在方法里处理。

## 数据、代码与材料

所提供的全文在正文、表 1 与图注之后直接结束，没有 Data availability、Code availability、Acknowledgements、Author contributions、Competing interests 与 Funding 小节。这意味着：公共数据集虽可追溯到 GSE 编号，但作者自己产生的数据（若有 RNA 测序或质谱）没有存放地址；没有分析代码；细胞系来源部分交代（ARP-1 来自 Fenghuang Zhan，H929、RPMI8226 及耐药株来自 Wen Zhou），但耐药株的建立方法与使用授权条件不明；shRNA 序列列于 Table S1、引物列于 Table S2，属于可取之处。对一篇以"新靶点"为核心主张的论文，缺少材料转移与数据存放说明会显著降低可复现性，也让"我们是首次报道"这一优先权主张难以被独立确认。

## 伦理批件与知情同意

人体材料部分写明经上海市第十人民医院伦理委员会批准、健康供者与 MM 患者均签署知情同意；动物实验写明遵循同济大学 IACUC 指南、批件号 TJBB00223101。批件号的出现是本文报告层面最好的一处细节。仍有缺口：伦理批件的批准日期与覆盖范围未给；骨髓捐献者的人数、年龄、性别、诊断分型与治疗史均未列出；8 例活检的取样时间与患者当时的治疗线数也未交代——这些信息直接决定"耐药"这一标签的含义。此外，正文把对照写成"people with non-malignancy"，与摘要所称"bone marrow tissues from patients with MM"并列时，容易被读成"耐药与敏感"的对照。

## 方法描述的省略方式

方法部分的写法值得单列一节。细胞培养只给培养基与血清浓度，未给传代比例、冻存复苏后的传代数与支原体检测结果；BTZ 的配制（溶剂、储存浓度、是否避光）未写；CCK-8 的孵育 2 小时与 450 nm 读数写了，但每孔细胞数与复孔数未写；软克隆形成用 0.7% 底层琼脂与 1.66% 上层琼脂混合，14 天后 0.1% 结晶紫染色，参数完整，这是全文方法里最清楚的一节；ATP 检测用 BCA 归一，属于必要处理；JC-1、MitoSOX、Rhod-2 的浓度与孵育时间基本给出。缺口集中在三类：动物实验的随机化与盲法（完全未提）、图像定量的视野与阈值（只写 ImageJ 灰度）、以及所有"按标准流程"的步骤。对读者复现而言，最要紧的往往正是这些被省略的默认值。

## 利益冲突与资助的缺位

全文未见利益冲突声明与资助声明。这不是格式小事：本文结论指向 ANT3 作为治疗靶点，并提到氯膦酸二钠这一已上市药物可能"老药新用"，若作者与相关企业存在关系，读者有权知晓。期刊通常要求这两项，缺失可能意味着提取文本未包含文末区块，也可能意味着投稿时遗漏；无论哪种，作为批判性阅读都只能标为"无法核实"，而不能替作者推断为"无"。

## 文字、术语与单位

语言层面的问题会改变意义判断。讨论末尾写"after ANT3 was knocked down, the resistant cell lines became desensitized"，按上下文应为"re-sensitized"，一个前缀之差把结论说反了。摘要与正文把"monoclonal gammopathy of undetermined significance"拼成"undermined significance"。"clodronic acid disodium salt"被称为"current ANT inhibitor"却没有引文支撑。"mitophagy"与"autophagy"在部分段落互换使用，而两者的选择性不同，混用会削弱机制描述的精确性。Fig. 7G 的对照被描述为"non-malignancy"，方法里则写"healthy donors"，两处不一致；正文说"eight bone marrow biopsy specimens"，图注写"four normal donors and four myeloma patients"，数目能对上，但"donors"与"people with non-malignancy"的所指仍需统一。

## 摘要与图注的对应关系

摘要写"verified using MM sensitive/drug-resistant cells, bone marrow tissues from patients with MM, orthotopic MM model, and subcutaneous tumor model"，四类材料都点了名，却漏掉了用于预后与应答分析的全部公共数据集，也漏掉了 8 例样本中 4 例为"非恶性"对照这一事实。图注一侧，Fig. 1 的 A、B、C 三个面板分别对应 GSE6477、GSE136324、GSE13591，图注里写明了每个数据集的编号与检验方法（Wilcoxon 秩和、Log-rank Mantel-Cox、logistic 回归），这一点做得比正文好；但同一图注把"153 例 MM 与 5 例正常"的 ROC 与"D 面板的细胞系 Western blot"并列，没有说明正常对照来自外周血单个核细胞而非骨髓，读者容易把两类对照混为一谈。

## 补充材料与可核查边界

Table S1 至 S3 承载了序列、引物与部分定量结果，主文对它们的引用方式多为"as shown in Table S1"，没有说明序列是否经过敲低效率筛选、是否有二级结构评估。图 S1 至 S5 承担了 CCLE 泛癌表达、GEPIA2 的 DLBCL 比较、线粒体超氧与钙流、以及 PINK1 转录本定量，这些图在正文中只以一句话带过，缺少图注级的参数说明。对读者的实际影响是：正文看起来证据充分，一旦要复核某个具体数值，就会发现关键参数散落在未展开的补充图里。

DeepSeek
