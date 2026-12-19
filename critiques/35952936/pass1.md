# 多种小鼠组织中 tRNA 转录组与翻译组的动态图谱（*Genomics, Proteomics & Bioinformatics*，2023）
证据基础：全文（*Genomics, Proteomics & Bioinformatics*，2023；DOI: 10.1016/j.gpb.2022.07.006，PMC 正文 HTML）

## 第一遍：实验设计与统计

### 每个组织只有两只小鼠，差异表达却报了五百多个基因

正文写"we obtained total RNA samples from three tissues (brain, heart, and testis) of adult male CMV-Cre:RiboTag mice, and generated tRNA libraries for DM-tRNA-seq with two biological replicates"。三个组织、每个组织两个生物学重复，共六个样本。随后的差异表达是"Among the 224 detected tRNA isodecoders with unique sequences, 131 (58%) of them had significantly differential expression [false discovery rate (FDR) < 0.05] across the three tissues"。DESeq2 的离散度估计依赖组内重复数，两组各两个样本时，离散度只能靠跨基因的收缩来借力，得到的 FDR 在小样本下偏乐观。更要紧的是，两个重复无法区分"组织间差异"与"个体间差异"：如果两只小鼠的 tRNA 池本身就相差很大（品系、年龄、饲养批次、取材时间都可能造成），那么 131 个"差异表达"里有多少是组织效应，无法判断。文中没有报告任何个体间的方差分解，也没有给出效应量的分布。

### 脑组织的可重复性差被一句话带过

正文自己写"we noted that the tRNA expression pattern of the brain tissue is less reproducible than that of the heart and testis, possibly reflecting the higher cell heterogeneity of the brain"。这句话点出了本文最关键的一处混杂，却没有被当成问题处理。脑是全组织匀浆，包含神经元、星形胶质、少突胶质、小胶质与血管内皮等多种细胞，其 tRNA 池是这些细胞按丰度加权的平均；心脏与睾丸的细胞组成相对简单。三个组织之间的"tRNA 池差异"，因此至少有一部分是"细胞类型组成差异"。作品要论证的是"组织特异的翻译调控"，而实际测量的是"不同细胞混合物的平均 tRNA 水平"。若要拆开，需要细胞类型特异的取材（如分选神经元或胶质）或单细胞层面的 tRNA 测量，本文两者都没有。

### 置换检验的零假设与要回答的问题错位

`Fig. 2D` 的分析是"we performed permutation analyses by randomly permutating anticodon of the isodecoders and regrouped them into isoacceptors according to the permutated anticodon. We found that the observed mean CV of the isoacceptors among tissues was greater than 86% of 10,000 permutations, indicating a non-significant difference"。这个检验的零假设是"把 isodecoder 随机分配到反密码子组"，而真实的分组不是随机的——同一反密码子的 isodecoder 在序列与基因组位置上高度相关。检验结果"观测值大于 86% 的置换"意味着 p 约为 0.14，作者据此写"the dynamic expression of isoacceptors is simply a reflection of the dynamic expression of isodecoders"与"although not so remarkable, the dynamic expression of isoacceptors is genuine"。这两句互相矛盾：前半句说"只是反映"，后半句说"是真实的"。而且 p = 0.14 这个数值本身没有被写成 p 值，只写"86%"，阈值也没有在方法里预先声明。

### 另一个方向的置换给出了更强的数字，却被描述成"被禁止"

`Fig. 2G` 的 RSAU 分析方向相反："The mean CVs of permutated RSAU values greater than the mean of observed CV could be obtained 9957 times out of 10,000 permutations, suggesting that the variations of RSAU values among different tissues are prohibited"。9957/10000 对应 p ≈ 0.0043，比上一个检验强得多，说明观测到的反密码子使用偏好变异确实小于随机预期。但"prohibited"这个词用得过重：一个 p = 0.004 的置换检验只能说明"观测变异小于随机重排下的变异"，不能说明存在主动的抑制机制。同文另外两处（`Fig. 3C-D` 的 isotype）写"greater than all 10,000 permutations"，即 p < 0.0001 的表达方式，但样本只有六个。三处置换检验的 p 值表述方式不同（86%、9957 次、全部），读者难以横向比较。

### 心脏 tRNA 池对所有组织的 HTG 都最适配，这一结果与摘要的表述相反

`Fig. 5B` 的发现被作者原样写出："when we tested the tAI values of HTGs with the tRNA pools from other tissues, we found that the HTGs did not show the highest tAI values based on the tRNA pools of the same tissues. Instead, the tRNA pool of heart had the best adaptation with the HTGs of all tissues"。这是一个对自身假设相当不利的结果：如果 tRNA 池是为本组织的翻译服务的，本组织的 tRNA 池应当给出最高的 tAI。摘要却写"the tRNA adaptation index (tAI) and TE are significantly correlated in the same tissues but not between tissues"，把 `Fig. 5A`（同一组织内 HTG 的 tAI 高于 MTG 与 LTG）当成了主要证据，没有提 `Fig. 5B` 的反例。两句之间的落差，是本文最需要解释却没有解释的地方。

### 氨基酸组成的相关只有三分之一显著

`Fig. 6B` 的三个相关系数是"a positive correlation between the amino acid composition and the tRNA isotype expression in heart (P = 0.023), and trends of positive correlations in brain (P = 0.067) and testis (P = 0.11)"。三个组织里只有一个达到常规显著水平，另外两个是趋势。摘要写"tRNA expression and the amino acid composition of translating peptides are positively correlated in the same tissues but not between tissues"，用的是复数"tissues"，读者会以为三个组织都成立。二十种氨基酸的相关分析没有做多重比较校正；`Fig. 6C` 的跨组织分析写成"non-significant correlation"，同样没有给具体系数与区间。

### 检出率只有注释数的一半，丢失的部分没有被讨论

引言说小鼠基因组有"401 annotated tRNA genes"与"47 isoacceptors"，结果里检出"224 detected tRNA isodecoders with unique sequences"与"51 groups, including 47 isoacceptors with unique anticodons as well as 4 special tRNA groups"。224 相对 401 是约 56% 的覆盖。方法写"Only reads with unique hits and mapping quality > 10 were considered for further analysis"，而 tRNA 基因家族内部序列高度相似，要求唯一比对会系统性地丢弃多拷贝家族的读段。被丢掉的这 44% 是否随机？如果不随机（例如某些高拷贝家族因序列几乎相同而全部无法唯一比对），那么"组织特异"的结论就建立在一个有偏的子集上。文中没有给出被丢弃读段的比例、按家族分布，也没有比较"唯一比对"与"多拷贝分配"两种策略的结果。

### 翻译效率的定义依赖免疫沉淀效率

方法写"TEs were calculated as the ratios between the FPKMs of IPs and the inputs of RiboTag-seq. Only the genes with FPKM > 1 in both input and IP samples were used"。RiboTag 的 IP 是抗 HA 抗体拉下 RPL22-HA 标记的核糖体，IP 效率在不同组织、不同基因上可能不同；若某个组织的 IP 富集倍数低，该组织所有基因的 TE 会被整体压低，而 tAI 与 TE 的相关性就会混入组织层面的整体偏移。文中给了 `Fig. 4C` 的 western blot 证明 RPL22-HA 在各组织表达并被有效沉淀，但没有给 IP/input 的富集倍数（通常用特定 mRNA 的 qPCR 或 spike-in 估计），也没有给三个组织各自的 IP 效率。"仅保留 input 与 IP 均 FPKM > 1 的基因"这一筛选还会引入选择偏倚：低翻译效率的基因更容易被剔除。

DeepSeek
