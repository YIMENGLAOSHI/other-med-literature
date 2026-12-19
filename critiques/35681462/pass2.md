# 干燥综合征患者免疫细胞中的异常表观遗传调控及其治疗潜力（*Cells*，2022）
证据基础：全文（*Cells*，2022；DOI: 10.3390/cells11111767）

## 第二遍：证据强度、偏倚与结论边界

### 甲基化与 IFN 通路之间，方向是未定的

摘要把方向钉死了："the important role of methylation in activating IFN pathways during SjS progression has been revealed"，第 6 节也写 "targeting therapies towards the abnormal methylation changes ... should be particularly considered"。可是支撑这一方向的，全部是"患者样本中 IFN 相关基因启动子低甲基化且表达升高"的横断面观察。IFN 通路的持续激活本身会重塑染色质状态，IFN 诱导的转录因子招募组蛋白修饰酶、继而影响 DNA 甲基化，是完全成立的相反次序。要区分"低甲基化导致 IFN 激活"与"IFN 激活导致低甲基化"，需要时间序列、需要体外去甲基化干预后的表达恢复实验、需要甲基化编辑（如 dCas9-DNMT）的功能验证。本文引用的研究里没有一项做这类方向性检验，而综述的文字把同步出现的两个现象写成了上下游。这是全文最重要的一处越界，因为它决定了"表观遗传治疗"这个整篇立论是否站得住。

### 细胞组成与治疗暴露是两个没有处理的混杂

患者外周血与唾液腺中的免疫细胞比例在疾病中剧烈变化：3.1 节自己写道 "the frequency of effector T cells in severe lesions is usually lower than in mild lesions"，5.2 节也承认 "methylation changes in B cells are more obvious than in T cells"。既然细胞组成在变，那么"全血 DNA 甲基化差异"就可能主要是细胞比例差异的投影，而不是细胞内甲基化状态的改变。要排除这一点，需要对纯化亚群分别测甲基化并做细胞组成去卷积；本文只在 5.1 节提到一项研究用了 "naïve CD4+ T cells" 与 "CD19+ B cells"，对全血那一项没有任何讨论。第二个混杂是药物：干燥综合征患者常用糖皮质激素、羟氯喹与免疫抑制剂，而糖皮质激素对 DNA 甲基化与组蛋白修饰有明确影响，本文第 6 节甚至把甲氨蝶呤的"表观遗传"作用当作先例——却在讨论患者甲基化差异时一次也没有提到用药史是否被记录或校正。

### 组织来源的差异被一句话抹平

结论段写 "IFN-related genes are hypomethylation in multiple immunocytes, such as T and B cells, as well as SGECs"。这句话把四类样本并列：外周血 CD4+ T、外周血 CD19+ B、小唾液腺活检、唾液腺上皮细胞（SGEC）。它们的证据强度并不相同：PBMC 与纯化淋巴细胞的结果可以直接比较，小唾液腺活检是混合组织（腺泡、导管、浸润淋巴细胞、基质），其"甲基化差异"同样受浸润细胞比例影响；SGEC 的数据在引言中只以 "[13,14]" 两句带过，正文再没有展开。把"外周血纯化细胞"与"混合腺体组织"写成同一层级的"multiple immunocytes"，会让读者以为四类样本给出了一致的结论。实际上，腺体与外周的一致性恰恰是干燥综合征表观遗传学最需要回答的问题之一。

### 治疗潜力的先例全部来自另外两种病

第 6 节的三条先例是：甲氨蝶呤在类风湿关节炎中影响一碳代谢[212]、Ezh2 抑制剂 DZNep 在 MRL/lpr 狼疮小鼠中减轻肾脏炎症[135]、HDAC 抑制剂 VPA 与 butyrate 在 MRL/lpr 小鼠中减少浆细胞分化[40]。三项全部不是干燥综合征，两项还是小鼠。作者随后写 "Given the involvement of epigenetic regulators ... they can all be possibly considered as therapeutic targets"，把跨疾病的类比直接转成本病的候选方案。类比本身是合理的科研思路，但综述有义务说明跨疾病外推的失败风险：狼疮与类风湿的效应细胞、靶器官与 IFN 依赖程度都不同，而干燥综合征的关键病灶（腺体上皮与三级淋巴结构）在这些模型里没有对应物。全文没有任何一项干燥综合征的表观遗传干预数据，连体外实验都没有。

### 候选靶点清单把正向与负向混在一起

第 6 节列出 "DNMT1, DNMT3A, DNMT3B, TET2, TET3, HDAC1, HDAC11, SIRT1 and miR-146a" 作为可考虑的靶点。问题在于这些分子的作用方向在 2.1、2.2 节里是被明确区分过的：DNMT1 缺失会使 Treg 失去抑制功能、小鼠在 3–4 周内死于系统性自身免疫[20]，DNMT3A 缺失会使 Th17 在 IL-12 刺激下产生 IFN-γ 而转为致病[19]——也就是说，抑制 DNMT1 或 DNMT3A 在自身免疫背景下更可能是加重而非治疗。把它们与"应当被抑制的 HDAC"、"应当被增强的 TET"并列成一张清单，等于放弃了方向性。综述在提出治疗设想时，最起码要做的是给每个靶点标注"应当激活还是抑制、在哪种细胞、依据是哪一项实验"。

### 小鼠的清除实验被放在患者的叙述里

3.1.4 节讲 CD8+ T 细胞，先写患者腺体中 CD8+ T 富集于凋亡的腺泡上皮周围、呈 CD69+CD103+/− 组织驻留表型，随后写 "In a p40−/−Il2ra−/− murine model of SjS, CD8+ T-cell depletion ... fully protected the mice from pathologic manifestation"，并推论 "suggesting it as a potential therapeutic strategy"。这是一个双重免疫缺陷小鼠模型中的清除实验，被放在以患者为主的段落里，只用 "In a ... murine model" 半句标识。4.2.1 节的 "Il17a-deficient mice fail to develop SjS" 与 "mice with overexpressed IL-17A in SGs exhibit a SjS-like phenotype" 同样如此。综述需要把"人观察"与"模型推断"分栏呈现，否则读者会把模型的完全保护误读为人的治疗前景。

### 疾病异质性与分类标准未进入讨论

引言把原发性与继发性做了区分（"in this paper, the SjS which we discuss also refers to pSS in principal"），这是加分项。但此后全文再没有回到这一问题：pSS 患者可按抗 SSA/SSB 状态、腺体超声评分、ESSDAI 活动度、是否合并腺外表现分成若干亚群，而 5.1 节恰恰指出 "the top 12 differentially methylated CpG sites ... were found to be mainly influenced by the presence of anti-SSA and/or anti-SSB antibodies"——这说明甲基化差异与血清学亚型强相关。既然如此，"干燥综合征患者的表观遗传改变"就不该被写成一个统一的画像。综述没有按亚型分层整理证据，结论中的 "aberrant epigenetic modifications in auto-responsive T and B cells" 因此缺少限定。

### 无法核实（需补充材料）

患者用药史（激素、羟氯喹、免疫抑制剂）是否被记录与校正；全血甲基化研究的细胞组成校正方法；小唾液腺活检的细胞组成分析；SGEC 表观遗传数据的具体内容；pSS 按抗 SSA/SSB 分层的甲基化结果；任何干燥综合征的表观遗传干预（体外或模型）数据；各项研究的分类标准版本；参考文献表（所据文本为空，[1]–[212] 无法逐一核对）——以上均未提供，本批判无法核实。

DeepSeek
