# 复杂遗传位点中功能调控元件的内源性精细定位与优先级排序（*Cell Genomics*，2025）
证据基础：全文（*Cell Genomics*，2025；DOI: 10.1016/j.xgen.2025.100982，PMC 正文 HTML）

## 第一遍：实验设计与统计

### 只用一个细胞系，却去验证七套血液 eQTL

全部扰动实验在"HAP1"里完成，作者给的理由是"HAP1 cells, which offer near-homozygous backgrounds and defined chromatin baselines"，这在方法上确实聪明：近单倍体让等位基因效应的解读简单很多。但被验证的信号来自七套血液数据集——"GTEx v.8 whole-genome sequencing (WGS)-based eQTLs (670 whole-blood samples)"、Geuvadis 的 445 例类淋巴母细胞、BLUEPRINT 的 190 例单核、196 例中性粒与 165 例 CD4⁺ T 细胞、TwinsUK 的 523 例 LCL 与 246 例全血。HAP1 是慢性髓系白血病来源的细胞系，其转录因子 repertoire、染色质基线与血液原代细胞相差甚远。因此"这个 eQTL 位点的因果元件在 HAP1 里能被扰动出表达变化"与"它在全血里是因果的"是两个命题，本文的桥接方式是"25.4% (39/153) overlapped with eQTL-eGene pairs in GTEx or eQTLgen"，其余四分之三的命中既无法被血液 eQTL 佐证，也无法被排除——它们可能是细胞系特异的，也可能是假阳性。

### ±50 bp 的区域扰动与"精细定位"这个标题不相称

eCRE 的定义是"eCRE, ±50 base pairs [bp]"，每个 eCRE 设计"2–3 single-guide RNAs"。dCas9-KRAB 或 dCas9-VP64 结合后造成的染色质修饰可波及数百 bp 到数 kb，而 sgRNA 本身的靶向窗口也有二十余 bp。用这样的分辨率去区分"perfect LD (R2 = 1)"里两三个相邻变异的功能差异，实际上做的是"区域级"的扰动。作者在 `Limitations of the study` 里写得很直白："CRISPRi/a-based epigenetic perturbation cannot accurately assess the genetic effects at the variant and allelic levels, nor can it distinguish between closely located genetic variations (e.g., less than 1 kb). Although our preliminary Multiome CROP-seq experiments indicate that CRISPRi/a perturbations predominantly affect chromatin accessibility near targeted sites, the achievable fine-mapping resolution remains difficult to determine."。这段话与标题里的"fine-mapping"、摘要里的"fine-grained genetic effects"形成了明显的张力：论文证明的是"同一 pLD 区域内存在多个有功能的调控元件"，而不是"定位到了具体的因果变异"。

### 三个 MOI 被当成三个生物学重复

正文写"lentiviral vectors were transduced into selected monoclonal cell lines at different MOIs as three replicates"。三个 MOI 用的是同一批单克隆细胞、同一个 sgRNA 文库、同一天做的 10x 建库，差别只在感染复数。这属于技术重复，不含生物学变异（不同细胞批次、不同供者、不同培养代数）。把 MOI 当重复，方差会被低估，FDR 会被低估；而全文的显著性都建立在"three replicates"上。更合适的设计是用三批独立的细胞（不同代次或不同克隆）做生物学重复，把 MOI 作为协变量。

### 两个扰动的功效差了三倍，被当成生物学差异

CRISPRi 与 CRISPRa 用的是同一个 sgRNA 文库，但细胞数差得很远：`Fig. 1C` 给出"Median values per cell were 35 sgRNAs and 2,706 cells per perturbation (CRISPRi) and 10 sgRNAs and 688 cells per perturbation (CRISPRa)"。每个扰动的细胞数差约四倍，每个细胞的 sgRNA 数差三倍半。结果就是"129 from CRISPRi"对"38 from CRISPRa"。这个差距在文中被部分解读为生物学差异，讨论里写"we found that CRISPRi has better effects than CRISPRa in driving changes in gene expression"，并引用了 CRISPRa 依赖基础表达与染色质状态的文献。但同样的差距完全可以由检出功效解释：若两套数据的效应量分布相同，仅细胞数差四倍就足以造成数倍的检出数差异。要论证"CRISPRi 更有效"，需要把两套数据下采样到相同的细胞数与 sgRNA 数再比较，或者报告每对的可检出概率。

### 一百五十三这个数与两个分项对不上

正文写"In total, 153 significant pairs of an eCRE and its perturbable gene (perturbGene) (false discovery rate [FDR] < 0.1; Table S4) were identified: 129 from CRISPRi (Table S5) and 38 from CRISPRa (Table S6), involving 80 distinct eCREs"，后面又写"11 eCRE-perturbGene pairs exhibited significance in both CRISPRi and CRISPRa screens"。129 加 38 是 167，减去 11 对共有是 156，与 153 差三对。差额可能来自第三套去重（如同一 eCRE 在不同 MOI 下的合并），但正文没有交代合并规则。对一个以"有多少个因果元件"为核心计数的研究，总数与分项不闭合会让所有百分比（41.1%、45.1%、33.3%、17.6%、60.8%、21.6%）的分母变得不确定，因为这些百分比的分母时而是 153，时而是 51，正文没有逐处说明。

### 阴性对照选的是"未检出"，而不是"已知无功能"

评估二十种预测方法时，作者写"Benchmarks of existing computational methods in predicting causal eCRE-associated LEVs, with non-significant LEVs as negative controls"（`Fig. 4A`）。这里的"non-significant"来自本文自己的扰动筛选，而筛选的检出力有限（尤其 CRISPRa 只有 688 个细胞/扰动）。把"没检出"当作"无功能"，会把一批真实的因果元件放进阴性组，从而系统性压低所有方法的 AUC。文中报告"area under the receiver operating characteristic curves (AUCs) close to 0.6"，并把这一结果与"previous benchmarks using MPRA data"相对应，但 MPRA 的阴性对照通常是设计好的随机序列或已知失活序列，与这里的"未检出"性质不同。0.6 这个数字因此不能直接读作"计算方法无用"。

### TSS 距离的比较混入了选择效应

`Fig. 3F-G` 的核心数字是"LEVs from CRISPR perturbation hits were farther from TSSs (mean: 410 kb) than conventional eQTL LEVs (mean: 26 kb, p < 2.2e−16, two-sided t test)"。这个比较有问题：进入扰动实验的 LEV 是先经过筛选的——要求"LEVs were each >1 kb apart"、要求所在 eGene 在 HAP1 中高表达（"highly (top 20%) expressed"）、要求可被 CRISPRi/a 靶向。这些条件会系统性地保留远端元件、剔除启动子附近的密集变异。对照组"conventional eQTL LEVs"则是全基因组的分布，没有经过同样的筛选。两组之间的 410 kb 与 26 kb 之差，因此至少有一部分是选择造成的，而不是"CRISPR 方法对远端调控更敏感"这一生物学结论。正确的比较应当在同一批候选 LEV 内，比较"被检出"与"未被检出"的 TSS 距离。

### 相关性验证的样本只有十六对

`Fig. 1F` 的验证是"Consistence between perturbation results and RT-qPCR results for 16 randomly selected causal eCRE-perturbGene pairs"，正文给出"R = 0.8, p = 6.55e−12, two-sided t test"。16 个点、一个相关系数，没有置信区间，也没有报告这 16 对里有没有方向相反的个例；R = 0.8 意味着约三分之一的方差未被解释，而单个 eCRE 的效应量本来就不大。这一段是全文唯一的"随机抽样验证"，它的样本量决定了整篇筛选结果的可信度上限。

DeepSeek
