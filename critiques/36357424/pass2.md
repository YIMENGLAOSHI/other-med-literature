# 乳腺癌原发灶与配对转移淋巴结肿瘤的单细胞图谱（*Nature Communications*，2022）
证据基础：全文（*Nature Communications*，2022；DOI: 10.1038/s41467-022-34581-2）

## 第二遍：证据强度、偏倚与结论边界

### PLA2G2A+ CAF 这条主发现，落在 3 例 HER2+ 病人身上

取材信息写得很清楚：8 位初治女性、浸润性导管癌伴淋巴结转移，5 例腔面型、3 例 HER2 过表达。CAF 亚型与分子亚型的关联（Fig. 6b、6c）因此是 3 例对 5 例的比较；讨论中的推论也建立在这个数字上——"they were not present in the LNMT of patients with luminal breast cancer"，这是一个基于个位数样本的零计数陈述，而在测序深度有限的条件下，"未检出"与"不存在"本就不可区分。

唯一的旁证是免疫组化：腔面型 20 例、HER2+ 21 例，两组 PLA2G2A 评分有差异（Fig. 6i）。这确实把样本量从个位数抬到了 41 例，但它换掉的是测量方式——组织染色评分替代单细胞比例，且未说明评分者是否盲法、评分标准与阳性阈值。两套证据各自成立，却不能互相补足：前者证明该亚型细胞在测序样本中的相对丰度，后者证明蛋白在更大人群中的组间差异，二者都无法单独支撑"PLA2G2A+ CAF 决定 HER2+ 乳腺癌的免疫浸润"这一因果句。

### r = 0.41 被叙述为 "highly correlated"，且未控制肿瘤纯度

正文写"PLA2G2A, which is exclusively expressed in PLA2G2A+ CAFs, was highly expressed in HER2+ patients and highly correlated with the immune cell marker CD3E in the TCGA-BRCA dataset"，而 Fig. 6g 标注的相关系数是 R = 0.41。0.41 属于中等强度相关，用"highly correlated"描述是量级上的放大。同一段还写 PLA2G2A 与 PTPRC、CD79A、CD8A 正相关（Supplementary Fig. 6d），四组相关方向一致。

更关键的是未控变量。TCGA 是块状组织表达数据，一个成纤维细胞基因与一组免疫细胞标志物的正相关，最直接的竞争解释是肿瘤纯度／间质—免疫细胞含量比：间质多、免疫多的样本，两者同时偏高。本文没有用 ESTIMATE、ABSOLUTE 或病理纯度估计做偏相关或回归校正，也没有做多重免疫荧光的空间共定位计数（Fig. 6j、6k 只有代表性图像，n = 3 次独立重复）。因此这条相关性只能说明"两者在样本层面同向"，不能说明"CAF 招募了免疫细胞"。

### 横断面数据被写成 "induced" 与 "promoting"

讨论开头写"We found that the TME induced the transformation of CXCL11+ macrophages with the manifestation of M1-like macrophages into SPP1+ macrophages with a higher M2 signature, promoting cancer progression."这里有两个因果动词，而支撑它们的是同一时点的两种巨噬细胞亚群并存。没有任何谱系追踪、没有体外极化实验、没有时间序列；而且正文紧接着写道 M1／M2 两类巨噬细胞的比例在 PT 与 LNMT 之间"no difference"（Supplementary Fig. 5f, g）。既无转变的直接观测，又无比例变化，转变本身就是一个未被测量的过程。

同样的写法出现在多处："suggesting activation of IFN-γ signaling in PTs"（依据是 IFI27、IFITM1、IFI44L 三个干扰素刺激基因在 PT 更高），"indicating distinct microenvironments ... that could influence tumor cell survival"（依据是 CCL8 差异）。转录本高低与通路活性之间隔着一层，本文一律以"suggesting/indicating"带过。

### 抗原提呈结论落在 5 例中的 4 例

恶性细胞比较的样本经过筛选后只剩 5 例，作者的诚实之处在于写出了过程与限度："Few significant genes are shared across patients"，随后用 5 例的 GSEA 归一化富集分数取均值，按"共享病人数"与"NES 均值"排序，取前十条通路，其中 4 条与抗原提呈有关，且在"4 of 5 patients"中富集。也就是说，主结论的强度是"五分之四"。

个体层面只详细展示了患者 8（CD74、HLA-DRA、B2M 下调）与患者 5（HLA-B、HLA-C 下调）。这两例的 MHC I 与 MHC II 表现并不一致（患者 8 两类都降，患者 5 只有 MHC I 降），而正文未把这一个体异质性纳入结论句。此外，全部证据都在 mRNA 层面：没有 HLA I 类分子的表面流式或免疫组化，也没有证明抗原提呈下降导致 T 细胞识别减弱的共培养实验。"immune evasive mechanism"因此是一个未被功能验证的推断。

### 没有一项实验证明"转移灶更利于肿瘤存活"

引言与讨论都把落点放在生存优势上："the microenvironment of metastatic LNs is more conducive to tumor cell survival than is that of tumors in situ due to the lower immune cell activity of metastatic LNs"，"these findings may help us understand why the tumor cells are easy to survive in LN"。

但全文没有任何一项功能读出：没有离体共培养、没有 T 细胞杀伤实验、没有把 PT 与 LNMT 来源的 T 细胞做杀伤能力对比，也没有动物实验。所谓"免疫活性更低"，测得的是转录本层面的激活评分、耗竭标志物与克隆扩增指数。这些都是合理的替代指标，但它们与"肿瘤细胞更容易存活"之间还隔着杀伤实验这一步。以替代终点直接陈述硬终点，是本文最需要限定的地方。

### "首次"与"众所周知"同时出现

讨论中写"an analysis of the metastatic LN microenvironment in breast cancer at the single-cell level has not yet been reported"，把新颖性定位在"转移淋巴结微环境的单细胞图谱"；同一段落紧接着写"Although it is well known that CD8 T cells in PTs have higher activation than those in LNMTs"，即本文最主要的表型方向被认为是已知的。两句并列时，读者难以判断本文的增量究竟在"首次绘制"还是在"首次解释"。

而"首次"本身也需要限定：文中确实引用了同领域既有的乳腺癌单细胞研究（[12] 及讨论中的 [38–40]），并说明它们集中于原发灶、癌旁、外周血与正常淋巴结。这一区分是成立的，但它属于"首次覆盖某一组织"，不等于"首次发现某一现象"，两者在摘要的措辞（"Here, we generate single-cell maps"）中被混在了一起。

### 无法核实（需补充材料）

8 例病人的分子分型判定依据（免疫组化还是 PAM50）；IHC 评分者盲法与阳性阈值；TCGA 相关分析是否做过纯度校正；巨噬细胞亚群转变的时间或谱系证据；抗原提呈差异的蛋白层面验证；T 细胞杀伤或共培养实验；"首次"claim 所依据的检索范围与时间点；THP-1 实验的阴性对照（如热变性 PLA2G2A 或无关蛋白）——正文与可见材料均未提供，本批判无法核实。

DeepSeek
