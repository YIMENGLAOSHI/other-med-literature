# 靶向肝母细胞瘤细胞系中的 LRH-1 导致增殖下降（*Oncology Reports*，2019）
证据基础：全文（*Oncology Reports*，2019；DOI: 10.3892/or.2018.6793）

## 第二遍：证据强度与结论边界

### 结论里写着抑制"肿瘤生长"，全文却没有一例体内实验

Conclusions 的原句是 "LRA induced cell cycle arrest at G1 phase, and inhibited colony forming ability and tumor growth." 但本文的实验清单只有 CCK-8、克隆形成、软琼脂、PI 流式、免疫印迹与 MTT，没有异种移植、没有原位接种、没有 PDX、没有斑马鱼或鸡胚模型。全文唯一出现"体内"含义的地方是讨论中对 HepT1 染色体 11p 缺失的文献引用。"tumor growth" 这四个字在本文没有任何对应数据，而它是从"体外增殖受抑"跨到"抗肿瘤效果"的关键一步，读者若只看摘要与结论，会把一项细胞学研究读成前临床研究。更麻烦的是，这一表述与摘要的谨慎口径不一致：摘要只说 "inhibited the proliferation and colony formation of cell lines"，结论却多出了"肿瘤生长"，两处口径的差异应当由编辑在校样阶段消除。

### HepT1 的 shRNA 结果在 Results 里不存在，Discussion 却当作既有结果引用

Results 写得很明确："Since HepT1 had low baseline LRH-1 expression, the effects of shLRH-1 were only detected on HepG2 and HuH6 cells." 而 Discussion 写 "silencing LRH-1 by shRNA inhibited cell proliferation and colony formation of HepG2 and HuH6 cells, and, to a lesser extent, HepT1 cells"。HepT1 被敲低后的增殖与集落数据在全文任何图、任何表、任何补充材料中都不存在。这不是措辞含糊，而是把未做的实验写成了做过的结果。同一段还写 "HepT1 ... exhibited less sensitivity to LRA"，那是药物实验的结论，被顺移到了基因敲低实验上。这一处与 Fig. 2 的分组说明直接冲突，读者若按 Discussion 的顺序阅读，会以为三株细胞都做了稳定敲低。更正的方式只有两种：要么补做 HepT1 的敲低并加图，要么把 Discussion 中"and, to a lesser extent, HepT1 cells"整句删去。这类错误在校对阶段本可由"图号—正文—讨论"三者对读发现，说明定稿前没有做这一遍交叉核对。

### 正常来源的肝细胞从未用于 LRA 的毒性测试，治疗窗无从估计

THLE-2 在本文中只出现一次功能：作为 LRH-1 表达基线（Fig. 1A、1B）。它没有被用于 LRA 的剂量-反应，也没有被用于软琼脂或细胞周期。而引言自陈 LRH-1 "is primarily expressed in secretory tissues or tissues with high rates of protein production, such as the liver"，即在正常肝细胞中高表达；LRA 的 IC50 又落在 30–53 µM 这一对小分子偏高的区间。在这种情况下，缺少正常细胞的平行毒性曲线，就无法判断"抑制肿瘤细胞增殖"是否只是"抑制所有增殖细胞"。讨论里 "decrease drug toxicity by allowing lower concentrations of drug to be used" 这句话，恰恰需要这项缺失的数据来支撑。更具体地说，LRA 的 IC50 与多柔比星常用血药浓度之间差了两个数量级，若要在体内达到 30 µM 以上，药物的暴露量与脱靶毒性都需要单独评估，而本文连体外选择性指数都给不出。

### "LRH-1 越高越敏感"由三个点支撑，其中一点还不符合

支持这一结论的是三个 IC50 与三个基线表达量的对照：HuH6 的 IC50 最低（29.66 µM），但其 LRH-1 并非三者中最高；HepT1 的 LRH-1 最低、IC50 最高（53.23 µM），这一点符合预期；HepG2 的 IC50 落在两者之间（40.11 µM）。作者写 "cells with higher expression levels of LRH-1 may be more susceptible to LRH-1 inhibition"，用 n = 3 的细胞系数做了一次未经检验的趋势陈述，且其中一个点与趋势不符。要支持这一命题，至少需要五到八株细胞系的相关分析，或在一株细胞里用梯度敲低/梯度过表达建立剂量-反应。作者在讨论中用"HepT1 存在 11p 杂合性缺失"来解释其低表达与低敏感性，这个解释是事后提出的，既没有在本文中检测 11p 状态，也没有排除 HepT1 与其他两株在分化程度上的差异。

### 肝母细胞瘤的组织学证据缺位，结论只到细胞系层面

全文没有一例肝母细胞瘤患者的肿瘤组织，也没有公共数据集的表达分析；LRH-1 在肝母细胞瘤中"高表达"的比较对象是 THLE-2（SV40 大 T 抗原永生化的人肝细胞），不是正常肝组织或胎儿肝。作者用 ref 22 支持 "HepG2 cell line most accurately mimics human hepatoblastoma"，这是细胞系选择依据，不是疾病表达谱依据。因此摘要 "the mRNA and protein expression levels of LRH-1 were significantly higher in HepG2 and HuH6 cells compared with those in HepT1 cells and control THLE-2 cells" 是准确的，但它所支持的"LRH-1 在肝母细胞瘤中起作用"仍是一个只由两株细胞承载的推断。补一步并不难：肝母细胞瘤的公共表达数据（如 GEO 中的肿瘤系列）足以回答"LRH-1 是否在肿瘤中高于癌旁肝"，本文没有用。讨论引用 ref 22 说明 HepG2 最能代表人肝母细胞瘤，这一条支持的是模型选择的合理性，不能替代表达谱证据。

### CCNE1 的阴性结果没有阳性对照，既不能证实也不能否证

"no marked alterations were observed in CCNE1 expression following LRH-1 knockdown (Fig 3A‑D)"，作者用 "In different cell types, diverse effects can be seen on gene and protein expression" 解释与胰腺癌、结肠癌文献的差异。问题在于本文从未证明其 CCNE1 检测体系在这些细胞中能响应任何扰动：没有阳性对照（如已知调控 CCNE1 的处理），没有报告 CCNE1 引物的扩增效率，也没有给出 Western 的线性范围。在这种条件下，"CCNE1 不变"既不能用来支持组织特异性，也不能用来否证 LRH-1–CCNE1 轴，它是一个信息量为零的读数。若要保留这一阴性结果的解释力，最省事的做法是在同一批细胞里加一个已知能诱导 CCNE1 的阳性对照处理，证明体系能检出变化。文中对 CCNE1 的处理也前后不一：Fig. 3 的图注列了 CCNE1 的引物与蛋白，Results 却只用一句"未见明显改变"带过，没有任何数值。

### 细胞静止与细胞毒性的二分没有对应实验

Results 写 "LRA may inhibit hepatoblastoma cell proliferation as both a cytotoxic and cytostatic agent"，Discussion 进一步写 "LRA may behave as a cytostatic compound at low concentrations" 与 "LRA also exhibited cytotoxic effects at higher concentrations"。但区分二者的标准实验一个都没有：没有活细胞计数与死细胞染色的配对，没有克隆形成率与存活率的分离，没有 caspase 切割或 Annexin V，也没有"撤药后能否恢复增殖"的回复实验。软琼脂里集落减少可以来自增殖减慢，也可以来自接种后早期死亡，本文的读出无法分辨。作者在讨论中把低浓度归为细胞静止、高浓度归为细胞毒，这一划分没有给出对应的浓度阈值，也没有给出两种作用的转捩点，读者无法据此判断 10 µM 究竟落在哪一侧。一个可用的替代设计是撤药回复实验：处理 24 h 后换无药培养基再培养数日，若增殖恢复则支持静止，若不能恢复则支持死亡，成本很低，本文没有做。

### 唯一的对照细胞用的是另一套培养基，表达差异混入培养条件

Fig. 1 的比较对象 THLE-2 与其他三株细胞在培养条件上完全不同："THLE‑2 cells ... were grown in Bronchial Epithelial Cell Growth Medium (Lonza) supplemented with 10% FBS, 1% penicillin‑streptomycin and 50 µg ml‑1 gentamycin ... in PureCol/fibronectin‑coated T‑75 flasks"，而 HepG2、HepT1、HuH6 分别在 MEM、RPMI 1640 与 DMEM 中加 10% FBS 常规培养。THLE-2 是 SV40 大 T 抗原永生化的人肝细胞，本身不是正常肝细胞的等价物，又生长在含多种添加物的专用培养基与包被瓶上。因此"LRH‑1 在 HepG2 与 HuH6 中显著高于 THLE‑2"这一比较，把细胞来源、永生化方式与培养基三种差异叠在了一起，无法把表达差异归因于肿瘤 vs 正常。若改用原代肝细胞或胎儿肝组织，或至少在两种培养基中交叉培养一次，这个比较才有解释力。文中也没有说明 THLE-2 的传代次数，而 SV40 永生化细胞在长期传代后表型会漂移。

### 无法核实（需补充材料）

任何体内抗肿瘤实验（异种移植、原位、PDX）；HepT1 的 shRNA 敲低数据；THLE-2 或其他正常肝细胞在 LRA 下的剂量-反应与选择性指数；五株以上细胞系的 LRH-1 表达与 IC50 相关分析；肝母细胞瘤患者组织或公共数据集的 LRH-1 表达；CCNE1 检测体系的阳性对照与引物效率；区分细胞静止与细胞毒性的撤药回复、Annexin V 或 caspase 数据；HepT1 的 11p 状态检测；THLE-2 的传代次数——正文与图注均未提供，本批判无法核实。

DeepSeek
