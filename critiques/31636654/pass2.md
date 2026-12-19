# lncRNA HULC 多态性与中国南方人群复发性自然流产易感性相关（*Frontiers in Genetics*，2019）
证据基础：全文（*Frontiers in Genetics*，2019；DOI: 10.3389/fgene.2019.00918，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 三个位点全部"保护"、效应量彼此接近，这与作者自己引用的文献方向相反

Table 2 的结果是：rs1041279 GG 的 adjusted OR=0.745、rs7770772 GC/CC 的 0.757、rs17144343 GA/AA 的 0.526，三个都小于 1，唯一的例外 rs1328868 是无效（OR≈1.10）。一个 lncRNA 的启动子、外显子与 3′-UTR 三个位置同时出现保护性变异，本身就需要解释。作者在讨论里给出了唯一的线索：他们引用的 Wang 等人的工作发现「rs1041279 in the HULC gene is associated with increased risk for hepatocellular cancer」，方向与本文相反；作者的处理是一句「rs1041279, rs7770772, and rs17144343 might be SNPs with multiple functions」，没有做任何跨表型的比较或机制解释。方向相反不是致命问题（同一变异在不同组织、不同疾病中可以有不同的效应），但本文既没有报告 LD，也没有报告单倍型，因此无法排除"三个保护性关联来自同一个连锁信号"这一更简约的解释。若三者同处一个 LD 块，Table 2 里三个独立的 OR 就是同一个效应的三次重复；若三者独立，则需要解释为何三个功能区都朝同一方向偏移。本文用并列呈现的方式默认了后者，却没有提供支持它的数据。

### "累积效应"的最高一档只由 1 例病例支撑

摘要的核心卖点之一是「This cumulative effect on protection increased with increases in the observed number of genotypes (adjusted OR = 0.727, 95% CI = 0.625–0.846, ptrend < 0.0001)」。查 Table 2 的合并效应行：0 个基因型 291/316；1 个 255/370；2 个 63/125；3 个「1(0.16) 8(0.98)」。也就是说，四档里最高一档只有 1 例病例与 8 例对照。一条 P<0.0001 的趋势线，其顶端建立在一个个体上；这个个体若被剔除或分型更正，趋势的斜率与置信区间都会变。同时，"1–4 个基因型"合并后的 OR（0.749，0.598–0.939）与"1 个基因型"的 OR（0.748，0.597–0.938）几乎完全相同，因为 1 档占了 610 例中的 255 例（41.8%），合并估计被这一档完全支配。所谓"随基因型数目增加风险递减"的剂量—反应关系，实际上只在 0 与 1 两档之间成立，2 档（0.545）虽更低但样本仅 63 例，3 档无法估计。以这样的分布去主张"累积保护效应"，证据强度与摘要的语气不匹配。

### 亚组结论与表格不符："最显著于 35 岁以下"只在部分位点成立

讨论写「The protective effect was most pronounced in women younger than 35 years and the patients who had at least four miscarriages」，结论段重复了这一句。查 Table 3 的年龄行：rs1041279 的 GG 在 <35 岁 OR=0.876（0.615–1.248，P=0.464，不显著），在 35–40 岁 OR=0.475（0.261–0.866，P=0.015）——保护效应出现在 35–40 岁而非 35 岁以下；rs17144343 的 GA/AA 在 <35 岁 OR=0.562（0.366–0.861），在 35–40 岁 OR=0.414（0.190–0.902，P=0.026），35–40 岁的点估计更远离 1；只有 rs7770772 与合并列在 <35 岁显著（0.682 与 0.686）。三个位点里有两个的"最强保护"不在 35 岁以下，而作者把三个位点的结果统一表述为"35 岁以下最显著"。这一表述随后又被用来解释一个流行病学现象——「which might explain the reduction in recurrent spontaneous abortion in women younger than 35 years compared with women older than 35 years」——用一个与表格不完全一致的亚组结果去解释年龄梯度，属于二次推断。

### HULC 的表达一次也没有测，机制段落全部是假设

讨论写「Although we did not detect the expression of HULC, we hypothesized that HULC polymorphisms might regulate the expression of HULC. Thus, HULC combined with MALAT1 regulates the EMT signaling pathway to protect against recurrent abortion, but this hypothesis requires further experimental verification」。这一段把本文的证据边界说得很清楚，问题是它出现在讨论中偏后的位置，而摘要与结论用的是完成时：「Our study suggests that HULC might be a biomarker for risk for recurrent spontaneous abortion」。研究的全部实测内容是四个位点的基因型频率，没有任何一个受试者的 HULC 表达量、没有任何蜕膜或绒毛组织的样本、没有 eQTL、没有报告基因实验。在这种情况下，"多态性调节 HULC 表达"是零证据的假设；"HULC 与 MALAT1 共同调节 EMT 通路"是把两篇他人文献（MALAT1 在复发流产中下调、HULC 在肿瘤中调控 EMT）拼接起来的推演。引言里作者写「genetic variation in genes that regulate cell migration might be associated with susceptibility」，把立论建立在"细胞迁移"这一中间表型上，但本文从未测量任何与迁移相关的指标（无滋养细胞侵袭实验、无迁移相关基因型—表型对应）。

### "生物标志物"这一主张没有任何判别能力的数据

摘要把结论落在「HULC might be a biomarker for risk」。生物标志物的最低要求是能提供增量判别：需要 ROC 曲线与 AUC、需要与已有临床变量（年龄、既往流产次数、抗磷脂抗体、胚胎染色体）比较、需要在独立人群中验证。本文三者皆无。可用的替代是 FPRP 分析——作者确实做了（Table 4），但解读只取了一个先验概率：正文写「The predicted value of the false positive report was 0.2, and the prior probability was 0.1」，然后据 FPRP=0.116（rs7770772）与 0.032/0.04（rs17144343）判定「the recurrent spontaneous abortion risk is still credible」。Table 4 同时给出了先验 0.01 与 0.001 两列，在先验 0.01 时 rs7770772 的 FPRP 升到 0.59，rs1041279 在任何先验下都不通过。先验概率取 0.1 意味着作者认为"任一候选位点与复发流产真关联"的先验几率是 10%，这个取值没有任何依据，而结论的方向完全由它决定。诚实地报告全部四列是加分项，只引用其中一列则把这个加分项变成了选择性报告。

### 对照的选择与排除标准把研究人群压得很窄

对照要求「at least two normal pregnancies and no history of miscarriage」，即已两次以上活产且从未流产的女性，属超正常对照；病例与对照又共同排除了「metabolic disorders, autoimmune diseases, hypertension, endocrine disorders, arterial or venous thrombosis, uterine abnormalities, liver or kidney dysfunction, or embryonic chromosomal abnormalities」。这些排除在临床上合理（为了得到"不明原因"的病例），但它意味着研究人群是经过强烈筛选的剩余人群，而复发流产患者中相当比例恰恰合并抗磷脂综合征、甲状腺疾病或子宫异常。因此本文的结论不适用于"复发流产患者"这一整体，只适用于"排除了上述所有已知病因、且对照为生育力最强者"的狭窄对比。作者在局限性中列了样本量、位点数量、未测表达、回顾性设计与单一人群五条，但没有一条提到对照的选择方式会如何影响 OR 的方向。

### 无法核实（需补充材料）

HULC 在蜕膜、绒毛或外周血中的表达；四个位点的 eQTL 或报告基因实验；位点间 LD 与单倍型；ROC/AUC 与临床变量的增量判别；独立人群的重复验证；FPRP 先验概率取值的依据；对照的招募途径与两组体质指数、吸烟、活产数；抗磷脂抗体等已排除病因的检测方法与阳性率；筛查总数与拒绝参与人数。以上正文与表格均未提供，本批判无法核实。

DeepSeek
