# 中枢神经系统孤立性纤维性肿瘤的分子图谱、亚型与治疗脆弱性（*Nature Communications*，2025）
证据基础：全文（*Nature Communications*，2025；DOI: 10.1038/s41467-025-63039-4）

## 第二遍：证据强度与结论边界

### 四个亚型是聚类产物，还不是一种可复用的分类

NMF 在 k = 3–6 之间按 cophenetic 系数取最优，得到 Classical（37）、Migratory（17）、Neural-like（13）、Inflamed（13）四型（Figure 2I–K 的 n）。Methods 另做了留一交叉验证，这比多数单细胞/转录组亚型研究规范；但全文没有独立验证队列，也没有把分型与任何硬终点（无进展生存、总生存）连起来——作者在讨论里已经承认随访尚未成熟（"most patients in the current cohort have not yet reached recurrence endpoints"）。于是"分子亚型"目前的地位是：在一个 88 例的中国单一人群队列里，用 2000 个高变基因做无监督分割得到的四簇，附带几项临床横断面差异（Ki67、体积、囊性坏死）。它可以作为假说生成的起点，不足以支撑摘要中"four molecular subtypes … each associated with distinct clinical and biological characteristics"这种已成体系的表述，更不能被后续研究当作既定分类直接套用。

### 从"状态共存"到"状态演化"跨了一步

snRNA-seq 在 7 例、58,847 个核里定义出五个肿瘤细胞状态，随后用 RNA velocity 与拟时序把 SFT_Classical 放在起点（Figure 3E,F），讨论写"Classical state may represent a progenitor-like cell"。这一步依赖两个假设：核内未剪接/已剪接读段的比例能可靠估计速度，以及跨样本合并后的速度场具有生物学意义。snRNA-seq 的核内未剪接转录本本就稀少，速度估计对测序深度与基因选择敏感；而 7 例样本来自不同分级，合并前的批次与个体差异若未完全去除，速度场会把"样本间差异"读成"时间顺序"。文中没有给出速度基因数、也没有用谱系示踪或体外分化实验独立验证"Classical→其他状态"的方向。

### FER 被写成"核心驱动因子"，但全部证据在培养皿里

讨论的原话是"we established FER kinase as a core driver of CNS SFTs"，支撑是：FER 在原代 SFT 细胞中高表达（Supplemental Fig. 5I,J）、shRNA 敲低后活力/增殖/迁移/侵袭下降（Figure 5M–T）、p-ERK/p-AKT/p-FAK 下降（Figure 5V–X）、转录组显示细胞周期与 Rho 通路下调（Figure 5U）。全文没有任何体内实验：没有皮下或原位异种移植，没有 FER 抑制剂在动物中的疗效，没有 FER 敲低的在体成瘤实验。"driver"在肿瘤学里指推动肿瘤发生或维持的因果因素，仅凭体外敲低把它降级为"促进增殖与迁移的依赖基因"更准确。相应地，"therapeutic target"也只到"体外可干预"这一层，距离可给药的靶点还有选择性、在体暴露与毒性三道关。

### 12 例融合阴性样本的诊断依据没有交代

WGS 在 94 例中检出 NAB2-STAT6 融合 82 例（87.23%），RNA-seq 在 92 例中检出 86 例（93.48%）。也就是说，至少 8–12 例被纳入"确诊 SFT"却没有任何融合证据。WHO 分类把 NAB2-STAT6 融合视为 SFT 的定义性分子事件，融合阴性病例需要 STAT6 核表达免疫组化或其他证据支持；正文与 Methods 都没有报告 STAT6 IHC 结果，也没有说明这些病例是技术假阴性（FFPE 降解、融合断点位于内含子远端）还是诊断本身存疑。这一点影响的不只是融合频率，还影响到以融合亚型（RD-CCD1 与 RD-SH2）为自变量的全部分析。

### 横断面关联被写成通路驱动

"RTK 通路激活驱动 CNS SFT 进展"这一命题由三组横断面数据合成：RTK 突变比例随分级上升、p-ERK/p-S6/p-AKT 随分级上升、Grade 3 的转录组富集"cell surface tyrosine kinase activity"。三者方向一致，但没有时间序列、没有干预、没有配对的原发—复发样本对比。分级本身是按核分裂、坏死等形态学指标划分的，增殖活跃的肿瘤自然有更高的 RTK 信号，反向因果（增殖导致信号激活）同样能解释全部观察。作者在 Results 用"reflects the increasing proportion of RTK mutations"把蛋白层面与基因层面直接勾连，措辞上已经越过了数据。

### 微环境"简单"的判断依赖去卷积

TME 部分主要靠 BayesPrism、EPIC、MCP-counter 三种去卷积，再加 7 例 snRNA-seq 与 3（或 4、或 6）例空间数据。去卷积在免疫细胞稀少、基质丰富的间叶性肿瘤里误差较大，且三种算法给出的比例不能互相校验为"一致"——文中只说"Inflamed 与 Classical 相近、均高于 Neural-like"，没有给算法间一致性（如相关系数或 Bland–Altman）。"SFT 微环境比胶质母细胞瘤简单"这一比较也没有做同批次的对照分析，属于叙述性判断。

### 外推边界被低估

队列来自中国三家神经外科中心、标本采集集中在近两年、全部为 FFPE、全部为手术切除病例。这意味着：复发/转移灶、仅活检病例、接受过术前治疗（被排除）的病例都不在样本内，队列偏向可完整切除、病理资料齐全的病例。CNS SFT 只占原发中枢肿瘤不到 1%，189 例在国际上确实不算小，但单一人种、单一医疗体系、短期随访这三点决定了它的结论不能直接外推到欧美队列或晚期不可切除人群。文中把"largest primary SFT cell culture cohort to date"作为强度声明，这是数量上的事实，但 13 株原代细胞在遗传背景、传代状态与生长特性上差异极大，数量不等于代表性。

### 缺的关键对照使几句话无法成立

三处最要紧的缺口：其一，没有 FER 高/低表达与患者预后（PFS/OS）的关联分析，而这是"靶点"最基础的临床相关性证据；其二，没有 rescue 实验（shRNA 抗性 FER 回补）来排除 shRNA 的脱靶，两条 shRNA（shFER1、shFER2）并列只能部分缓解这一疑虑；其三，没有比较 FER 抑制与现有标准治疗（手术、放疗）在模型中的叠加效应，因此"providing more effective and safer treatment options"没有任何比较性数据。这三项都不难做，缺了它们，FER 的部分只能停在"有体外依赖性"。

DeepSeek
