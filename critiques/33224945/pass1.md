# IκBα 的翻译后修饰：研究现状（*Frontiers in Cell and Developmental Biology*，2020）
证据基础：全文（*Frontiers in Cell and Developmental Biology*，2020；DOI: 10.3389/fcell.2020.574706）

## 第一遍：研究方法与统计（证据收集与证据组织）

### 题为"现状"，却没有一节说明"现状"是从哪里取的

文章标题带"The State of the Art"，正文从 Introduction 直接进入"Cellular Localization and Molecular Structure"，全文不存在方法、检索策略或文献筛选段落。引用采用作者—年份制，正文可数到数十处独立引文，但没有任何一句交代这些文献的检索来源、时间窗与取舍标准。对一篇以"现状"为名的综述，这个缺口比一般叙述性综述更严重：读者被标题引导去相信这是一份该领域的完整盘点，而实际上没有任何机制保证某一类证据（例如阴性结果、未能重复的位点、相互冲突的激酶归属）被纳入。正文自身也承认存在未定论之处，例如 SUMO 化是否需要 E3 连接酶（"whether the E3 protein ligase is necessary for the SUMOylation of IκBα in vivo remains unclear"），但这类表述是随机出现的，不是系统筛查的结果。

### 五处"更多细节见参考文献"，把最硬的结构证据推出了正文

本文信息密度最高的部分是结构描述：N 端信号接收域的三段 α 螺旋、六个锚蛋白重复的紧密程度（AR3 最紧密、AR1 与 AR6 暴露于溶剂）、p65 NLS 中 Phe309 作为"按钮"嵌入 Phe77 与 Leu80 形成的"钮孔"、泛素连接酶 β-TrCP 的 WD40 沟槽与 degron 六个残基的接触。这些细节分别来自酰胺氢氘交换、核磁共振与晶体学。问题在于，作者在四个段落末尾连续使用同一种句式把这些细节的出处整体推走："The abovementioned detailed protein structure can be found in references (...)"（第 28、32 段）、"The abovementioned detailed structure can be found in references (...)"（第 34 段）、"More details can be found in reference (Yazdi et al., 2017)"（第 59 段）、"The abovementioned detailed protein structural information can be found in references (Pons et al., 2007; Kanarek et al., 2010)"（第 101 段）。综述的职责本应是把原始结构工作的条件（构建体、分辨率、突变体、物种）提炼给读者；用一句话把读者送回原文，等于把综述降级为索引。读者若真去查，会发现这些句子所概括的结论与原始文献之间的对应关系并未被作者核对过一遍。

### 位点清单散落三处，彼此不闭合

全文的核心数据结构是"IκBα 上有哪些修饰位点"，但这份清单被切成了三块。结构一节给出的是 Ser32、Ser36、Tyr42（磷酸化）、Lys21、Lys22（泛素化）、Lys21、Lys38（SUMO 化）、Cys186（谷胱甘肽化）、Asn210、Asn244（羟化），以及 PEST 域的 Ser283、Ser289、Ser293、Thr291、Thr299（第 26、28 段）。酪氨酸激酶一节又出现了 Tyr289 与 Tyr305（第 79 段），而这两个位点在前面的结构清单里没有位置——Ser289 与 Tyr289 是同一编号的不同残基，读者无法判断这是笔误还是两个独立位点。第四处补充出现在 SUMO 化一节："Lys38 as another SUMOylation site of IκBα"（第 112 段），可结构一节其实已列过 Lys38。一份位点清单如果在三处给出、且三处不完全重合，它就无法充当查询工具；而 Figure 1 的图注只说"S, Ser, serine; Y, Tyr, tyrosine"等缩略语，没有位点表，读者也无法用图来校正正文。

### 全文没有一张汇总表，位点—酶—效应无法交叉检索

九个章节按修饰类型分述：磷酸化（IKK、CK2、酪氨酸激酶三个亚节）、去磷酸化、泛素化与去泛素化、SUMO 化、谷胱甘肽化、羟化。每一节都以叙述方式给出"某激酶在某细胞系中磷酸化某位点，导致某表型"。读者若想知道"Tyr305 一共被哪些激酶报道过、在哪些细胞系、效应是稳定还是降解"，只能通读全文并自行拼接。文中确实有一处接近汇总的表述——"The tyrosine kinases c-Src, Lck, Syk or Btk are activated by many stimuli ... and phosphorylate IκBα at Tyr42, Tyr289 or Tyr305 residues"（第 79 段）——但这一句没有把激酶与位点一一对应，后文才分别交代 c-Src 对应 Tyr42、Btk 对应 Tyr305 与 Tyr289。对一个以"修饰位点"为组织轴心的主题，一张列出位点、修饰类型、催化酶、实验体系、效应方向的表，比九节叙述更能支撑"现状"这一承诺。

### 各节证据形态相差三个层级，叙述语速却完全一致

结构节的证据是体外物理化学测定（酰胺交换、8-苯胺基-1-萘磺酸结合、核磁共振、晶体衍射）；机制节的证据是细胞系中的过表达与敲低（COS7、U937、HeLa、Jurkat、KBM-5、293T、U2OS，以及小鼠骨髓巨噬细胞）；治疗节的证据是临床试验（硼替佐米、卡非佐米、伊沙佐米）与患者组织芯片。三类证据的推论半径完全不同：结构测定能确定接触残基，细胞系能确定必要性，临床试验能确定临床获益但几乎不能确定机制。本文用同一种平铺直叙把它们串起来，既没有在段落层面标注证据类型，也没有在章节之间作强度过渡。后果在治疗一节最明显：从"β-TrCP 识别 degron"直接过渡到"硼替佐米改善复发性多发性骨髓瘤结局"，中间没有一句说明这两类证据不可直接相加。

### 无法核实（需补充材料）

检索的数据库、检索式与时间窗；纳入文献的总数与筛选标准；Figure 1 至 Figure 4 的结构坐标来源（未见 PDB 编号）；Tyr289 与 Ser289 是否为同一残基；各细胞系实验的转染条件与对照；患者组织芯片的样本量与统计；临床试验的样本量与终点定义；参考文献条目（所据文本无参考文献表）。以上无法从所据文本核实。

DeepSeek
