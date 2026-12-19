# SPAmix：混合人群大规模遗传关联研究的可扩展分析框架（Genome Biology，2025）
证据基础：全文（Genome Biology，2025；DOI: 10.1186/s13059-025-03827-9）

## 研究设计与对照结构

这是统计方法论文，验证由三层构成：模拟实验、UK Biobank 真实数据、All of Us 复现。层数不少，问题在于三层被交叉引用成互相担保——模拟支撑"更准确"，真实数据支撑"可扩展"，复现支撑"通用"，但每一层的对照物都换过。

Results 的「Association analysis in the UK Biobank data」一节给出主比较：SPAmix 纳入 369,314 名全族裔无亲缘个体，SPACoxWB 与 trajGWASWB 只用 308,328 名白人。紧接着一句 "SPAmix was more powerful than SPACoxWB" 把差距归给方法。两组相差约六万人，功效更高是样本量的算术后果，不是校准框架的功劳。要支撑这句话，最少需要一条把 SPAmix 限定在相同白人子集的对照，或对 SPACoxWB 做同规模降采样；文中都没有。

## 三个互不相容的分母

同一白人子集在三处出现三个数：正文 308,328，Fig. 3 图注 281,299，Fig. 4 图注 282,590，三处都标 "~ 83%"。读者若想复算"额外 377 个 locus"，必须先确定比较分母，而这三个数无法同时成立。摘要里那个 377 因此不可复核。

## 模拟规模与零假设的构造

Methods 写 "1,000,000 datasets of phenotypes and covariates were simulated"，按 10^9 量级的检验次数计，Monte Carlo 误差可以忽略，规模不是软肋。决定结论的是零假设怎么造：模拟的零模型固定纳入 "the top 4 PCs"，而真实数据与计算效率一节用 top 10 个 PC 作协变量。协变量数不同，模拟中的"控制良好"不能平移到真实分析。

## 与 SAIGE 的对照停在低显著性水平

「SPAmix and SAIGE show comparable type I error rates and powers」一节，I 类错误在 5×10^-4 下、10^5 次检验评估，功效用 "1000 tests"。全篇其余部分都以 5×10^-8 为界。在 5×10^-4 上"可比"，与在全基因组阈值上可比不是同一命题，尤其当被比较的两者处理稀有变异的机制不同（SPAmix 用 SPA，SAIGE 用近似）。

## 多重比较与事后排除

作者对 21 个性状采用 5×10^-8/21 的 Bonferroni 式校正，但 21 个性状彼此相关（同一批个体、部分表型共享诊断码），Bonferroni 在此偏保守；而 locus 层面的"新增"从未做 FDR，只报计数。All of Us 一节把 "MAF < 0.01" 与缺失 p 值的变异在结果阶段剔除，UKB 一节却未报告同等的变异过滤门槛，两套数据的前处理不可比。

## 计算效率的比较条件

「SPAmix is scalable」把 10,000 个变异的结果外推到 18,583,853 个变异，线性关系的证据在 Additional file 1: Fig. S61，主文未给斜率或拟合优度。gwasurvivr 因不支持 BGEN 而被转成 plink 文本格式，I/O 开销被计入 12.7 倍差距，作者在括号里承认了这一点，但摘要与结论没有带上这个限定。

DeepSeek
