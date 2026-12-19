# 复杂遗传位点中功能调控元件的内源性精细定位与优先级排序（*Cell Genomics*，2025）
证据基础：全文（*Cell Genomics*，2025；DOI: 10.1016/j.xgen.2025.100982，PMC 正文 HTML）

## 第二遍：证据强度与结论边界

### "完美连锁中的多重因果"证明的是区域，不是变异

摘要的第一句结论是"We demonstrated the prevalence of multiple causality in perfect LD (pLD) for independent expression quantitative trait loci (eQTLs)"，正文的对应数字是"41.1% contained multiple (2–6) causal eCREs"与"33.3% of the total significant pLD signals incorporated ≥2 causal eCREs targeting the same gene(s)"。这两句话在逻辑上需要分清两个层次：pLD 意味着同一区域内若干变异在人群中完全共分离，统计上无法区分谁因谁果；而 CRISPRi/a 扰动的是"LEV ±50 bp"的区域，被扰动的是染色质状态，不是等位基因。因此实验能证明的是"这个区域内有两个以上各自独立可影响表达的调控元件"，不能证明"该 eQTL 有两个因果变异"。前者是生物学发现，后者是遗传学结论，而摘要与标题的措辞落在后者。作者在 `Limitations of the study` 里承认"cannot accurately assess the genetic effects at the variant and allelic levels"，这段自我限定应当被移到摘要里。

### 四分之三的命中没有被任何 eQTL 佐证，解释只能靠推测

`Fig. 3A` 的核心数字是"25.4% (39/153) overlapped with eQTL-eGene pairs in GTEx or eQTLgen"。作者的解释是"suggesting that many significant CRISPR perturbation hits were missed by current eQTL mapping in whole blood"，并进一步用 QTLbase 的多组织整合来补充（"revealed more overlaps"）。这个解释有可能成立，但另一条同样自然的解释没有被认真处理：CRISPRi/a 在 HAP1 里造成的染色质改变可能影响到邻近基因，而邻近基因与 eGene 未必是同一个。文中对脱靶只写了一句"these findings are based on the assumption that most CRISPRi/a perturbations faithfully recapitulate the genetic effect at the targeted site without significant off-target effects"，既没有做 GUIDE-seq 或 CIRCLE-seq 这类脱靶检测，也没有用不靶向任何序列但含相同 PAM 的对照 sgRNA 来估计背景。在缺少脱靶评估的前提下，把未重叠的 74.6% 全部归因于"eQTL 漏检"，是把两种解释中的一种当成了默认。

### "三分之一无表观标记"这个数字完全落在 HAP1 里

摘要写"We found that over one-third of the causal CREs lack classical epigenetic markers prior to perturbation"，正文写"over one-third (36%, 29/80) of significant eCREs and their associated LEVs lacked classical epigenetic marks in HAP1 prior to perturbation"。两句的关键限定词是 in HAP1。HAP1 是白血病细胞系，它的表观谱与任何原代血液细胞都不同；在这些细胞里没有 H3K27ac 或 ATAC 峰，只能说明"在该细胞系的基线下这些区域未被标记"，不能推出"这些元件在人体内是隐藏的调控元件"。文中确实补了一句用 VannoPortal 的跨细胞类型查询（"exhibited minimal H3K36me3 signaling across cell types"），但那只针对 rs73156934 一个位点，29 个 URE 里其余 28 个没有做同样的跨细胞类型核查。从 29 个位点推"widespread UREs across the whole genome"，跨度太大。

### 只有一个 URE 被完整验证，且它的机制仍未落地

`Evaluation of unmarked regulatory elements revealed by endogenous perturbations and epigenomic marks` 一节用 rs73156934 做了四条验证：CRISPRi 使 CALD1 表达下降、RT-qPCR 复现、4C-seq 显示该区域与 CALD1 启动子接触、荧光素酶报告基因显示等位基因特异活性，再加上两个缺失克隆（"HAP1-Δ17 and HAP1-Δ64 represent 17 and 64 bp deletions"）也降低 CALD1 表达。这一套是全文最完整的一条证据链，值得肯定。但它的结论只到"这个 URE 能调控 800 kb 外的 CALD1"，而作者自己写"whether the URE marked by rs73156934 modulates CALD1 gene expression through higher-order chromatin interactions, specific critical TF binding, or even non-coding RNAs requires further systematic and in-depth investigation"。也就是说，连这一个被完整验证的 URE，其作用机制也是开放的。摘要里"we functionally validated one of these hidden regulatory mechanisms"用了 mechanism 这个词，而实际验证的是"这个元件有功能"，不是"这个机制"。

### 单倍体细胞系的优势同时也是一种局限

作者用 HAP1 的理由是近单倍体、背景干净、可解释性强，这在方法上确实解决了二倍体细胞系里"杂合与不完全编辑掩盖遗传效应"的老问题。代价是：HAP1 只有一个等位基因，因此任何"等位基因特异"的结论都无法在同一个细胞里被检验——例如 `Fig. 2E` 与 `Fig. 4H` 的荧光素酶实验虽然做了两个等位基因的报告基因比较，但那是质粒上的实验，与内源染色质无关；`Fig. 5G` 的等位基因效应同理。文中另有一处逻辑需要澄清：既然 HAP1 是近单倍体，那么"pLD 区域内多个变异"在 HAP1 里可能只剩一个单倍型，扰动 ±50 bp 的区域实际上扰动的就是这个单倍型上的序列。这恰恰解释了为什么区域扰动可以奏效，也恰恰说明它无法区分同一单倍型上的相邻变异。

### 计算方法的"失败"结论受金标准质量限制

`Endogenous perturbation effects are poorly predicted via computational predictions and functional annotations` 一节的结论是二十种方法"showed restricted performance"，AUC 约 0.6；Enformer 的富集"though the difference between groups remained small"。这个结论与领域内既有的 MPRA 基准一致，方向上可信。但它的强度受两件事限制。其一，阴性组是未检出的 eCRE，而检出力本身有限（CRISPRa 尤甚），金标准不干净会同时压低真阳性率与 AUC。其二，被评估的阳性只有 80 个 eCRE，其中 29 个是 URE，样本量小到无法做方法间的配对比较；文中也没有给出 AUC 的置信区间或 DeLong 检验。因此"现有方法表现差"应当读作"在本数据上区分度接近随机"，而不是"这些方法在原则上无法预测调控活性"。

### 调控可塑性建立在十一个共享命中上

最后一节的核心观察是"11 eCRE-perturbGene pairs exhibited significance in both CRISPRi and CRISPRa screens"，以及"CRISPRi up-regulated target gene expression in 24% of significant eCRE-perturbGene pairs"。由此得出的结论是"the human genome and chromatin display high plasticity in response to various stimulations at different genomic positions"。24% 这个比例对应的是 129 个 CRISPRi 命中里的约三十对，方向反常（抑制染色质却上调表达）；文中把它部分归因于远端调控与 trans 效应，并做了一个 ChromHMM 状态关联（"a statistically significant association with the TssA active promoter state (p = 0.04, odds ratio = 2.63, Fisher's exact test)"）。单次 Fisher 检验在十八个状态上做，p = 0.04 未经校正，处在临界线上。用这样一组证据去支撑"可塑性"这一提法，只能说提供了一个值得追的线索。

DeepSeek
