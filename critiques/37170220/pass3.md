# 氧化应激基因表达、DNA 甲基化与肠道菌群互作触发克罗恩病：多组学孟德尔随机化研究（*BMC Medicine*，2023）
证据基础：全文（*BMC Medicine*，2023；DOI: 10.1186/s12916-023-02878-8）

## 第三遍：写作、报告规范与可复现性

### 同一条菌群通路在正文与图注里有两个拼法

正文写"creatinine degradation (CRNFORCAT.PWY; PPH4 = 0.94)"，补充图 S2 的图注写"MUC1–CARNFORCAT.PWY"；同一处图注还把 myo-inositol 降解通路写成"PWWY.7237"，正文是"PWY.7237"。通路编号是本文菌群侧结论的唯一标识符，拼错一位就无法在 MetaCyc 里检索到对应条目。此外正文用"PWY0.845"、图注用"PWY.0845"，同一通路两种写法并存。这类不一致不影响结论方向，但它让"可核对"变成一件需要读者自行猜测的事。

### 细胞类型的计数：方法说七个组织、二十三类，图注说七十七类

Methods 写"Among 126 general cell types from 111 tissues, we focused on cell types present in the intestine, which resulted in seven tissues and 23 general cell types"。Fig. 2B 的图注写"Dots represent 77 small intestine and colon cell types annotated by 23 general classifications"。23 与 77 是层级关系还是口径差异，图注没有交代；正文随后又写"among the 23 general cell classifications"。对一张只用来支持"氧化应激差异基因富集于肠上皮细胞（FDR = 0.002）"的图，这处含糊会直接影响读者判断 FDR 是对多少个检验校正后的结果。

### 数字精度的分配与结论的重要性不成比例

甲基化位点的染色质注释给出 FDR = 1.65×10⁻¹⁶、1.94×10⁻¹⁵、4.79×10⁻¹²，精确到三位有效数字；而真正承载结论的验证相关写"beta = −0.093; P = 0.05"与"beta = −0.012; P = 0.039"，前者恰在阈值上，后者效应量在小数点后第三位。同一个 P 值在正文里既写成"P = 0.05"又被描述为"a negative correlation ... was observed"，读者无法判断它是 0.0499 还是 0.0501。摘要里的"88.79%"给到两位小数，讨论里同一件事写成"over 80%"，两种精度在同一篇里并存。

### 数据与代码：脚本与宏基因组公开，肠道转录组只"按合理请求"

可复现性做得好的部分写在 Availability of data and materials：SMR 与 MeCS 的工具地址、分析脚本的 GitHub 仓库、六套 GEO 数据集的入口、CD GWAS 的 Sanger FTP 路径、eQTLGen 与 mQTL 汇总数据、GTEx 与 1000IBD 的 EGA 编号、DMP 的入口，以及 FAH-SYS 宏基因组的 BioProject PRJNA793776。缺口在同一句的后半段："Raw intestinal RNA-seq data are available from the corresponding authors upon reasonable request."同一队列的两类组学，一类入库、一类靠请求，意味着验证队列的差异表达与相关分析无法被第三方完整重算。

### 伦理与知情同意只覆盖了自有队列

Declarations 写"This study was approved by the Medical Ethics Committee of the First Affiliated Hospital of Sun Yat-sen University (Application ID: [2016] 113)"，并写明 FAH-SYS 队列全部参与者签署知情同意。这一条对本队列是充分的。但六套公共数据集与四个 QTL 资源（eQTLGen、Brisbane、Lothian、DMP）的二次使用条件、以及 1000IBD 的 EGA 受控访问协议，正文没有一句说明；对有受控访问数据的再分析，这属于应当在方法里交代的部分。

### 报告规范：没有 STROBE 类声明，结论链条压在十四张附表上

全文的关键判定（异质性、HEIDI、共定位、通路丰度推算、验证相关）几乎全部落在 Additional file 2 的 Table S1–S14 与两张补充图里，正文只给汇总数字。这在版面受限的期刊里常见，但本文没有声明遵循任何观察性研究或遗传学研究的报告规范（如 STROBE、STREGA），也没有在正文给出遗传工具的数量、强度（F 统计量）与弱工具偏倚评估。对一篇以"因果"为卖点的汇总数据孟德尔随机化研究，工具强度是必须报告的项。

### 数据、材料与伦理披露

公开层面本文属于本批次里较完整的一类：工具、脚本、公共数据入口、自有宏基因组原始数据、十四张附表与两张补充图都给了指向，队列来源、纳排（treatment-naïve）、伦理批号与知情同意也写得具体。缺口集中在两点：肠道 RNA-seq 原始数据仅承诺"按合理请求"提供，使验证队列不能被完整复算；公共与受控数据集的二次使用授权未在方法中说明。此外，正文没有报告遗传工具强度与弱工具偏倚，也没有报告任何一张附表之外的敏感性分析。

### 无法核实（需补充材料）

六套 GEO 数据集的样本量与平台构成；固定效应模型的异质性统计量；Table S5–S7 中逐基因的 HEIDI 与 Q 值；通路丰度的推算参数；Table S12 中队列的人口学构成；Table S14 中五对相关分析的完整系数与校正方式；1000IBD 的 EGA 数据使用协议；肠道 RNA-seq 数据实际可否获取——以上均无法从所据文本核实。

## 版本与同行评审状态

本文在本库以出版方开放获取版本的全文形态收录，文本头给出期刊、卷期页码（21:179）与 DOI，未记录 PMID 与 PUBLICATION TYPES，所据文本也未保留投稿与接收日期。本库元数据不含 peer_reviewed 字段，也未记录评审类型（单盲/双盲/开放评审）、审稿报告是否公开，以及是否存在预印本、AOP 版本或后续更正。因此本文写作与报告层面的判断只能按"已发表版本"对待，无法与评审过程中的版本比对。

DeepSeek
