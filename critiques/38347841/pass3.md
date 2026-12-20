# 非靶向代谢组学揭示乳房外佩吉特病的代谢机制（Frontiers in Oncology，2024）
证据基础：全文（出版社网页全文；DOI: 10.3389/fonc.2024.1319819）

## 第三遍：报告规范、可复现性、伦理与写作

### 临床与样本元数据几乎没有进入正文

一篇以罕见病组织为对象的组学研究，最起码要给出一张样本表：每一例的年龄、性别、病程、病灶部位与面积、是否侵袭、切缘状态、既往治疗、取材距肿瘤边缘的距离、冻存时长。本文六例患者的信息被压缩成一句"all these six patients were males with ages ranging from 62 to 82 (71.5 ± 7.92) years old"，其余全部缺席。诊断流程写得比较扎实——HE 与免疫组化（CK、CK7、CEA、EMA，抗体货号与克隆号齐全）在术前确认——但正是这种扎实反衬出临床描述的贫乏：读者知道这些组织确实是 EMPD，却不知道它们来自什么阶段的 EMPD。对于一项声称要解释"发生与进展"的研究，缺少分期与侵袭信息意味着"进展"这一维度根本没有被测量。

### 代谢组学的报告清单基本没有落实

代谢组学领域有成熟的报告规范（代谢组学标准倡议所要求的最小报告清单），核心条目包括：样本前处理的完整参数、内标与空白、QC 的数量与插入方式、峰提取与对齐的全部参数、代谢物鉴定等级、原始数据文件数与存放位置。本文在前处理与仪器参数上写得比多数同类论文细（匀浆、甲醇浓度、离心条件、梯度、喷雾电压都有），但在三处关键条目上是空白：没有内标，没有空白样本，没有 QC 的重复性与峰面积相对标准差。鉴定等级完全没有提及，读者不知道哪些代谢物是标准品确证、哪些只是谱库打分、哪些仅凭精确质量推测。原始数据存入了 MetaboLights（MTBLS8797），这一点值得肯定，是全文可复现性最强的一环。

### 数据处理链条上的版本与参数缺口

软件侧只写"Compound Discoverer software (v3.1)"与"MetaboAnalystR R-package"，后者没有版本号；limma、clusterProfiler 均无版本；R 本身没有版本；GSEA 的基因集版本写到了"KEGG pathway for human (v7.2)"，这是全文里唯一一处规范的版本标注，说明作者知道该怎么做，只是没有贯彻。归一化写"peak intensities were normalized to the total spectral intensity"，没有说明是否做对数转换、是否做 pareto 或 auto scaling（只在热图处提到 z-score）。随机森林与支持向量机的参数（树数、mtry、核函数、成本参数）全缺。这些缺口叠加起来，使得"87 个差异代谢物""4 个共有特征"这两个数字无法被任何第三方重算。

### 伦理陈述与实际做法之间的落差

伦理段落写"reviewed and approved by the Medical Ethics Committee of Shanghai Skin Disease Hospital"，参与者签署了术前知情同意，并"with the understanding that it might be published"。有批准机构、有知情同意，形式上合规；但批准号与批准日期都没有给出，而这恰恰是审稿与读者核查时唯一可追溯的标识。同一课题组 2024 年发表在 Frontiers in Immunology 的姊妹论文给出了批准号"2023-06"，说明作者手里有这个信息，本文却没有写。此外，知情同意的表述混入了"术前"这一时间限定，读起来像是手术同意书的转述，而非组织用于研究的专门同意；对剩余组织的研究是否需要单独的伦理审查、是否涉及数据去标识，文本没有说明。六例患者均为男性、年龄跨度二十年，未提及是否存在可识别风险。

### 基金、利益冲突与商业服务的披露

作者贡献按 Frontiers 的 CRediT 格式列出，分工清楚（LJ 负责数据整理与初稿，XX、GZ、YQL 负责经费与项目统筹，GY 负责形式分析与可视化），这是加分项。但正文没有独立的基金段落，也没有任何基金号，而在作者贡献里明确标注了三位作者的"Funding acquisition"——经费来源存在，却未被披露，读者无法判断资助方与研究设计之间是否有利益关联。利益冲突声明为无，但有一处需要说明：代谢物验证由"Wuhan Servicebio Technology Co., LTD"按其标准流程完成，属于委托的商业检测服务，作者没有说明该公司的角色、是否参与数据分析、是否知晓研究假设。这不一定构成利益冲突，却是应当披露的信息。

### 写作层面的失校，集中在术语与拼写

可核的问题有这些：摘要与正文多处把"variable importance in projection"写成"value importance in projection"；"SVM"在一处被写成"SM analyses"；"variety"被拼成"verity"；"L-Phenylalanine"被拼成"L-Phenylallaine"；"split"的过去式被写成"splited"；"1,079 dysfunctional genes"用"dysfunctional"描述差异表达基因，含义偏离（这些基因是差异表达，不是功能缺陷）；"IDO1"在一处被展开为"indole-amine-2,3-dioxygenase"，在另一处又写作"indoleamine-2,3-dioxygenase-1"；"TDO2"一处拼成"dioxgenase"；色氨酸的缩写"TRY"不是通用写法，首次出现处也没有定义；"896 metabolites were identified and 87 metabolites ... were sought out"一句的时态与搭配都不成立。方法段与图注对 P 值口径的表述不一致（方法写未校正 P < 0.05，图 3A 图注写经 FDR 校正），属于正文与图注之间的实质性冲突，而非单纯文字问题。

## 版本与同行评审状态

期刊为 Frontiers in Oncology（2024 年），DOI 为 10.3389/fonc.2024.1319819。本文在批次元数据中没有 peer_reviewed 记录，无法据元数据判定评审状态。所据文本为出版方网页全文，含摘要、正文、数据可得性声明、伦理声明、作者贡献、利益冲突与参考文献标题列表；与同批次另一篇 Frontiers 论文不同，本文文本中没有"Edited by"与"Reviewed by"署名行，也没有收稿、接收、出版日期，因此既无法确认其经过了署名的同行评审，也无法确认评审类型。文本不含预印本标识、版本号或更正说明，是否存在勘误与版本更新属无法核实。就内容形态判断，这是一份完整的出版版本（有数据登记号、有排版后的图表编号），但没有可用于判断版本先后的时间戳。

DeepSeek
