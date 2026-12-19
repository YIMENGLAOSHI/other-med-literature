# 外周蛋白经重编程 CD44 低表达细胞为 CD44 高表达肝祖细胞减轻肝纤维化（*Cellular and Molecular Gastroenterology and Hepatology*，2025）
证据基础：全文（*Cellular and Molecular Gastroenterology and Hepatology*，2025；DOI: 10.1016/j.jcmgh.2025.101498，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 同一张图里人的样本数有两套，且没有说明为什么砍掉一半

Fig. 1 图注对 B 面板的说明是「The qPCR-based analysis of human Ppl mRNA in patients with fibrosis (n = 28) and control subjects (n = 13). The expression of PPL in patients with liver fibrosis (n = 13) and control subjects (n = 13) was detected by enzyme-linked immunosorbent assay」。同一个图注里，纤维化患者的 qPCR 用了 28 例，ELISA 只用了 13 例，对照组则始终是 13 例。读者由此无法判断：28 例中另外 15 例为何未进入蛋白层面，是血清不足、溶血、还是结果不合预期；两组在 qPCR 层面的样本量不对等（28 对 13）又会把组间方差差异带进 t 检验。方法学的「Ethics」一节只说组织、RNA 与血清来自就诊患者并列出 Supplementary Table 1，没有交代连续入组还是便利抽样、有无病因与分期分层、年龄性别是否匹配。一篇以「人—鼠一致」立论的论文，其人类部分的抽样过程在这里是空白的。

### 用胞内抗原分选活细胞，随后又培养和移植，这一步没有交代可行性

「Isolation and Transplantation of PPL+ LPCs」一节写：非实质肝细胞「were stained with the anti-PPL antibody (Thermo, Cat# PA5-79856, RRID: AB_2746971), followed by phycoerythrin conjugated donkey antirabbit secondary antibody ... and sorted using BD FACSAria III」，随后这些细胞「were seeded on collagen-coated dishes」并以 5 × 10⁵/只移植入肝。PPL 是胞质内的斑蛋白家族成员，抗体识别的是细胞内表位；要标记成功必须固定并透化，而固定后的细胞既不能贴壁培养也不能在肝内定植。全文没有一句提到固定、透化、活性染料（如 7-AAD、DAPI）或分选后活率，也没有写阴性群（PPL−）如何设门。若细胞确实经过固定，那么后续的培养、scRNA-seq 与移植实验所用的「PPL+ 细胞」在生物学上已不是同一群活细胞；若未固定，则分选所依据的信号来源无法解释。这一环是整篇文章所有下游结论的起点，却是方法描述中最含糊的一处。

### 动物实验没有随机化、没有样本量依据，也没说造模损伤是否在给药期继续

「Animals and Liver Fibrosis Models」一节的流程是：CCl₄ 腹腔注射（20%，5 μL/g，每周两次）或 0.1% DDC 饲料 8 周或感染 16 条尾蚴，「mice were pretreated ... and 4 weeks later the mice were administered 100 μL adenovirus ... through tail vein injection. All mice were euthanized after 4 weeks of administration」。这里缺失三件决定性的事：其一，给药后的四周内 CCl₄ 是否继续注射、DDC 饲料是否继续喂——若停止，纤维化本身会自发消退，Ad-PPL 组与 Ad-NC 组的差异就要与消退速率叠加才能解释；其二，动物如何分配到 Ad-PPL 与 Ad-NC（文中只有「mice were administered」，无随机化方法与分配隐藏）；其三，每组例数凭什么定为 5。Fig. 3 与 Fig. 4 的图注给出 n = 5、n = 4–5，但没有功效分析。此外全文未写排除标准与任何一只动物的剔除记录。

### 「CD44 高表达组更有效」这个核心比较没有做检验

移植实验的结论句是「PPL+CD44Low cells and PPL+ CD44High LPCs ameliorated DDC-induced liver fibrosis, but PPL+ CD44High LPCs had a better relief effect」，并称「the effect of the PPL+ CD44High LPCs cells was more marked than that of the PPL+CD44Low cells」。Fig. 11 的 D、E、F 三个面板给出 Masson 定量（n = 4）、ALT/AST（n = 4）与 Acta2、Col1a1 的 qPCR（n = 3–4），图注只标注了「∗P < .05; ∗∗P < .01; ∗∗∗P < .001」，没有任何一处标明这两组细胞之间的比较是否显著。方法节的「Statistical Analyses」只列了 Student t 检验与 one-way ANOVA 加 Dunnett 检验，而 Dunnett 是「多组对单一对照」的比较，天然不适用于「两个处理组互相比较」。于是文章最想传达的层级关系——CD44High 优于 CD44Low——在统计上没有对应的检验，只由条形图的高低与「more marked」这样的措辞承担。

### 单细胞部分：十二个簇被写成十一个，且小鼠细胞比对到了人类基因组

Results 中描述 GSE136103 的段落写「unbiased cell clustering identified 11 principal clusters」，紧接着列举的却是十二类：hepatocytes、NK cells、T cells、Kupffer cells、DC cells、monocytes、neutrophils、endothelial cells、fibroblasts、LPCs、B cells、plasma cells。同一段还写「A total of 15,848 filtered cells」。更严重的问题在方法节「Preprocessing of scRNA-seq Data」：作者自己的样本是「Fresh specimens from liver fibrosis mice」分选出的 PPL+ 细胞，但比对步骤写「we aligned reads to the human genome (GRCh38) using CellRanger (v3.0.0)」。用人类参考基因组处理小鼠转录组，基因符号与定量都会失真，而下游却按小鼠基因符号（Alb、Epcam、Krt19、Cd44）解读簇的身份。同一节还写「processed by inDrop」（Results）与 CellRanger（10x 流程，Methods）两种平台表述并存。这些不是笔误层面的瑕疵：簇的身份、Cd44 高低的划分、以及轨迹的起点终点，全部建立在这套比对与聚类之上。

### 统计报告只给星号，阈值里还出现 P < .1

全文所有图注以星号标注显著性，正文与图注均未给出具体 P 值、检验统计量、自由度或效应量。「Statistical Analyses」一节写「The Student t test was used to compare 2 groups of data. One-way analysis of variance analysis of variance followed by the Dunnett test was used to compare data with 3 or more groups. P < .05 was considered statistically significant」。但 Fig. 1 图注对 B 面板的标注是「∗∗P < .1; ∗∗∗P < .001」——双星对应的阈值被写成 0.1，与正文声明的 0.05 冲突，也与常识中双星的含义冲突。无论这是排版错误还是原始设定，读者都无法据此判断该面板的差异是否达到作者自己声明的显著性水平。此外，每张图都同时报告多个终点（Acta2、Col1a1、ALT、AST、Sirius red、Masson、α-SMA），全文没有一处对多终点做校正。

### 无法核实（需补充材料）

28 例纤维化患者与 13 例对照的病因构成、纤维化分期、年龄性别匹配情况，以及 15 例未进入 ELISA 的原因；分选前后细胞是否固定透化、活率如何、PPL− 阴性门如何设定；Ad-PPL 与 Ad-NC 的随机化方法与每组例数的确定依据；给药四周内 CCl₄ 与 DDC 是否继续；两个细胞移植组之间比较所用的检验；GSE136103 与自测样本各自的物种、平台与比对参考；Fig. 2 中 4、6、10 周的定量数据；所有 P 值与效应量。以上信息在正文与可见补充材料中均未给出，本批判无法核实。

DeepSeek
