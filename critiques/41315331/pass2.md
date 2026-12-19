# 宿主 DNA 富集样本的高分辨微生物组分析：不经宿主去除的 2bRAD-M（*npj Biofilms and Microbiomes*，2025）
证据基础：全文（*npj Biofilms and Microbiomes*，2025；DOI: 10.1038/s41522-025-00851-2，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### "不去除宿主"其实是"在计算机里去除宿主"

标题与摘要把卖点定在"without prior host depletion"，而流程一节写"Residual host DNA interference is reduced by excluding reads that match precomputed host-derived motifs"。两层意思需要分开：实验台上确实没有做宿主去除，但分析阶段仍要以人类基因组为参照把宿主来源的标签剔掉，这一步依赖宿主参考序列的完整性与版本。换句话说，2bRAD-M 把宿主去除从湿实验搬到了比对环节，省掉的是样本处理的时间与 DNA 损耗，不是"宿主干扰"这件事本身。这个区别在结果里有具体后果：正文用宿主 reads 比例做方法间比较（"mean host reads: 79.56% vs. WMS's 93.35%; p < 0.001"），而 79.56% 是剔除之后的结果还是剔除之前的原始读数，正文没有说清。若为前者，则两个数字的分母定义不同，"enrichment"的强度就无法直接相比。

### 数据库不统一被承认了，但只承认了一半

讨论里有一段很诚实的自陈："2bRAD-M's performance is highly contingent on database selection. In this study, GTDB was uniformly applied to both 2bRAD-M and 16S data types. By contrast, WMS profiling tools (e.g., MetaPhlAn4) typically utilize distinct reference databases that are not customized for GTDB alignment, leading to potential discrepancies during cross-method comparisons."。这段自我限定在逻辑上同时削弱了两类结论。对 WMS 而言，`Fig. 3d` 那个 52.0% 的低相关系数被归因于"computational pipelines"，作者随后用 (WMS) 2bRAD-M 组合把 R 提到 96.7%——这恰好证明差异来自流程而非测序。对 16S 而言，同样的道理意味着 `Fig. 3b-c` 里 87.4% 与 82.5% 的低值也不能干净地归因于 16S 技术本身：作者为 16S 数据现训了一个 GTDB 分类器，而 16S 的引物偏好、拷贝数变异、V3V4 区长度多态性都不会因为换了数据库而消失，反之亦然。技术差异与流程差异在这篇里始终纠缠在一起，而结论句写的是"computational methods, not sequencing strategies, are the main drivers of profiling variations"——这句话只在 2bRAD-M 与 WMS 之间被验证过，被顺势推广到了 16S。

### 模拟群落的动态范围窄于真实群落

用于验证的 MSA 1002 是"a 20-species uniform genomic mix"，即二十株细菌等量混合、覆盖十八个属。真实唾液群落的物种数在数百量级，丰度跨越五到六个数量级，且大量成员是未培养的。等量混合的模拟群落有两个后果：其一，低丰度检出能力根本没被考验，而在 HoC 样本里最有临床价值的恰恰是低丰度成员；其二，等量混合让 AUPR 这个指标显得容易达标，因为召回率的分母只有二十，漏检一株就是五个百分点，任何方法在这个规模上都难以拉开差距。外加的人类 DNA 同样与实际情形不同：模拟样本里是"mixing the standard MSA 1002 (synthetic community) with 90% and 99% human DNA"，即纯化的人基因组 DNA，而临床样本里的宿主 DNA 是片段化、部分降解、与微生物 DNA 共提取的混合物。90% 与 99% 两个点也只覆盖了 HoC 区间的下端——正文引言自己写 HoC 样本"typically yield over 90–99% human genome-aligned reads"。

### 昼夜波动的统计只做了一次配对检验

`Fig. 6a` 的比较是"9 AM–5 PM"与"9 AM–11 AM"两个时间点组合之间的 Wilcoxon 符号秩检验，图注还特意说明"To ensure visual clarity, time point combinations with non-significant differences (e.g., 9 AM vs 1 PM, 11 AM vs 1 PM, 11 AM vs 5 PM and 1 PM vs 5 PM) are not depicted in the plot"。把不显著的组合从图上删去，只留下显著的两组，会系统性放大"昼夜节律清晰"的印象；四种采样时点本可以组成六个两两组合，删掉四个之后剩下的是经过挑选的对比。正文另写"Both 2bRAD-M and WMS-based profiles captured the diurnal fluctuations in microbial community structure at the genus level (p < 0.01 and p = 0.02, respectively)"，这两个 p 值来自八个人的重复测量，没有做受试者内的混合效应模型或置换检验，也没有报告效应量。

### 八个物种的昼夜下降只在一半样本上被 qPCR 验证

`Fig. 6c` 之后正文写"We identified 58 PC1-associated bacterial species using 2bRAD-M and 19 in WMS profiles showing diurnal abundance shifts, with eight species common to both profiles"，并列出八个物种的 Spearman rho 大于 0.7。随后写"this trend was confirmed by qPCR measurement of P. endodontalis and overall bacteria load in eight samples from four subjects at 9 AM/5 PM time points (selected based on sufficient residual DNA)"。验证只覆盖八个物种中的一个，样本是四个人的两个时点，且"按剩余 DNA 是否充足"挑选——这又是一次按可行性而非随机性取样。相关系数写"Pearson's R = 0.99, p < 0.01"，八个点、两个变量、无区间。八个共享物种里另外七个的昼夜趋势没有任何正交方法验证，而它们全部来自同一套 2bRAD 标签比对，错误是相关的。

### 口腔癌四例没有任何临床背景，却被用来证明泛化

正文对这批样本的全部描述是"Oral squamous cell carcinoma (OSCC) tissues—a common HoC sample—using four tumor samples from our cohort (IRB approval No.: UW 15-239)"，方法里补了一句"Fresh tumor tissues were snap-frozen in liquid nitrogen and stored at −80 °C until extraction"，其余信息为零：肿瘤部位（舌、颊、牙龈）、TNM 分期、是否淋巴结转移、HPV 状态、有无术前放化疗、肿瘤细胞比例。肿瘤细胞比例尤其关键，因为它直接决定宿主 DNA 占比；四例若细胞比例差异很大，`Fig. 5b` 的箱线图就会被样本组成而非方法表现所驱动。讨论写"Importantly, this high accuracy extends to oral cancer tissues—a challenging host-rich (HoC) sample type—substantially bolstering the method's clinical applicability beyond saliva-based studies"，而四例、单一队列、无临床注释，最多只能说"在两个组织类型上跑通了流程"。

### 真菌与古菌只出现在数据库描述里

方法写数据库含"259,388 microbial genomes (254,090 bacteria, 982 fungi, and 4316 archaea), collectively representing 48,475 distinct species"，讨论写该方法"producing species-level bacterial, archaeal, and fungal profiles"。实际的真菌结果只有一句："Although 2bRAD-M further extended this analysis to fungi, identifying species such as Candida albicans, Malassezia restricta, and Vanrija humicola across multiple hosts, none exhibited significant differential abundance (Fig. S15)"，古菌则连一个结果句都没有。数据库里有的基因组数量，不等于方法在该界上的灵敏度经过验证：真菌基因组更大、BcgI 位点密度与细菌不同，标签在物种间的特异性也没有单独评估。把这三点写进"优势"，属于把参考库的覆盖面当成了方法的实测性能。

### 公司员工做供者，利益冲突的写法回避了这一点

`Diurnal saliva sample characteristics` 写"16 participants were randomly recruited from the Qingdao branch of Shanghai OE Biotech Co., Ltd."；`## Competing interests` 写"J.L., L.Z., Q.N. and X.W. are affiliated with Qingdao OE Biotechnology Company but declare no non-financial competing interests"。供者来自作者所属企业，意味着这批样本的采集、保存、测序与质量判定都在同一利益方内部完成，而"哪些样本入选"又取决于 2bRAD-M 自身的 clean data 比例。这层关系本应在讨论的局限性里明说，正文却一字未提；利益冲突段落里"no non-financial competing interests"这句话本身也缺了"financial"，读起来像是模板残留。

DeepSeek
