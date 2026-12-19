# 多组学与单细胞分析鉴定动脉粥样硬化中的焦亡相关基因与亚型（*Scientific Reports*，2025）
证据基础：全文（*Scientific Reports*，2025；DOI: 10.1038/s41598-025-04398-2，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 36 个交集基因相对随机期望只有约 1.5 倍富集，这一步几乎是必然发生的

「Identification of PRGs in AS」一节的两个数字是：GSE100927 里检出 554 个差异基因（408 上调、146 下调），与预先定义的焦亡基因集取交集得到 36 个；方法节交代该基因集「curated from GeneCards ... a total of 886 PRGs」。

有了这三个数就可以做一个本文没有做的验算。若差异基因与焦亡基因集相互独立，随机重叠数的期望约为 554 × 886 ÷ N，N 取芯片可检测基因数的常见量级两万，期望约 24.5 个。实际观察到 36 个，约为期望的 1.5 倍。这个量级的富集在超几何检验下往往刚过 0.05，远不足以支撑「这些基因就是 AS 的焦亡驱动因子」的叙事。作者没有报告富集倍数、没有报告超几何 p 值，也没有做随机基因集置换对照——而这三者是「交集法」最基本的自证手段。缺少它们，36 这个数字看起来像筛选的结果，实际上可能只是两个大集合的机械重叠：554 个差异基因里本来就混着大量炎症相关基因，886 个焦亡基因里也本来就包含 TNF、IL1B、CASP1 这些在任何炎症语境下都会出现的名字。

### 「886 个焦亡相关基因」这个集合的边界等于没有边界

GeneCards 是一个以关键词检索为核心的综合性人类基因数据库，其条目按相关性评分排序，包含大量仅在某篇文献中被提及一次的基因。方法节只写「Data related to pyroptosis were curated from GeneCards (https://www.genecards.org/), and a total of 886 PRGs were identified」，没有给出检索词、相关性评分阈值、是否人工核对、是否排除间接提及。

886 这个规模本身就说明问题：核心焦亡机器（NLRP3、AIM2、PYCARD、CASP1、CASP4/5、GSDMD、IL1B、IL18）不过十余个，扩到 886 意味着集合里绝大部分是「与焦亡有某种文献关联」的基因。用这样一个宽集合做交集，得到的 36 个基因在功能上必然偏向泛炎症通路，而不是焦亡本身。这正好解释了富集结果：GO 条目落在「regulation of inflammatory response」「IL-1β production」，KEGG 落在「NOD-like receptor signaling pathway」「Toll-like receptor signaling」——这些是炎症的一般特征，不是焦亡的特异特征。全文从未做过一次能把焦亡与一般炎症区分开的检验，例如比较焦亡基因集与随机炎症基因集在同一批差异基因上的富集程度。

### 外部队列换了问题，「诊断价值」的验证对象其实是斑块稳定性

GSE120521 被描述为「RNA-seq data from carotid artery plaques of four patients, which were used for independent validation of candidate genes identified in the GSE100927 discovery phase」。而结果节的用法是：「violin plots revealed significant expression differences of TREM2, MMP9, and CASP1 between stable and unstable regions of human atherosclerotic plaques (Fig. 3B). ROC curve analysis in this external dataset confirmed that these genes also exhibited high AUC values, supporting their potential as diagnostic biomarkers (Fig. 3C).」

稳定区与不稳定区的比较，回答的是「同一患者的斑块内部异质性」，与「AS 患者与健康人之间的区分」是两个不同的问题：前者所有样本都是病人，没有对照，AUC 的分母里没有健康人；后者才是诊断。把前者得到的 AUC 写成「supporting their potential as diagnostic biomarkers」，是把一个内部对比偷换成疾病诊断。而且这一比较只有四例患者，同一位患者的多个取样点在统计上不独立，文中没有任何混合效应或聚类校正，等同于把组织切片当独立样本，人为放大自由度。

### 五个「核心基因」里有一个方向是反的，作者没有处理这个矛盾

「Single-cell transcriptomic analysis reveals cell-type-specific expression patterns of PRGs」一节的原句是：「We found that TREM2, MMP9, IL1B, and CASP1 were significantly upregulated in AC samples, while, TNF was higher in PA samples.」AC 是动脉粥样硬化核心，PA 是患者配对的正常动脉组织。也就是说，在单细胞层面，TNF 在病变核心反而更低，与其余四个基因方向相反。

TNF 却仍然是五个核心基因之一，摘要也把它列为「key regulators」。这个矛盾在讨论中没有被提及一句。如果 TNF 在斑块核心下调，那么由 TREM2、TNF、MMP9、IL1B、CASP1 组成的「诊断特征」在生物学上就不是一个同向协同的模块，而是一个混杂方向的组合；用它做诊断评分时，TNF 的贡献方向与其他四个相反，解读会完全不同。这不是可以留给读者自行发现的小问题——它直接决定了「五基因特征」是否构成一个有意义的整体。

### 亚型被称为「巨噬细胞焦亡升高」，但焦亡在人类数据里从未被测量

摘要写「Cluster 2 characterized by elevated macrophage pyroptosis and a pro-inflammatory immune microenvironment」。支撑这一句的证据是：五个基因在 Cluster 2 中更高、CIBERSORT 显示 M0 巨噬细胞与 CD8+ T、Tfh、γδ T、活化肥大细胞比例更高、以及这些基因与 M0 巨噬细胞的相关性（Fig. 4F）。

这些全是表达量与去卷积比例，没有任何一项是焦亡的测量：没有 GSDMD 剪切、没有 caspase-1 活性、没有 IL-1β/IL-18 分泌、没有 LDH 释放、没有细胞形态学。转录组能提示「与焦亡相关的基因表达更高」，不能提示「焦亡水平更高」；而「macrophage pyroptosis elevated」是一个细胞死亡表型的断言。CIBERSORT 的去卷积本身还有一层不确定性——它用 22 种免疫细胞的参考矩阵拟合混合信号，在斑块这种高度异质、含大量平滑肌与细胞外基质的组织里，拟合残差往往很大，而文中没有报告任何拟合优度或置换 p 值。

### TREM2 的「双重角色」是讨论里的调和叙事，实验只支持一个方向

讨论节用了一整段处理一个张力：既有文献说 TREM2 通过 AKT/mTOR 支持巨噬细胞存活、促进胞葬、稳定斑块，而本文数据说 TREM2 在不稳定斑块中升高。作者的措辞是「we believe this apparent discrepancy reflects the context-dependent, stage-specific, and microenvironment-sensitive nature of TREM2's function」「we hypothesize that the elevated expression of TREM2 in unstable plaques may not indicate a purely protective role」。

这是解释，不是证据。要区分「TREM2 有害」与「TREM2 是代偿性升高」，需要的是分期实验：在早期斑块与晚期斑块分别做敲低或过表达，观察坏死核心面积与纤维帽厚度的变化。本文的实验只有一条线：ox-LDL 负荷的 THP-1 细胞里敲低 TREM2，看到脂滴减少、焦亡标志物下降。这个结果与「TREM2 促进泡沫细胞形成与焦亡」一致，但与「TREM2 保护斑块稳定性」并不矛盾——两者可以在不同细胞状态、不同阶段同时成立。作者把单向的体外结果与讨论中的双向叙事并列，最终摘要写成「TREM2's dual role in promoting macrophage lipid accumulation and pyroptosis」，这里的「dual」实际指两个功能（脂质蓄积与焦亡），却在读者心中与前面「保护 vs 有害」的双重角色混在一起。

### 公共数据二次分析缺少所有能约束混杂的变量

三套数据分别来自颈动脉、股动脉与膝下动脉的混合组织（GSE100927），四例斑块的分区取样（GSE120521），三例患者的钙化斑块（GSE159677）。方法节对这些差异的处理只有一句「All datasets were preprocessed to remove batch effects using the 'sva' R package」。

问题有两层。其一是 sva/ComBat 需要明确的批次变量，而本文是三套独立数据分别分析，跨数据集从未合并，那么「去除批次效应」到底去的是哪一批？如果是在单一数据集内部运行，它会把真实的生物学分层（比如不同动脉床的差异）当作批次削掉。其二是所有临床变量都缺失：没有年龄、性别、血脂、糖尿病、用药（他汀是极强的转录组调节因素）、斑块分期（AHA 分型）。在这种条件下把样本二分并命名为「亚型」，无法排除分组其实对应的是取材部位或他汀使用史。

### 无法核实（需补充材料）

554 个差异基因与 886 个 PRG 的超几何检验 p 值与富集倍数；随机基因集置换的结果；GeneCards 的检索词与相关性评分阈值；五基因特征在 GSE100927 上的 AUC 数值与置信区间；GSE120521 中四位患者的取样点数与配对结构；TNF 方向相反这一现象的处理依据；CIBERSORT 的拟合优度与置换 p 值；两个亚型在独立队列中的可重复性；各队列的年龄、性别、血脂与用药分布。以上信息在正文与可见补充材料中均未给出，本批判无法核实。
DeepSeek
