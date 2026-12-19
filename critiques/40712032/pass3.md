# 人 iPSC 乳腺模型揭示 BRCA1 突变经 S100P 驱动的干性（*Science Advances*，2025）
证据基础：全文（*Science Advances*，2025；DOI: 10.1126/sciadv.adi2370，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 全文没有数据可得性声明，也没有任何登录号

正文的结构是 `MATERIALS AND METHODS` → `Supplementary Materials` → `## REFERENCES AND NOTES`，中间没有 `Data availability`、没有 `Acknowledgments`、没有 `Funding`、没有 `Author contributions`、也没有 `Competing interests`。本文产生了四类原始数据：分化时间序列的 mRNA-seq（`Fig. 3`）、五个分化阶段的 WES 与肿瘤 WES（`Fig. 4`）、一个单细胞文库（`fig. S2`）、以及 TCGA 与 cBioPortal 的再分析。这四类数据都没有存储库编号，也没有说明 cBioPortal 的查询版本与样本筛选条件。对于一份以"建立可复用模型"为卖点的研究，数据不可复现意味着别人无法把这套模型接过去用；对一份以公共数据库再分析支撑临床关联的研究，查询参数不写清楚意味着 `Fig. 7` 的每一个 P 值都无法重算。

### 病名与细胞名在同一篇里反复写错

`Fig. 2E` 的图注写"Representative images of actual tumors formed by MAB-231 and patient-derived iPSC-MC"，把 MDA-MB-231 写成 MAB-231；正文 `Fig. 2I` 一段写"the BRCA1-mutant iPSC-MCs-tumors lackedestrogen receptor (ER), progesterone receptor (PR), and human epidermal growth factor receptor 2 (HER2)"，"lacked"与"estrogen"粘成了一个词；同一段的"iPS-MCs"与全文的"iPSC-MCs"并存。方法部分写"Specific protein and marker expression was analyzed by immunostaining or immunohistochemistryas as previously described"，"immunohistochemistryas"是多打的字母，后面又跟一个"as"。这些不是排版层面可以忽略的小疵：MAB-231 出现在"哪些肿瘤被并排展示"的图注里，读者会误以为存在一个叫 MAB-231 的细胞系；而 iPSC-MC 与 iPS-MC 的混写会让检索与引用出现歧义。

### 关键序列与方法参数被推给补充表，但表号对不上

正文写"The specific qPCR primers targeting exogenous OCT4, SOX2, KLF4, and MYC are listed in table S2"，`RT-qPCR analysis` 又写"Primer sequences are listed in table S2"，`ChIP-qPCR` 写"Primers are listed in table S3"，CRISPR 部分写"Primers are listed in tables S1 and S4"。同一批引物被指向 S2、S3、S1、S4 四张不同的表，读者无法确定哪一张是最终版本。Cas9 编辑一节给了电转程序（"program B-16"）、RNP 用量（"3 μg of Guide-it Recombinant Cas9" 与 "0.4 μg of ... sgRNA"）、筛选浓度（"puromycin (0.5 μg/ml)"），这些是可复现性的加分项，但唯独缺 sgRNA 的靶序列本身；"0.4 μg of in vitro–transcripted single guide RNA"也没有给长度或化学修饰。CRISPR 校正只写"confirmed by genome sequencing (Fig. 2B)"，没有全基因组脱靶评估，也没有说明校正克隆是否经过单细胞克隆化。

### 统计小节与图注互相矛盾

`Standard statistical analysis` 写"Adjusted P values were determined using an unpaired Student's t test, unless otherwise stated"，而图注里反复出现"t test, one-tailed"（`Fig. 5L`、`Fig. 6K`、`Fig. 6M`）与"t test, two-tailed"并存，"unless otherwise stated"这句话承担了太多。同一小节写"Data are shown as mean ± SD or SEM"，但没有说明哪种图用 SD、哪种用 SEM；`Fig. 5F-G` 写"Error bars represent ±SD"，`Fig. 6H-I` 也写 ±SD，而 `Fig. 1E` 写"Error bars represent ±SD; t test, two-tailed"，全篇没有一处用 SEM，那么"or SEM"就是一句空话。软件版本只写"GraphPad Prism 6"，而流式分析写"FlowJo v.7.6"、单细胞写"Seurat (v4.0.5)"与"Cell Ranger (v3.0.2)"，版本给得不齐。

### 图注里的 P 值按"从左到右"排列，读者无从对应

`Fig. 6K` 的图注写"P values (left to right): P = 2.321 × 10−05, P = 0.00014, ..., P = 0.0023"，一共十六个值，按"从左到右"排序。这张图有四个基因（OCT4、NANOG、KLF4、c-MYC）与两个克隆（C1、C2），意味着每个基因克隆组合下还有多个比较；十六个 P 值与图上的柱子之间没有任何编号、字母或星号对应关系，读者只能靠数柱子去猜。`Fig. 6H-I` 同样写"P values (left to right): P = 0.0125, P = 0.0008, P = 0.0001, P = 0.0001, P = 0.0094, and P = 0.0205"，六个数对应四组之间的六次两两比较，却没有说明哪一对是哪一对。这种写法在数值上并无错误，但在可读性上等于让读者自己重建比较矩阵。

### 伦理只覆盖样本采集，未覆盖基因编辑与十岁供者

`Cell reprogramming with nonintegrating SeV` 一节写"The Medical Ethics Committee of Zhongshan School of Medicine of Sun Yat-sen University has approved the collection of samples from participants (SYSU-ZSMed-ETH-2021-090), from whom the informed consent of the study has been obtained"。这里有两个缺口。其一，供者中包含一位十岁女孩，"informed consent"对一个未成年人而言在伦理上应拆成监护人的知情同意与本人的赞同（assent），文中只有一句笼统的表述，没有说明监护人同意的取得方式。其二，对患者 iPSC 做 CRISPR-Cas9 基因校正属于人类生殖系以外但涉及人类多能干细胞的编辑操作，通常需要专门的干细胞研究监督委员会（ESCRO 或同等机构）审批，文中只有一份样本采集批号，没有覆盖编辑与后续成瘤实验的审批记录。动物方面给了 IACUC/2017-0081，并写"Animal study followed the main principle of Animals in Research: Reporting in vivo experiments"，提到 ARRIVE 却没有说明是否按清单报告。

### 二十种培养条件与十余株细胞，来源交代不完整

`Cell lines` 一节把 MDA-MB-231、乳腺成纤维细胞、MCF10A、H9 分别写成"gifts from S. Su at Sun Yat-sen University"、"from H.H.'s laboratory"、"from N.C.'s laboratory"，用姓名缩写指代实验室，没有给细胞株的鉴定信息（STR、支原体检测）与传代代数。正常乳腺组织来自"normal margin removed during breast cancer surgery for a female patient"，没有给年龄、月经状态、是否接受过新辅助治疗，也没有说明这份组织与 iPSC 供者是否为同一人。若原代乳腺细胞与 iPSC 来自不同个体，`Fig. 1C-D` 与 `Fig. 1I` 中"iPSC-MCs 与原代 MC 相似"的比较就掺入了供者间差异。培养基配方写得相当细（如 MCF10A 的六个添加成分与浓度），这部分是本文方法学上最扎实的一段，也正因如此，细胞来源与鉴定的缺失显得更刺眼。

## 版本与同行评审状态

本文文本取自 PMC 正文 HTML，没有页码、没有期刊页眉页脚，也没有出版方的分栏与图版位置信息，因此无法从版式判断这是出版方定稿还是接收稿。正文没有 `Peer review` 小节，文末直接进入 `## REFERENCES AND NOTES`，期刊采用开放评审、单盲还是双盲，文本中没有任何交代。正文未见预印本、勘误、更正或版本更新声明；由于全文缺少致谢、资助与利益冲突小节，也无法从这些部分推断评审过程中是否有过补充。元数据没有 peer_reviewed 记录，也没有随文附出的评审报告，故评审意见是否公开、审稿人是否要求过补充实验，均无法核实。

DeepSeek
