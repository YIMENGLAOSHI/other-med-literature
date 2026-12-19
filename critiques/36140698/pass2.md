# 六种法医常见体液/组织 small RNA 图谱的大规模平行测序表征（*Genes*，2022）
证据基础：全文（*Genes*，2022；DOI: 10.3390/genes13091530，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### "低 RIN 也能测"这条建议接近同义反复

结论段写"The results showed that the influence on the sequencing quality by RIN value was limited. Hence, samples with low RIN are also recommended to conduct small RNA sequencing"。但方法里写得很清楚：建库前"purification was performed using electrophoretic separation on a 15% denaturing urea polyacrylamide gel electrophoresis (PAGE) gel. The 18–30 nt gel bands ... were purified"。RIN 描述的是整条 RNA 长度分布，而文库只取 18–30 nt 这一窄窗，切胶步骤本身就把大片段降解产物排除在外，RIN 与最终测序质量本就应当弱相关。作者用"RIN 与测序质量无关"去支撑一条面向法医陈旧检材的推荐，而支撑这一推荐所需要的证据恰恰不是相关性缺失，而是"低 RIN 样本的标志物判定结果与高 RIN 样本一致"。文中五组低 RIN 样本（1.1–2.6）没有与任何高 RIN 对照做过标志物层面的比较，这条建议因此越过了数据。

### 唾液没有 ASM，作者给的理由被自己的 Table 1 否掉

正文写"we did not find ASMs in the SA group, which may be attributed to the low RNA content to some extent"。Table 1 的组均值是：SA 32.23 ng/μL，SK 1.90 ng/μL，VS 270.60 ng/μL，MB 106.00 ng/μL。皮肤组的 RNA 浓度只有唾液的十七分之一，却得到 10 个 ASM；唾液浓度高于皮肤却在六组中唯一"零 ASM"。所以"RNA 含量低"解释不了这个分布。更可能的解释藏在同一张表里：唾液的比对率只有 29.31%，人类 small RNA 读数占比最低，检出灵敏度不足，才导致"没有特异标志物"。作者选了对自己有利的解释，而这个解释与自己的数据相反，并且掩盖了真正的方法学问题。

### 被判为"绝对特异"的两个标志物，自己的数据都不特异

ASM 的定义是"specifically expressed in a certain type of body fluid/tissue"，即在六组里只在一组表达。但文中对 miR-203 的描述是"In fact, miR-203 (miR-203a-3p and miR-203b-5p) could be detected in almost all samples, although their expression level differed among samples"，随后仍判它为阴道分泌物的 ASM，理由是"the average expression level of miR-203a-3p in the VS group was nearly 7 times that in the SA group"。一个几乎在所有样本里都能检出的 RNA，在定义上就不是绝对特异，只是相对富集；把它写进 Table 2 的 ASM 栏，会让使用者误以为它可以单独用于六选一。同类问题出现在 miR-144："In our study, miR-144-5p and miR-144-3p had high expression levels in both the MB and VB groups"，作者仍把 miR-144-3p、miR-144-5p 列为月经血 ASM。作者对这两处的处理方式是"选择更有利的比较对象"——miR-203 用 SA 作参照，miR-144 用 MB 的高值作论据，而不是回到"是否在其余五组都低"这个定义上。

### 与他文不一致时，默认的归因方向是别人错

讨论用大量篇幅处理与既有文献的冲突：miR-203 被前人当作唾液标志物、miR-144 被他人当作静脉血标志物、miR-484 被他人用作参考基因、miR-135b 在本文"not specific to any of the six stains"、piR-55521"was not observed in our study"、piR-001207"not selected as an ASM due to non-significant expression difference (log2 FC: 1.30; q-value: 0.52)"。对每一处冲突，给出的解释基本都是"Some previously reported biomarkers could be false positive because of bias from PCR or sequencing. Another reason that could not be ignored is individual variability"。这个归因是单向的：从不考虑本文自身 n=5、比对率偏低、UMI-RSEM 混用可能造成假阴性。piR-001207 的 log2FC 1.30、q=0.52 恰好说明在本数据里该 RNA 的组内变异很大，而作者把它读成"他人结论不成立"。

### "首次"的落点被自己引用的文献削弱

摘要写"snoRNAs were reported first in forensic genetics"，正文写"now that the sno/snRNA have been discovered as ASMs for BFID for the first time here"。同一段却引用了两条相反方向的前期工作："In 2020, MaCann et al. reported cell-type-specific H/ACA snoRNA abundance in the mouse"与"Tomaž Bratkovič et al. found that SNORD115 and SNORD116 were brain-specific snoRNAs"。也就是说，"snoRNA 具有组织特异性"这一前提早已有报道，本文新增的只是"在法医六种检材中以 ASM 形式列出"。把后者表述为"首次"尚可，但摘要的"snoRNAs were reported first in forensic genetics"读起来像整个领域此前无人报道 snoRNA，与正文的引用不匹配。全文也没有交代这个"首次"是基于何种文献检索。

### 从 5 名健康志愿者到法医现场，中间的三道验证全部缺席

本文的样本是健康志愿者新鲜采集的体液与皮肤，条件是"fresh"、"−80 °C"、"液氮速冻"、"flocking swab"标准采集。法医实际检材是陈旧、微量、混合、暴露于环境与微生物的斑迹。作者在引言里强调 small RNA 抗降解，却没有在本数据里做任何降解实验；也没有混合样本实验（正文唯一提到混合场景的是方法节里"a rape case that may involve a mixture of semen and vaginal secretion"的举例，属论证设想而非实验）。此外，全部结论基于 MPS 平台，没有一条 RT-qPCR 或独立样本的验证，标志物的可用性停留在"候选"层面。摘要写"offered potential BFID markers that can be applied in different forensic scenarios"，"applied"一词超出了数据能承担的层级。

### 个体差异被当作解释，却没有被测量

文中多处把无法解释的变异归给"individual variability"或"other health factors"：SE004 的表达谱偏离同组、"Individual variability or other health factors could be the reasons for this"；唾液与皮肤的组内分散也用同类的措辞带过。但全文没有给出供者的年龄、性别、月经周期、吸烟或用药信息（这些应在 Table S1，正文不可见），也没有做组内方差分解。当"个体差异"既能解释标志物的假阳性、又能解释与他文的冲突、还能解释聚类错误时，它就成了一个不可证伪的解释项。

### 作者自陈的局限

结论最后一句是"In the future, more samples should be investigated to explore and verify the RSMs, ASMs, and reference-gene markers"，承认需要更多样本与验证。未自陈的有三条：唾液/皮肤比对率过低带来的检出偏倚；UMI 计数与 RSEM 标准化之间的口径冲突；没有任何独立平台的验证。

### 无法核实（需补充材料）

供者人口学与生理状态；各组未比对读数构成；ASM 判据究竟按"any"还是"all"执行；聚类与 t-SNE 的参数与量化准确率；独立样本或 qPCR 验证数据；陈旧斑迹与混合样本的实验。以上决定 90 个 ASM 能否被称为"标志物"，正文均未提供，本批判无法核实。

DeepSeek
