# 固有淋巴细胞与辅助性 T 细胞由不同的调控机器支撑各自染色质景观（*Frontiers in Immunology*，2023）
证据基础：全文（*Frontiers in Immunology*，2023；DOI: 10.3389/fimmu.2023.1271879）

## 第二遍：从"基序富集"到"调控机器"的距离

### 富集的基序不等于活跃的转录因子

摘要的落点是 "ILCs are under stronger regulation by multiple transcription factors, including RORα, GATA3, and NF-κB. Otherwise, Th cells are under stronger regulation by AP-1"。支撑这句话的是 HOMER 对 OCR 序列做的基序富集。基序富集只说明某段 DNA 序列在开放区域里出现得更频繁，它既不能区分该位点是否被对应蛋白占据，也不能区分占据后是激活还是抑制。要支撑"更强的调控"，至少需要三类证据之一：转录因子自身的表达与核转位、footprinting 或 ChIP-seq 的占据、以及 Perturb-seq/CRISPR 删除该基序后的表达变化。本文三类都没有。RORα、GATA3、RORγt 是 ILC 领域公认的核心因子，本文的结果与既有知识一致，这既是可靠性的一面，也意味着它不是独立发现。

### 启动子近端的结论可能来自检出门槛

ILC 基因集相关的开放区域"倾向分布在 TSS 附近"，这是本文的第二条主结论。开放区域由 MACS2 在 DNase-seq 上调用，启动子区的信号强度通常比远端增强子高一个量级，因此同样的测序深度与 FDR 下，远端区域更容易漏检。若某些亚组的 DNase-seq 文库更深，其远端 OCR 就更多，PCA 或比例比较就会显示"该亚组远端调控更丰富"。作者没有报告各样本的 OCR 总数、文库深度与 TSS 距离分布的归一化方式，也没有把深度作为协变量。一个更稳的做法是把各样本 OCR 下采样到同一数量后重算 TSS 距离分布，或者用固定长度的滑动窗口统计信号，而不是依赖 peak calling 的结果。

### 表达与可及性来自两套完全不同的数据

表达谱整合了 52 项研究的 294 个样本，可及性只来自 SRP315389 一套 DNase-seq 与 SRP069783 一套 ATAC-seq。把这两者放在一起谈"concordant OCRs"（一致开放区域），前提是两套数据的细胞状态可比。不同实验室的分选方案、刺激条件、测序平台都会改变染色质景观，而文中没有对 DNase 与 RNA 样本做任何配对或匹配说明。所谓"一致"，实际含义是"在 A 数据里开放、在 B 数据里表达高"，两者之间的批次差异没有被估计。要排除这一层，需要在同一批分选细胞上同时做 RNA-seq 与 ATAC-seq，或用已发表的配对多组学数据交叉检验。

### 基因集是先有的，功能注释是后加的

ILC 基因集与 Th 基因集来自差异表达，随后用 GO 富集赋予含义（细胞毒性、细胞因子产生等），再据此讨论"功能相似而调控不同"。这一顺序本身没有问题，但 GO 富集是对已知注释的再排列，不能产生新功能信息。作者在讨论里把基因集称为"fundamental distinctions"，而实际上它们是"在这批数据里区分度最高的基因"，两者不是同一件事：区分度高可能源于批次、也可能源于谱系，本文的批次处理恰恰是最薄弱的一环。

### 体内验证的范围有限

讨论写 "our defined ILC geneset and Th geneset still represent difference between ILC and Th subsets in vivo"，依据是 SRP060453、SRP069783、SRP337230 三套体内数据。这三套数据覆盖的组织与亚群有限，且没有给出体内数据中基因集区分度的定量指标（如 AUC、分类准确率、效应量），只以图形呈现。以"体内仍然成立"作为对体外/体内混杂的反驳，需要给出与体外数据同等的统计强度，否则只是把同一批方法用在另一批数据上。

### 结论可以走到哪一步

以本文证据，可以说：在 294 个 bulk 样本中，ILC 与 Th 的转录组可由两组基因集区分；与这些基因集相关的开放区域在基序组成上存在差异，ILC 相关区域更靠近 TSS。不能说的是：ILC 由 RORα/GATA3/NF-κB"更强调控"、Th 由 AP-1"更强调控"；也不能说这种差异解释了 ILC 与 Th 的功能分工。前者需要占据或扰动证据，后者需要功能实验。摘要末句 "provide a comprehensive understanding of the unique roles played by each cell type" 超出了纯计算再分析所能承担的范围。

DeepSeek
