# 生活方式与遗传因素修饰人类甲基化组上的亲源效应（*EBioMedicine*，2021）
证据基础：全文（*EBioMedicine*，2021；DOI: 10.1016/j.ebiom.2021.103730，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 二十四万次交互检验里挑出四个，"热点"富集分析是循环论证

规模先摆出来：2372 个独立的 POE-mQTL-CpG 对，乘以 101 个候选修饰因子（75 个环境变量加 26 个遗传变量），得到约 239,572 次交互检验。最终进入 Table 1 的是四个 trio（三个 CpG）。

发现阶段的控制写得很细："Multiple testing correction was performed by a combination of a global permutation test and mQTL-modifier-CpG trio-specific permutation tests for POEmQTL x Modifier interaction effect at discovery stage (FDR≤0.05)"。这一步在同类研究里算规范。

问题出在紧接着的那段"热点"分析。`Results` 写"We ranked all mQTL-modifier-CpG trios including those not reaching the significance threshold by P values of the POEmQTL x Mod interaction. We found that the POEmQTL x Mod interactions targeting the three modifiable-POE-regulated CpGs ranked significantly higher than interactions targeting POE-CpGs with known mQTLs but not influenced by modifiable POE (P< 2.2 × 10−16, Mann-Whitney U test)"。

这三个 CpG 之所以被称为"可修饰"，正是因为它们的交互 P 值在全部 trio 里最小。再把全体 trio 按 P 值排序、检验"最小的那三个是否排在前面"，结论在定义上必然成立。这个 P < 2.2×10⁻¹⁶ 不是发现，是把筛选标准重述了一遍。同样的循环出现在修饰因子的富集上（TET2 的 P = 1.62×10⁻¹²、SIRT1 的 P = 6.22×10⁻¹⁵）：被选中的修饰因子当然排在最前。

真正能回答"这三个 CpG 是否特殊"的做法，是在独立数据里检验预先指定的 trio，或者用不依赖 P 值排序的统计量（例如交互项的方差解释比例）做交叉验证。文中没有这样做。

### cg21252175：MAF 0.01 的 mQTL，复现集的 P 值与系数都无法与样本量调和

Table 1 中 CpG 为 cg21252175 的那一行，mQTL 是 rs111834387。发现集：N = 1607，Est = 3.77，P = 1.54E-06；复现集：N = 647，Est = 13.80，P = 7.76E-11。

这三个数字放在一起有三处说不通。其一，复现集只有发现集的四成样本，P 值却小了五个数量级。在同样效应量的前提下，样本量减少应当让 P 值变大，唯一能让它变小的途径是效应量放大——表里确实放大了，从 3.77 到 13.80，接近四倍。其二，一个在发现集估计为 3.77 的交互系数，在复现集变成 13.80，说明这个参数的估计极不稳定，而这种不稳定的来源在文中可以找到：这个 mQTL 的 MAF 是 0.01。Table 2 的脚注写"due to the relatively small minor allele frequency (MAF) of rs111834387(MAF=0.01) and the limited sample size of replication sample, there was not enough data for this test in replication samples"，并指向 `Table s11` 列出杂合子人数。

一个 MAF 为 1% 的位点，在 647 人里杂合子大约十余人，两个杂合子方向各几个人。POE 变量的编码是 0/−1/+1（Table 中"Parent-of-origin 0 -1 1 0"），只有杂合子携带非零值，因此 POE 主效应与 POE×Mod 交互的识别几乎完全依赖这十几个人。在这种数据结构下报出 P = 7.76×10⁻¹¹，需要作者明确交代该检验的自由度、有效样本量与参数含义；否则读者只能认为这个数字对应的不是表中所说的那个交互项。

同一张表里另外三个 trio 的系数在发现与复现之间是稳定的（6.35 与 6.52；−0.04 与 −0.05；−0.24 与 −0.22），这反而让 cg21252175 那一行的异常更突出。

### POE 变量只有三个取值，样本量在摘要、方法、表格之间有三套数

摘要与 `Population samples` 都写 2315 人（"a total of 2315 GS:SFHS participants with both DNA methylation and parent-of-origin phased genotypes available"），其中发现集 1663、复现集 652。Table 1 的 N(dis) 一律是 1607，N(rep) 是 645 到 647。

1663 与 1607 之间差 56 人，652 与 645 之间差 5 到 7 人，正文没有任何一句说明这些人的去向：是缺失协变量、还是基因型或甲基化质控二次筛除。对一篇以交互检验为核心的论文，这个差额直接改变了每个 trio 的有效样本量，尤其在 MAF 0.01 的位点上，56 个人意味着杂合子从十几个变成十个。

样本量的另一层问题在划分依据。`GS:SFHS cohort: DNA methylation` 写"In 2016, the first batch of methylation data was generated on 5081 participants ... In 2019, another batch of methylation data was generated on an independent subset of 4445 participants"，发现集与复现集因此是按甲基化批次划分，而不是随机划分。两个批次相隔三年，芯片批次、试剂批号、操作人员、甚至受试者年龄都随之改变。作者用 ORM 主成分与敏感性分析（"Sensitivity analysis removing ORM PCs from the model obtained consistent results, Table s9"）来应对，但批次与时间的完全重合意味着任何批次相关的技术漂移都会同时改变修饰因子的分布（例如吸烟率随年份变化），交互项无法把两者分开。

### 表型关联把"修饰因子"当成了结局，循环第二次出现

`Phenotypes associated with modifiable-POE-regulated methylation sites` 写"two CpG-phenotype associations reached phenome-wide significance: cg21252175 was both associated with 'lifetime smoking status' (Padj= 9.0 × 10−5, t-test) and high-density lipoprotein (HDL) levels (Padj =0.006, t-test)"。

cg21252175 之所以被选中，是因为它的 POE 被 TET2 表达修饰；而 cg18035618 之所以被选中，部分原因是它的 POE 被"lifetime smoking status"修饰。现在再把"甲基化水平与 lifetime smoking status 的关联"当作表型相关性报告，前一个关联几乎是被选择过程保证的：一个与吸烟有交互的位点，其甲基化水平与吸烟相关是预期之内的。把它列进"表型相关性"的证据，等于用筛选条件去证明筛选结果有意义。

79 个表型乘 3 个 CpG 共 237 次检验，Bonferroni 校正后过线两个（其中一个如上所述是循环的），另有一个"at an adjusted P ≤ 0.06 level"的妊娠周数被写进正文。以 0.06 的校正后 P 值作为"提示性显著"写进结果段，随后在讨论里被升格为"this newly uncovered class of vulnerable POE-CpGs may play an important role in connecting early life stress"——这一步跨得太大。

### 蛋白质与 mRNA 的链条由三个弱相关串成

`Proteins associated with modifiable-POE-regulated methylation sites` 的核心结果是"only one CpG-protein pair passed Bonferroni-based multiple testing correction (Ntest=3,276 ...): cg21252175 was significantly associated (in trans) with plasma protein level of CLEC4C ... (Beta=0.049, Padj=0.002, t-test)"。3276 次检验过一个，这在数量上属于可接受的发现。

接下来是一段链条：cg21252175 与 ZNF609 mRNA 相关（CD4+ T 细胞 R = 0.15，P = 0.03；CD14+ 单核细胞 R = 0.15，P = 1.52×10⁻⁶），ZNF609 mRNA 与 CLEC4C mRNA 相关（GTEx 全血 R = 0.21，P = 1.1×10⁻⁴；单细胞 R = 0.36，P = 0.0002）。三处相关的 R 都在 0.15 到 0.36 之间，说明各自只解释 2% 到 13% 的方差。

把这些片段拼成"甲基化—ZNF609—CLEC4C"的功能解释，需要假设三者之间存在方向性通路，而数据只提供了三对边际相关。MESA 的 T 细胞样本只有 214 人（"for peripheral T cells (CD4+) in 214 participants"），单细胞数据只有一名健康供者（"63628 peripheral blood mononuclear cells (PBMC) from a healthy donor"）。用一名供者的细胞间相关去支持人群层面的调控关系，是这段论证最薄的一环。

### 无法核实（需补充材料）

四个 trio 各自的杂合子人数（`Table s11` 未提供）与交互检验的有效自由度；cg21252175 复现集 P = 7.76×10⁻¹¹ 所对应的参数；发现集 1663 与 1607 之间、复现集 652 与 645 之间的人员流失原因；置换检验的次数（P 值出现 1.00×10⁻⁵ 这个下限，提示置换次数为 10 万）；全局置换检验的具体构造与 FDR 的计算方式；亲源推断的准确率数字（正文只写"with high accuracy"）；两个甲基化批次的芯片与试剂批号；ORM 主成分的数目与解释方差；79 个表型各自的样本量（指向 `Table s8`）；ORCADES 的伦理批号；`Table s1` 里 75 个环境变量的具体编码与缺失率。以上几项分别决定交互检验的可靠性、复现的可信度、以及表型关联的解释，正文均无对应材料。

DeepSeek
