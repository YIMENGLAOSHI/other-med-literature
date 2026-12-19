# 全基因组关联研究在中国人群中识别血吸虫病进展的新风险位点（*Frontiers in Cellular and Infection Microbiology*，2022）
证据基础：全文（*Frontiers in Cellular and Infection Microbiology*，2022；DOI: 10.3389/fcimb.2022.871545，PMC 正文 HTML）

## 第一遍：研究方法与统计

### Table 1 的分组人数与正文给出的是两套数字

「Participants and Data Collection」之后写「the Chi-square test (for categorical traits) or Student's t-test (for continuous traits) was performed to compare the differences of clinical characteristics between the PVD normal (n=460) and abnormal (n=177)」，并说明这两个数字是经过质控与去亲缘后的 637 人。而「Association Between Schistosomiasis-Related Clinical Symptoms and Severity」一节写「showed significant differences between the PVD normal (n=745) and abnormal (n=239), which means that these indicators were related to the progression of schistosomiasis (Table 1)」。745 与 239 相加是 984，即最初招募的人数；460 与 177 相加是 637，即最终分析的人数。正文把这两个人口基数的统计结果都归于 Table 1，而 Table 1 只有一套数据。这意味着读者无法判断表中那些 P 值（例如 HA 的 2.63×10⁻¹⁷、AST 的 1.84×10⁻⁶）来自 984 人还是 637 人。对 GWAS 而言这不是无关紧要的细节：如果协变量筛选（stepwise regression）是在 984 人上做的，而关联分析在 637 人上做，两者的样本不同，校正变量的选择就可能不适用于最终模型。

### 有效变异数出现了两个不同的值

方法写「After quality controls and relatedness removal, a total of 4,523,335 remained, representing 637 independent individuals」，随后又写「The effective number of independent tests for all the 3,949,613 valid variants is 514484.83 (13.03%). The genome-wide significant P value cutoff by Bonferroni correction was approximately 1 × 10−7」。3,949,613 与 4,523,335 相差近六十万个变异，文中没有一句解释这六十万个是被什么条件筛掉的（MAF？imputation r²？还是只在某些表型中缺失？）。Bonferroni 阈值是按 3,949,613 推导的，若实际检验的变异数是 4,523,335，阈值应为 9.7×10⁻⁸ 略低一些；差异虽小，但它是本文判定"全基因组显著"的唯一依据，而本文有三处结论正好落在 6×10⁻⁸ 到 1×10⁻⁷ 这个窄带里（rs2008259 为 6.78×10⁻⁸），阈值取哪一个会直接改变"显著"与"提示性"的归属。

### 五个表型各做一次全基因组扫描，阈值没有跨表型校正

方法给出的 1×10⁻⁷ 是"单一表型的全基因组 Bonferroni 阈值"。但本文同时分析了五个表型（HA、AST、白蛋白、PVD、腹水等级），每个表型都独立地以 1×10⁻⁷ 判显著。若把五个表型视为一个family，阈值应再除以 5，约 2×10⁻⁸；在这个标准下，rs2008259（6.78×10⁻⁸）、rs62205791（6.52×10⁻⁷）、rs62132778（1.72×10⁻⁷）、rs12442303（4.39×10⁻⁷）都不再显著，只有 rs34486793（1.415×10⁻⁸）勉强通过。摘要把两个位点称为「genome-wide significant」，把另外四个位点称为"显著关联"，但没有一处交代多重表型的问题。对一项以"发现新位点"为唯一目标的研究，这是最需要预先声明的统计决策。

### 腹水等级被当作连续变量做线性回归

「GWAS Analysis」写「Logistic regression models were used for disease traits (PVD), and linear regression was used for quantitative features (HA, AST, albumin, ascites grade)」。腹水在方法里被明确定义为三等级（1 级仅超声可见、2 级中等对称腹胀、3 级大量腹水），是有序分类变量，不是连续变量。以 1、2、3 编码后做线性回归，隐含假设是"从 1 级到 2 级的效应等于从 2 级到 3 级的效应"，这在临床上并不成立（3 级腹水的病理生理与 1 级有质的不同）。更合适的做法是序数 logistic 回归（比例优势模型），或把三档拆成两个二分类做敏感性分析。本文没有做任何一种，而腹水表型的 lead SNP（rs1258172，P=8.79×10⁻⁶）恰好只达到提示性水平，模型选择对它的显著性判断影响很大。

### Q-Q 图的 λ 与"无膨胀"的判断

结果写「A quantile-quantile (Q-Q) plot suggested no overall inflation of the genome-wide statistical results (λHA = 0.983, λPVD =1.022, λAST = 1.017, λAlbumin = 1.008, λAscites = 1.001)」。λ 值都在 1 附近，这一点是好的；但 λ 只反映整体分布的中位数偏离，对"少数强信号造成的局部膨胀"不敏感——而本文每个表型都只有一个位点达到或接近显著，正是 λ 看不出来的情形。更有信息量的是 Q-Q 图尾部的偏离程度与 GC 校正前后的比较，正文只给了 λ 这一标量，图放在 Figure S2 中且不在文本内。此外，λ 接近 1 也可能是"信号太弱"与"膨胀被过校正"相互抵消的结果，正文没有讨论这一可能。

### 亲缘剔除的阈值极严，263 人被剔除后样本结构是否改变没有交代

质控写「samples were excluded if they … (b) showed unexpected duplicates or relatives (PI_HAT > 0.05)」，最终 900 人里只剩 637 人，也就是 263 人（29.2%）因"亲缘"被剔除。PI_HAT 是身份同源（IBD）片段比例，0.05 这一阈值远低于常规的 0.185（二级亲属）或 0.125；在鄱阳湖周边九县的村庄人群里，绝大多数无亲缘关系的个体之间 PI_HAT 通常低于 0.05，但一旦把阈值压到 0.05，就会把大量实际上仅共享极少量单倍型的个体判为"亲缘"而剔除。其后果不只是样本量减少：被剔除的往往是同一村庄、同一家族的聚集个体，剔除后保留的 637 人可能在年龄、暴露史与疾病严重程度上系统性地不同于被剔除者，而这恰恰是 GWAS 最忌讳的选择性。正文没有给出被剔除者的基本特征与保留者的比较，也没有说明剔除是逐个进行的还是整簇删除（后者会进一步减少有效样本并改变等位基因频率与 LD 结构，而 LD 结构正是 FUMA 与 SMR 分析的参考）。在样本量本就不足七百的情形下，这一处质控决策的影响不应只用一句"after quality controls and relatedness removal"带过。

### 无法核实（需补充材料）

Table 1 究竟是 984 人还是 637 人的统计；3,949,613 与 4,523,335 之间六十万变异的筛选条件；跨五个表型的多重校正；腹水等级的模型选择与敏感性分析；协变量 stepwise 回归所用的样本；Figure S1–S6 与 Table S1–S18 的内容；基因型填充前后的 INFO 分布；亲缘剔除（PI_HAT>0.05）后被剔除的 263 人的基本特征是否与保留者可比。以上正文均未提供，本批判无法核实。

DeepSeek
