# 外周蛋白经重编程 CD44 低表达细胞为 CD44 高表达肝祖细胞减轻肝纤维化（*Cellular and Molecular Gastroenterology and Hepatology*，2025）
证据基础：全文（*Cellular and Molecular Gastroenterology and Hepatology*，2025；DOI: 10.1016/j.jcmgh.2025.101498，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 结果节的平台描述与方法节不是同一个技术

Results 的段落写「PPL+ cells from mice with CCl₄-induced liver fibrosis were isolated and purified by fluorescence-activated cell sorting and processed by inDrop for scRNA-seq」，Methods 的「Preprocessing of scRNA-seq Data」却写「we aligned reads to the human genome (GRCh38) using CellRanger (v3.0.0)」。inDrop 是液滴条形码建库体系，CellRanger 是 10x Genomics 的专用流程；两者不通用。同节前一句又说比对对象是小鼠肝纤维化样本。三个陈述（inDrop、CellRanger、GRCh38）两两冲突，而图注写的是「scRNA-seq analysis and t-SNE visualization」。读者按方法节复现时，无法确定该用哪套流程、哪个参考基因组。这一条不需要任何专业判断就能核对，属于必须在校样阶段解决却被留在出版版里的错误。

### 把单细胞转录组说成了染色质可及性

Fig. 9B 的图注原文是「Dot plot of the standardized accessibility of the marker genes in each of the 4 clusters. For each gene, the minimum value of its accessibility is subtracted, and the result is divided by the maximum value of its accessibility. The dot size indicates the percentage of cells in each cluster in which the gene of interest is accessible」。accessibility 一词属于 ATAC 或 scATAC-seq 的术语，而本文做的是 scRNA-seq 表达量。图注在两个句子里连用三次 accessibility 来解释一个表达量点图，且在 Fig. 9 的定义句中承担着「簇身份如何被判定」的功能。图注是判定细胞类型的唯一书面依据，术语错位会让读者误以为存在一层表观遗传数据，而全文没有任何 ATAC 实验。

### 缺少数据可得性、资助、利益冲突与作者贡献四节

本文正文从 Abstract 一直到「Statistical Analyses」，紧接就是 References；在这份 PMC 正文 HTML 中，没有 Data availability、Funding、Competing interests、Author contributions 这四个在同类期刊里几乎必备的小节。对一篇包含自产 scRNA-seq、RNA 测序与多组动物实验的论文，缺少数据可得性声明意味着 1486 个细胞与 15,848 个细胞的矩阵、以及 RNA-seq 的原始计数无可追溯的入口；缺少资助与利益冲突声明意味着读者无法评估腺病毒载体与质粒供应商（Hanheng Biotechnology、ScienCell）与作者之间是否存在需要披露的关系。这些不是格式洁癖，它们直接决定第三方能否复核与能否信任。

### 伦理一节只覆盖了动物，人的部分没有知情同意

「Ethics」一节对动物写得很完整：批准号 SYXK（Guangdong）2015-0107、遵循国家实验动物指南、8–12 周龄雄性 C57BL/6。对人的部分只有一句「The study was approved by the ethics committee of this institution (approval number [2022]003)」，随后用括号提示患者信息见 Supplementary Table 1。全文没有出现 informed consent 或豁免的表述，也没有说明石蜡组织与血清是前瞻采集还是剩余标本回溯使用。对于使用人肝组织与血清、并做原位杂交与免疫荧光的研究，知情同意的方式（书面、口头、豁免）是伦理审查的核心项，缺这一句就无法判断合规性。

### 图注没有承担自明性：误差棒、检验与 n 分散在三处

以 Fig. 3 为例，图注逐面板说明了示意图、qPCR、ALT/AST、染色与 Western blot，并在末尾统一写「Data were reported as mean ± standard error of the mean. ∗P < .05; ∗∗P < .01; ∗∗∗P < .001」，但每个面板的具体检验（t 检验还是 ANOVA 加 Dunnett）、比较的对象（Ad-PPL 对 Ad-NC，还是各自对正常）都未标注。Fig. 11 同样在末尾统一给出星号legend，却未说明三组之间两两比较用了什么方法。定量方法倒是有值得肯定的细节——「For each mouse, 3 liver sections were stained in batches and pictures from 6 random fields per section were captured and quantified blind using Image J」——但「random fields」如何随机化、以视野还是以动物为统计单位（n = 5 只还是 90 个视野），图注与统计节都没有交代，而这直接决定 P 值的可信度。

### 标题与摘要的动词层级高于正文能支撑的层级

标题「Periplakin Attenuates Liver Fibrosis via Reprogramming CD44Low Cells into CD44High Liver Progenitor Cells」包含两个断言：减轻纤维化（有 Ad-PPL 的三套模型支撑，相对扎实）与「经重编程……」（依赖伪时间与两个时点的免疫荧光）。摘要进一步写「These findings demonstrate that PPL+CD44Low cells can be reprogrammed」，把途径固定为唯一解释。正文对应段落使用的动词则谨慎得多：「trajectory analysis showed that PPL+ cells undergo a gradual reverse differentiation」「These results suggest that PPL overexpression promotes the expansion of LPCs by facilitating the transformation」。同一项发现，标题用 via、摘要用 demonstrate、正文用 suggest，三级强度不一致。对于一篇会被用于靶点筛选的论文，标题里的 via 是最容易被引用走的部分。

### 缩略语与命名在首次出现处不统一

CD44 的高低表达在文中先后写作 CD44Low、Cd44Low、CD44-low、Cd44-low（图注、正文与摘要混用），PPL+ 与 PPL-positive 亦混用；「bipotent BECs」「proliferating BECs」「LPCs」三个簇名在 Fig. 9 的图注与正文之间的对应关系靠读者自行拼接；「reverse-differentiate」「redifferentiate」「reprogram」三个词被当作同义词交替使用，而它们在发育生物学里指向不同的机制强度。术语的不稳定在方法学论文里会造成实际误解：读者无法确定「redifferentiation」是否等同于「转分化」，而这正是本文最核心的主张。

## 版本与同行评审状态

本文所据文本为 PMC 正文 HTML，不含页码、期刊页眉页脚与版式信息，因此无法从版式判断其为出版方定稿还是接收稿。元数据中没有 peer_reviewed 字段，正文亦未交代期刊采用何种同行评审模式；*Cellular and Molecular Gastroenterology and Hepatology* 是否公开评审记录，文本内没有任何提示。全文未提及预印本、勘误、更正或版本更新，是否存在早期版本无法核实。可确认的一点是：文中同时存在 inDrop 与 CellRanger、GRCh38 与小鼠样本、十一簇与十二个簇名这三组内部矛盾，若出版版未修正，则说明校对未覆盖方法节；若已修正，则本批判所据文本为较早版本。此点只能标注为无法核实。

DeepSeek
