# 生活方式与遗传因素修饰人类甲基化组上的亲源效应（*EBioMedicine*，2021）
证据基础：全文（*EBioMedicine*，2021；DOI: 10.1016/j.ebiom.2021.103730，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### Table 1 同时给出三个 P 值列，却没有说哪一列是判定依据

Table 1 的表头依次是"P(dis,t-test)"、"N(dis)"、"P(trio-specific, permutation)"、"Adjusted P(trio-specific. permutation)"、"P(rep)"、"Est(rep)"、"N(rep)"、"Adjusted P(rep, t-test)"。以 cg22592140 行为例：P(dis, t-test) = 1.35E-06，P(trio-specific, permutation) = 1.00E-05，Adjusted P = 1.09E-02，P(rep) = 6.09E-04，Adjusted P(rep) = 2.79E-02。

读者要判断这个 trio 是否成立，需要知道哪一列进入了 `Methods` 所说的"FDR≤0.05"。文中只说"a combination of a global permutation test and mQTL-modifier-CpG trio-specific permutation tests"，没有说两套检验如何组合（是取交集、取更严者，还是分层把关）。更麻烦的是置换 P 值出现了"<1e-5"与"1.00E-05"两种写法：前者是不等式，后者是方程，而 1.00E-05 恰好是 10 万次置换的分辨率下限。一个停在下限的 P 值说明置换次数不足以给出更小的数，而这个下限本身被当作通过阈值的依据。

Table 1 的脚注还写"Adjusted P(trio-specific, permutation): adjusted P(trio-specific, permutation) using Bonferroni method"，而正文说组合了全局检验与 trio 特异检验并控制 FDR。Bonferroni 与 FDR 是两种不同的错误率控制，脚注与正文各说一套。

### 图号在正文里错位，基因名在正文与图注里写法不同

`Results` 描述 cg18035618 的那一段，先写"The methylation level of cg18035618 was significantly modulated by a POEmQTL x Modifier interaction ... (Pdis=9.94 × 10−7, Prep=1.42 × 10−3, t-test, Figure 4, Table 1"，接着写另一个 mQTL 与 SIRT1 的交互"(Pdis=3.68 × 10−10, Prep=1.01 × 10−3, t-test, Figure 4, Table 1"，然后在同一段末尾改写"(Figure 5a)"与"(Figure 5b)"。

而图注显示：Figure 4 是"Regional plot of the modifiable-POE affecting cg18035618 and nearby CpGs within a 20kb distance"（区域图），Figure 5 才是"Both environmental and genetic factors significantly modified the POE of mQTLs on cg18036618"（交互图）。同一段的四个引用里两个指向区域图、两个指向交互图，指向不一致。

Figure 5 的图注把基因名写成了 cg18036618（正确写法 cg18035618，第四位与第五位数字互换），而正文同段用的是 cg18035618。一个位点标识在这种论文里等同于数据索引，写错一位就检索不到。

### 缩写与拼写在关键处出错，说明校读没有覆盖表格与图注

Table 1 的脚注写"Adjusted P (trio-specific, permutation)"，正文图表里又出现"Adjusted P(trio-specific. permutation)"（逗号写成句点）。`Methods` 里写"a successful replication required to both reach statistical significance (FDR≤0.05) and patten consistency"，其中 patten 应为 pattern。`Results` 写"the three CpGs represented hotspots as the targets"之前的一句是"we ranked all mQTL-modifier-CpG trios ... (hopspot CpGs: CpGs with higher chance to be targeted by modifiable POE than other CpGs)"，hopspot 应为 hotspot。

同一个队列名在数据可得性段落里写成 ORCARDES，在同一节标题与其它各处写成 ORCADES。这类错误单独看都不影响结论，但它们集中在表格、图注与队列名上，恰好是读者用来定位数据的三处。

术语层面还有一个更实质的混用。"POE (imprinting)-influenced regions"、"POE (imprinting)-regulated CpGs"这样的写法把亲源效应与基因组印记当作同义词，而文章开头自己也说印记只是 POE 的"major driving force"，不是全部来源。到了 `Discussion`，这个区分又消失了："The reason why POE can be modified is deeply rooted in the unique nature of genomic imprinting"。若 POE 的部分来源不是印记（例如等位特异的转录后调控），那么"修饰 POE"与"修饰印记"是两件事，而全文的生物学解释都建立在后者上。

### 样本量在摘要、方法、表格之间有三个版本，且没有流程图

摘要在 `Methods` 段写"using data from Generation Scotland: The Scottish Family Health Study(N=2315)"；`Population samples` 写"a total of 2315 GS:SFHS participants"，拆分"the discovery dataset(N=1663)"与"the replication dataset(N=652)"；Table 1 里 N(dis) 一律为 1607，N(rep) 为 645 至 647。

三个层级的数字不一致，且没有任何一处解释差额。Figure 2 是研究设计图，图注只有一句"Design of the study. Cov: covariates fitted in the model. Zeng et al.(2019): the study which reported CpGs regulated by POE and the mQTLs that induce the POE for 586 CpGs (reference 4)"，没有一格给出人数：19994 名参与者如何缩到 9526 名有甲基化数据者、如何缩到 7106 名有亲源相位者、如何缩到 2315 名同时具备两者、又如何缩到 1607 与 645。这条链条上有四次大幅流失，正是观察性研究报告规范（STROBE 的受试者流程图）要求逐步交代的内容。

文中没有声明遵循 STROBE 或任何观察性研究报告清单。

### 伦理：一个队列有批号，另一个队列只有"2004 年获得批准"

`Ethics` 一节对 GS:SFHS 写得完整："GS:SFHS study was ethically approved by the Tayside Research Ethics Committee (reference 05/S1401/89). Participants all gave written consent after having an opportunity to discuss the research."

对 ORCADES 只写"ORCADES study received ethical approval from the appropriate research ethics committees in 2004. Informed consent was provided by all participants."。"the appropriate research ethics committees"没有名称、没有批号，无法核对。而 ORCADES 承担了本文唯一的蛋白组分析（940 人、1092 个蛋白、3276 次检验），是表型链条上的一环。

### 关键方法全部在补充材料，正文无法自评

正文对补充材料的依赖度极高：质量控制与预处理在 `Text s1`；环境变量清单在 `Table s1`；候选基因清单在 `Table s2`；置换检验的细节在 `Text s3` 与 `Table s4`；显著 trio 的敏感分析在 `Table s3`、`Table s9`、`Table s12`；79 个表型的清单与样本量在 `Table s7`、`Table s8`；蛋白关联全表在 `Table s13`；位点注释在 `Figure s1`、`Table s10`；杂合子人数在 `Table s11`；MESA 与 GTEx 的相关图在 `Figure s4`。

这意味着本文的核心可评判内容——多重校正如何实施、敏感分析做了什么、每个检验的有效人数是多少——正文读者一概看不到。对一个结论依赖于极少数信号的研究，这等于把审稿与复核的成本全部转移给读者。

数据可得性倒是写得比多数同类论文具体：GS:SFHS 给出受控访问的申请路径与理由（参与者同意条款不允许公开个体数据），ORCADES 明确说明没有伦理批准与同意支持开放释放，并给出数据访问委员会的联系方式。这一节可以照抄作为同类研究的范本。

利益冲突的披露同样具体："Dr. McIntosh reports grants from Janssen, grants from The Sackler Trust, personal fees from Illumina, personal fees from Janssen, during the conduct of the study"。考虑到本文使用的是 Illumina 甲基化芯片，这条披露是必要且及时的；`Role of funders` 也明确写了资助方无角色。这两节加上 `Contributors` 里"YZ and CG directly accessed and verified the underlying data"的分工声明，是本篇报告质量最高的部分。

唯一的落差在于"Summary statistics supporting the conclusions of this article are included within the article and its additional files"。全文做了约 239,572 次交互检验，正文只呈现四个 trio，Supplementary 提供的是筛选后的表，而不是可复算的汇总统计。

## 版本与同行评审状态

本文所据文本为 PMC 正文 HTML，不是出版方 PDF 排版版，因此没有页码、没有期刊页眉页脚，无法据版式判断它是出版方定稿还是接收稿。元数据中没有 peer_reviewed 字段；正文未附审稿历史、评审报告或编辑姓名，*EBioMedicine* 采用何种评审模式在本文中没有交代。是否存在预印本、勘误、更正或版本更新，正文一字未提。可确认的是 DOI 10.1016/j.ebiom.2021.103730、GS:SFHS 的伦理批号 05/S1401/89、资助项目号清单，以及 `Text s1–s4`、`Table s1–s13`、`Figure s1–s4` 这套补充材料的存在；其余版本信息无法核实。

DeepSeek
