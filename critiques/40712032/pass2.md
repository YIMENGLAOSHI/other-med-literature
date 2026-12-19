# 人 iPSC 乳腺模型揭示 BRCA1 突变经 S100P 驱动的干性（*Science Advances*，2025）
证据基础：全文（*Science Advances*，2025；DOI: 10.1126/sciadv.adi2370，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 同一肿瘤里出现 MDA-MB-231 的标志突变

`Fig. 4` 一段写"the mutation of P53-R280k was also detected in the iPSC-MCs-tumor, which is a mutation frequently occurring in clinical BRCA1-mutant breast tumor and was also found in the TNBC cell line MDA-MB-231"，把它当作模型与临床一致性的证据。同一篇的 `Fig. 2E` 又把"MAB-231"（应为 MDA-MB-231）与患者来源 iPSC-MC 形成的肿瘤并排放置。问题在于 TP53 R280K 是 MDA-MB-231 的经典标志之一，一株从未接触过乳腺癌细胞系的 iPSC 衍生肿瘤恰好获得同一个错义突变，概率极低。这不是说数据一定有问题，而是说在缺少短串联重复（STR）身份鉴定、缺少与亲本 iPSC 的配对核型与 SNP 指纹比对的情况下，读者无法排除细胞系交叉污染或样本混淆。论文的补充材料清单里没有 STR 报告，正文也没有提及任何身份鉴定。

### "BRCA1 直接抑制 S100P"缺功能证据

支持这一因果链的是三张图：`Fig. 5K` 的敲低使 S100P 升高（P = 0.00009 与 0.0166），`Fig. 5L` 的过表达使 S100P 降低（P = 0.0101、0.0167、0.0311、0.0041），`Fig. 5M` 的 ChIP-qPCR 显示 BRCA1 结合在 S100P 启动子上（P = 0.0002 与 0.0070，阴性对照 COMT 为 0.4871）。这三项合起来能证明"BRCA1 与 S100P 启动子区有物理结合，且表达量反向变化"，但不能证明"结合导致抑制"。缺的是启动子荧光素酶报告基因（野生型位点与突变位点各一）、缺的是结合位点定点突变后 ChIP 信号与表达量的同步变化、缺的是 BRCA1 结合缺陷突变体的 rescue。正文那句"Since BRCA1 is an established transcription factor, it is likely that BRCA1 binds to the S100P promoter region and inhibits its expression"用了 likely，作者自己知道这是推断，但摘要与讨论都把它写成了既成结论（"we found that BRCA1 mutation–induced carcinogenesis is related to the activation of S100P"）。

### 干性的证据全部是体外替代终点

`Fig. 6` 用 OCT4/SOX2/NANOG/KLF4/MYC 的 mRNA 水平、ALDH1 阳性比例、CD44⁺CD24⁻ 比例、mammosphere 与克隆形成数来定义"干性"。这四项都是替代指标：转录因子高表达不等于功能上的自我更新，ALDH1 与 CD44⁺CD24⁻ 在 MCF10A 这样的非转化细胞里意义有限，mammosphere 形成能力受接种密度与培养基影响很大。CSC 的经典判据是有限稀释系列移植后仍能成瘤，本文没有做任何一次系列移植。更要紧的是，干性实验的主战场是 MCF10A 与 MDA-MB-231，而不是 iPSC-MCs：`Fig. 6D-I` 全部在 MCF10A 上完成，只有 `Fig. 6K-M` 回到 iPSC-MCs。于是"BRCA1 突变经 S100P 激活干性"这条链，在模型细胞与工具细胞之间来回切换，读者很难判断哪一步是在人源疾病模型里观察到的。

### 表型"重现"的判据是形态学与三个受体阴性

模型被称为"recapitulate the transcriptome, clinical genomic alteration, and tumorigenic ability of breast cancer cells"。逐项看：转录组是 `Fig. 2H` 的不对称相关与 `Fig. 3D` 的 PCA 聚类，两者都没有批次校正，也没有与患者本人肿瘤的直接配对比较；基因组改变是 `Fig. 4D` 的超几何检验，比较的是 1 Mb 分箱里突变热点的共分布，而 iPSC-MCs-tumor 只有一个样本（一个肿瘤、一株克隆），"共分布"在这种样本量下几乎只能反映大尺度的染色体偏好；成瘤能力是皮下接种 1 × 10⁷ 细胞后 4 到 12 周取瘤。组织学上 `Fig. 2F` 与 `Fig. 2I` 显示 ER、PR、HER2 三阴性，这与患者的 TNBC 一致，但三阴性是很大一类，不能单独支撑"重演了该患者的肿瘤"。真正缺的是与患者原发肿瘤的同源比对——同一患者的肿瘤组织在 `Fig. 2F` 与 `Fig. 2G` 里出现过，却只用于并排展示形态，没有做表达谱或突变谱的直接比对。

### 药物实验用的不是 S100P 抑制剂

讨论与摘要都把 S100P 写成可成药靶点，`Fig. 5H-I` 的处理组用的是 FPS-ZM1。作者在 `Limitations` 里自己写明"FPS-ZM1 used in this study is not a S100P-specific inhibitor, which blocks not only the interaction between S100P and RAGE but also the binding of other proteins to RAGE, including Aβ40, HMGB1, and S100B"。这段自我限定是诚实的，但它同时说明 `Fig. 5I` 那三个 P 值（0.0267、0.0099、0.0289）无法归因于 S100P。要支持靶点成立，需要 S100P 特异的敲低或降解（已有 shS100P 的成瘤数据，但只在 `Fig. 5E-G` 的脂肪垫模型里）、需要剂量反应、需要证明 FPS-ZM1 的效应在 S100P 敲低后消失（即上位性实验）。三者皆无，而结论句已经写到"preventive and therapeutic drugs"。

### 临床相关性来自公共数据库，混杂未处理

`Fig. 7` 的四个面板分别用已发表数据、cBioPortal 与 GSE131631。`Fig. 7B` 的组织学分级比较给出 n = 6、23、19，P 值 0.006、0.042 与 1.000，其中高级别与低级别的比较反而不显著（P = 1.000），这与"BRCA1 突变肿瘤多为高级别"的预期不符，正文没有讨论。`Fig. 7D` 的 TMB 四分位比较给出六个 P 值，其中两个（0.174 与 0.4310）不显著，两个（0.00097 与 8.76 × 10−09）极显著，方向并不单调。`Fig. 7C` 的 BRCA1 突变频率分四组（n = 247、235、243、236），没有给置信区间。这些比较都在同一批 TCGA 样本上做，分级、TMB、亚型、ER 状态彼此高度相关，论文没有做任何多变量模型，因此"S100P 高表达与 BRCA1 突变相关"这一句，与"S100P 高表达与高级别、高 TMB、basal-like 相关"是同一件事的三种说法。

### 模型的时间尺度与"早期癌变"的主张不匹配

摘要与讨论反复用"early stage of tumorigenesis"与"tumor initiation"。实际的观察窗口是：D0 到 D40 的体外分化（四十天），随后皮下接种 1 × 10⁷ 细胞，4 到 12 周取瘤。人乳腺从启动到临床可检出的癌通常以年计，其中涉及多次打击与微环境选择。本文的模型里只有一次打击（BRCA1 杂合截断），却在四十天内就看到"oncogenic signature"，在数周内就成瘤——这更像"BRCA1 单倍不足加体外培养压力共同导致的转化倾向"，而不是自然病程的浓缩。`Limitations` 里承认"the in vitro simulation of breast tumorigenesis may lack sufficient time"，但没有进一步说明这一点会如何影响"S100P 是早期事件"的推断。若 S100P 的升高是培养适应的产物，那么把它作为携带者的早期诊断标志就会落空，而讨论恰恰提出了这一用途。

### 单一供者的模型被写成"system"

题目与摘要都用了"model"与"system"，讨论写"This iPSC-based breast cancer model can be used for drug screening and identification of diagnostic markers"。但这套系统目前只有一个患者、两个突变克隆、一个校正克隆、一个十岁对照。BRCA1 的致病位点在全基因上散布（c.2253_2254delGT 只是其中一个热点），不同位点产生的截短蛋白在功能上不等价；不同遗传背景对 S100P 的调控也可能不同。用一个家系的一个位点推出"BRCA1 突变乳腺癌"的一般机制，样本层面是不足的。这一点不需要额外实验就能说清：只要在讨论里明确"本模型代表 c.2253_2254delGT 杂合携带者的一个实例"，结论的边界就会清楚很多，而现在读者读到的是普适的表述。

DeepSeek
