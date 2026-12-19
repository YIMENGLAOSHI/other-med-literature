# 利用气味结合蛋白 1 第一内含子序列鉴定斯氏按蚊实验室种群的生物型（*PLoS ONE*，2022）
证据基础：全文（*PLoS ONE*，2022；DOI: 10.1371/journal.pone.0263836，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 形态与分子两条证据并不独立，互为前提而不是互证

本文的鉴定路线是：先数卵脊，12–13 条落在"mysorensis"区间，定名为 mysorensis；再把 AnsteObp1 序列与 GenBank 中标注为 sibling C 的序列比对，得到 100% 相同，于是宣布分子证据支持形态判断。问题在于，GenBank 里那条 sibling C 参照序列（KJ557455）之所以被标为 C，依据的仍是同一套形态学与地理来源，而不是一个独立的物种学标准。两条证据共享同一个前提，把它们并列成"相互印证"在逻辑上不成立。真正独立的验证应当是：从形态已明确为 type 与 intermediate 的种群中取样本，用同一对引物扩增，看是否如预期分成三簇；本文没有这样的样本，Discussion 也承认"no type and intermediate forms were used"（该句出现在 `## Author response to Decision Letter 0` 对 Reviewer #1 的答复里，被转化为"limitations"一段）。因此本文实际完成的是"给一个已有 colony 贴标签"，而不是"验证一个标记"。

### 摘要里的"robust"与"rapid"和正文自陈的限制相互矛盾

摘要写"we recommend AnsteObp1 as a robust genetic marker for rapid and accurate discrimination (taxonomic identification) of the An. stephensi species complex"，结论段写"This study finds AnsteObp1 as a robust genetic marker for the identification of members of the An. stephensi complex"。而 Discussion 的 limitations 写"we have not developed a rapid PCR-based test and identification of the biological form requires sequencing, which is both labor-intensive and time-consuming"，并写"only a single (the last) SNP discriminates all three forms: 'C' in mysorensis, 'T' in intermediate, and 'G' in type. Other polymorphisms are shared between at least two forms"。一段承认方法慢、依赖测序、且判别只靠一个 SNP，另一段却把它称作"rapid and accurate"，两句不能同时为真。更关键的是，"accurate"没有任何准确度估计：没有敏感度、没有特异度、没有错分率，只有一个与数据库序列的相似度百分比。

### 参照序列的挑选规则决定了相似度的上下限

三套比对都存在同一种操作：COI 从"There are 101 sequences of An. stephensi COI gene submitted to GenBank, of them, seven sequences ... were compatible with our lab strain and included"，COII 从 24 条中"Four sequences were excluded because of shorter sequence size"后留 20 条，ITS2 从 118 条中排除 11 条斯里兰卡部分序列后"37 representative rDNA-ITS2 sequences ... were used"。"compatible"与"representative"都没有定义；一旦先按"与本文序列可比"筛掉一批，剩下的相似度区间（COI 99.87–100%、COII 98.75–99.82%、ITS2 97.63–100%）必然收窄。这不是造假，但它使"这些标记相似度太高、无法区分生物型"这一核心论据带上了选择效应：被排除的序列里是否恰好包含能分开三型的变异，读者无从判断。要支撑"COI/COII/ITS2 不适用"，正确做法是把 GenBank 中全部可用序列纳入，或明确写出排除标准并给出排除前后的结果对比。

### 单 colony、六年笼养、无野外样本：外部效度基本为空

Discussion 自陈"the test was limited to a single laboratory colony (wild mosquitoes were not available because of strict vector control measures in China)"。这个 colony 是"maintained over 6 years in the insectary"的 Hor strain，来源为第三军医大学。六年足够发生遗传漂变、瓶颈效应与意外杂交，因此这一笼蚊虫的 AnsteObp1 序列不能代表中国野外种群。而文章的应用指向恰恰是野外监测："Accurate identification, the spatial distribution and population dynamics of cryptic species of the An. stepehnsi complex has major human health implications"。用一笼实验室蚊虫的 13 条相同序列去支撑野外监测工具的建议，中间缺一整段外部效度证据。

### 应用性结论越过了本文的数据边界

讨论末段把结论连到"Wolbachia-based, gene drive"等遗传控制技术，写"If both the wild and lab (Wolbachia infected) mosquito populations are compatible, this approach could be used to eradicate malaria vectors in the wild"。本文没有任何交配实验、没有任何 Wolbachia 感染数据、没有任何种群动力学观测，这一段属于展望而非由结果推出的结论。观点本身没有错，但它出现在一篇只有 13 条序列与 500 枚卵的文章里，会让读者高估本文的证据等级。同类越界还有"urge more research on the An. stephensi complex's bionomics, seasonal abundance, host and habitat preferences, plasmodium parasite susceptibility"，这些都超出了所报告数据的范围。

### 唯一的效应量是相似度百分比，没有区间也没有分辨率说明

全文的定量内容就是四组相似度：COI 99.87–100%、COII 98.75–99.82%、ITS2 97.63–100%、AnsteObp1 与 C 100%、与 A 85%、与 B 75.65%。这些数字都是点估计，没有置信区间，也没有说明比对长度对分辨率的影响：ITS2 用 470 bp、COI 用 758 bp、COII 用 560 bp、AnsteObp1 只用 120 bp。120 bp 上的"100% 相同"与 758 bp 上的"99.87% 相同"不是同一个强度的证据，前者在随机期望下也有不小的相同概率，后者则更能说明保守性。正文把两者并列成"分子证据"，没有对片段长度做任何加权或说明。更值得注意的是 100% 这个数字的反常含义：如果 13 条序列在 120 bp 上完全一致，那么该片段在本文样本内的变异为零，作者也就失去了估计"种内变异"与"种间固定差异"之比的机会，而这个比值正是判断一个片段能否作为诊断标记的核心量。

### 与预期不符的结果只被"interestingly"带过

Results 里有两处结果与叙事不合，作者都没有展开。第一处是 ITS2："Comparisons of our new lab strain sequences showed 98.71% similarity with each other, while they were randomly selected from the same colony"——同一 colony 内部竟有 1.29% 的差异，而 ITS2 是多拷贝串联重复，种内与种内基因组内变异本来就可能很大（作者自己引用了"Intragenomic sequence variations in the second internal transcribed spacer (ITS2) ribosomal DNA"一文），却没有讨论这种变异对本比对的影响。第二处是"a sequence from India, HQ703001, showed 82.19–82.97% similarity with other rDNA-ITS2 sequences of An. stephensi, while its similarity with AY702482 from Iran was 98.28–99.79%"，一条入库序列与同种其他序列只有八成相似，这是一个明显的异常值，可能意味着错误鉴定或污染，正文只用"Interestingly"引出便转向他处。两处都直接关系到"ITS2 不适用"这一结论的可靠性：如果 ITS2 的种内变异本就很大，那么"相似度高所以分不开"的推论就需要重新表述。

### 无法核实（需补充材料）

被"compatible"/"representative"筛掉的具体序列清单与理由；若纳入全部 101 条 COI 序列后三型是否可分；type 与 intermediate 的实测序列（本文完全缺失）；colony 的遗传背景与六年间的换血记录；卵脊计数的评分者一致性；AnsteObp1 在野外种群中的种内变异范围。以上任何一项都会改变结论的强度，但正文均未提供。

DeepSeek
