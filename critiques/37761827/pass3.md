# 人类疾病中性别偏倚微小 RNA 的识别与分析（*Genes*，2023）
证据基础：全文（*Genes*，2023；DOI: 10.3390/genes14091688）

## 第三遍：写作、报告规范与可复现性

### 有一个模板占位标题没被替换就付印了

结果部分的第一级标题印作"3.1. Subsection"，其下紧接"3.1.1. Identification of the Disease-Associated Sex-Biased miRNAs"。Subsection 是投稿模板里的占位词，作者显然没有为这一级命名，校样也没有清掉。这本身不影响任何数字，但它是一个可以观察到的信号：如果连章节标题都能带占位符进入排版页，那么表注、图注里的口径说明是否被逐条核对，就值得怀疑。本文后续出现的表内数值重复与图注整段复制，与这一疏漏属于同一类问题。

### Table 1 无法自明，也无法复算

表头只给出 Tissue、Number of Samples（Female/Male）、Number of miRNAs（FBmiR/MBmiR）、Disease、Dataset ID 五组信息。缺少三类关键信息：其一，没有 ICD-11 大类列，而 §2.1 明确以 ICD-11 把数据集聚成八类并挑出四类重点分析，读者若想从表回到分类，必须自己逐条比对 GSE 号；其二，"Number of miRNAs"没有定义口径，是"该数据集内 p<0.05 的条目数"，还是"去重后归属该数据集的条目数"，两者的加总方式完全不同；其三，没有平台与检测 miRNA 总数，读者无法判断某一行的零值是"没有差异"还是"没有测到"。

疾病列的内容也不统一：既有疾病名（如 dementia、diabetic retinopathy），也有材料描述（"whole blood leukocytes"、"surgical specimens of primary glioblastoma multiforme"、"human osteosarcoma (biopsies)"）。此外，GSE34608、GSE25631、GSE41223 三行的四项数值完全相同（28/54/26/5）。一张既缺类别列、又混用描述层级、还存在重复行的表，无法承担"本文数据来源"这一唯一功能。

### 图注缺统计信息，且出现整段复制

Fig. 1 的图注在 PDF 中连续出现两遍，第二遍还带断词与错位（"Number of disease-associated disease-associated sex-biased miRNAs…"）。Fig. 1、Fig. 5、Fig. 6 的图注只交代 a–d 对应哪四类疾病，没有写每组 miRNA 数目、没有写所用检验、没有写多重比较处理方式；所有 p 值都写在正文里，图本身不携带统计信息，读者单看图无法判断差异是否被检验过。Fig. 3 与 Fig. 4 的图注同样未说明箱线图的 n、误差定义与离群点处理。

图与文的对应也有一处不一致：§3.1.2 正文写"in neoplasms, FBmiR was more abundant than MBmiR in all 23 chromosomes"，但人类染色体为 24 条（22 常染色体加 X、Y）。文中反复使用"23"这一口径（感染组"15 out of the 23 chromosomes"亦同），却未说明 Y 染色体是否被排除、性染色体如何处理，随后又给出"about 93% on autosomes"。两套口径并列而不解释，读者无法判断性染色体在分析中到底占什么位置。

### 引文编号与论断内容对不上号

§3.1.4 写"A previous study [23] identified the miRNA expression profiles of different tissues and calculated the tissue specificity index of miRNAs"，但参考文献 23 是 Conesa 等的 Blast2GO 软件论文，与组织特异性指数无关；参考文献表中与这一描述更接近的是第 25 条（Liang 等，正常人体组织 miRNA 表达谱）。

同类情形不止一处。§3.1.2 以 [17] 支持"miRNAs are located on individual chromosomes"，而第 17 条是 Meder 等关于年龄与性别对外周血 miRNA 谱影响的研究；以 [18] 支持"each chromosome may have a distinct role in pathophysiological processes"，而第 18 条是 Rounge 等关于循环小非编码 RNA 与年龄、性别、吸烟、体重关系的研究；以 [20] 支持"the immune response is stronger in women than in men during the process of tumorigenesis"，而第 20 条是 Ullah Jan 等关于 COPD 风险位点位于 14 号染色体的病例对照研究。至少四处引文与论断内容不对应，形态上像是改稿过程中参考文献整体错位。对一篇全部结论建立在文献与数据库注释之上的论文，这类错位会直接削弱可核查性。

### 工具与参数的记录不足以复现

TAM 2.0 只给了网址与访问日期（2023-03-29），没有版本号，没有说明富集所用的背景基因集、显著性校正方式与输出阈值。miRBase 同样只给访问日期（2023-03-28），未写 release 号；而"每个 miRNA 家族包含的物种数"随 release 变化，这一数字直接决定了图 3 的分布。保守性五分法（G1 至 G5）以"as previously noted [5]"一句带过，本文没有复述判定规则，读者必须去读作者实验室的旧文才能知道分组标准。

§2.2 的"we manually curated the datasets"也没有交代由几人执行、依据什么标准判断"符合特定条件"、分歧如何解决。全文没有任何分析脚本、代码仓库或软件版本清单；在生物信息学论文中，这等于把复现的门槛抬到了"重做一遍"。

### 数据可得性声明指向的不是本文数据

Data Availability Statement 只有一句"Data are available at the download page of the HMDD database"。HMDD 是作者实验室维护的疾病与 miRNA 关联数据库，而本文的产物是 24 个 GEO 数据集的筛选结果与 1264/431 两份名单。这两份名单既没有作为补充表给出，也没有存入任何公共仓库，第三方无法核对其中任何一条来自哪个数据集、以什么 p 值入选。补充材料仅含 Figure S1 与 Figure S2 两张图。

伦理与知情同意声明为"Not applicable"，对公共数据二次分析是恰当的；资助来源（国家自然科学基金 62025102、81921001）与作者贡献均有交代，利益冲突声明为无。需要补的不是这些格式项，而是把"本文自己生成的名单"交出来。

### 无法核实（需补充材料）

Table 1 各行"Number of miRNAs"的计算口径；三行重复数值的正确取值；1435 这一分母的来源；各数据集平台与检测 miRNA 总数；TAM 2.0 与 miRBase 的具体版本；保守性五分法的判定规则；手工整理的人员与一致性方案；1264/431 名单的逐条来源表；分析代码。以上均未提供，本批判无法核实。

## 版本与同行评审状态

元数据中没有 peer_reviewed 字段记录，无法据此确认评审类型。所据文本为出版方 PDF：页脚为"Genes 2023, 14, 1688"与 DOI，版权页标注 2023 年 8 月 25 日出版，可确认为 MDPI 排版版本。但同一文件中混入了"Genes 2023, 14, x FOR PEER REVIEW"的页眉以及"6 of 15""11 of 15"一类旧页码，与正文的"of 14"并存，说明这份 PDF 由接收稿页面与最终排版页面拼合而成，Fig. 1 图注整段重复很可能与此有关。正文未交代期刊的评审模式（MDPI 通常公开评审报告，本文未提及评审报告链接）。文内未见预印本、勘误或更正说明，是否存在后续版本更新，仅凭此 PDF 无法核实。

DeepSeek
