# 人类植入前上胚层干细胞与 8 细胞期类胚胎细胞的诱导方案（*STAR protocols*，2024）
证据基础：全文（*STAR protocols*，2024；DOI: 10.1016/j.xpro.2024.103446，PMC 正文 HTML）

## 第一遍：配方算术、时间线与统计口径

### 胚胎体培养基的配方加不平

"Materials and equipment" 一节里 "Embryoid bodies formation medium" 表给出的组成是 KnockOut DMEM 484 mL、KnockOut serum replacement 100 mL、L-glutamine 5 mL、nonessential amino acids 5 mL、2-mercaptoethanol 1 mL、Penicillin–streptomycin 5 mL，表末 "Total" 写 500 mL。六项直接相加是 600 mL，不是 500 mL。这不是抄写笔误可以带过的小事：同一张表把 KnockOut serum replacement 标为 "20% (vol/vol)"，而 20% 在 500 mL 里恰好是 100 mL，反推可知 KnockOut DMEM 应为 384 mL。也就是说 484 与 384 之间差了整整 100 mL。照表操作会得到 600 mL 培养基，血清替代物实际浓度降到 16.7%，L-glutamine、非必需氨基酸、β-巯基乙醇的终浓度同比例下降六分之一。这一配方被用于 "Determine the differentiation potency of prEpiSCs by embryoid bodies formation assay" 与 ci8CLC 的分化能力检验，而三胚层分化正是全文证明 prEpiSC "是当前最好的模拟人类植入前上胚层模型之一"（"prEpiSCs is one of the best current models to mimic human preimplantation epiblast"）的功能学支柱。配方错了，这根支柱的强度就无从判断。

### 基础 N2B27 里维生素 C 与 BSA 两处量纲不成立

同一节 "The basal N2B27 medium" 表的总量同样对不上：234 mL DMEM/F12 加 234 mL Neurobasal 已是 468 mL，再加 5 + 5 + 5 + 10 + 1 + 1 + 1 mL 与 330 μL，合计约 496 mL，表末却写 500 mL。缺的 4 mL 尚可用"补足至刻度"解释，但同一张表里两行的数值本身站不住。其一是 Vitamin C："L-Ascorbic acid (5 mM Stock)" 在上一段被明确规定，5 mM 抗坏血酸约合 0.88 mg/mL，取 1 mL 加入 500 mL 后的终浓度是 1.76 μg/mL；而表中目标写 "100 μg/mL"，两者相差约 57 倍。要真正达到 100 μg/mL，需要约 57 mL 的 5 mM 母液，或把母液浓度改为 50 mg/mL。其二是 BSA："Bovine Albumin Fraction V 50 ng/mL 330 μl"——50 ng/mL 的牛血清白蛋白在细胞培养基里等于没有蛋白，常规用量是 0.1%–0.5%，即 1–5 mg/mL，相差四到五个数量级；而 330 μL 这个体积只有在母液浓度已知时才有意义，正文从未给出 BSA 母液浓度，KRT 里列的 Thermo 15260037 是干粉。两处合起来说明这张基础培养基表没有经过反向验算。基础 N2B27 是 prEpiSC 诱导培养基、GIX、ci8CLC 培养基、blastoid 培养基的共同底座，底座上错两个组分，后面四种培养基的"化学成分明确"（"chemically defined"）这一定语就失去依据。

### "Timing: 2 weeks" 与文中三处时间陈述互相排斥

"Conversion of human embryonic stem cells into prEpiSCs" 一节标 "Timing: 2 weeks"。但同一节正文写 "The domed-shaped colonies are usually formed in two days"，随后写 "When colonies grow up to 70% confluency, passage the cells to a new plate with feeder layers. It usually takes 5 days before passaging"，再写 "After two more passages, stable prEpiSCs will be obtained"，而 Figure 2C 图注明确 "The cells of 4th passage after prEpiSCs induction were used for RT-qPCR"。以每 4 天传一代计，从诱导起算到第 4 代至少需要 5 天诱导加 4 个传代周期，约 21 天，即三周，不是两周。图形摘要里又写 "The induction needs 5 days culture with treatment of prEpiSC induction medium"。于是同一件事在文中出现 5 天、2 周、2 天、5 天、4 代五个数字。对一份 protocol，"Timing" 不是修辞而是排期依据：读者按 2 周安排下游 FACS，实际要到第 3 周才有稳定 prEpiSC，中间任何一步的细胞状态判断都会错位。

### 统计一节只有一句话，全部"显著"没有检验支撑

"Quantification and statistical analysis" 全节为："The relative expression of genes was calculated using ΔΔCT method, data are presented as mean ± SD." 没有说明用了哪种检验、是否校正多重比较、n 是生物学重复还是技术重复。而正文出现 "The expression of TRIM43B, MBD3L3/4/5, DUXA, LEUTX, ZSCAN4 DUX4 was significantly activated in ci8CLC (Figure 3D)" 这样的显著性断言，Figure 2C、2D、3D、3E、4A 五处图注统一写 "n = 3 replicates"。在一份从单孔细胞系出发的 protocol 里，"3 replicates" 最可能指同一孔消化后分三管上机，属技术重复；技术重复只反映移液精度，不能支持"处理引起表达上调"的推断。全文没有出现任何一个 P 值、任何一处误差棒定义（是 SD 还是 SEM）、任何一次独立的诱导批次。若读者按此判断"ci8CLC 的 8C 基因被显著激活"，他依据的其实是三次上样之间的一致性，而不是三次独立诱导之间的一致性。

### 两处"约 70%"没有计数定义

全文的性能数字只有两个，都写成约数。其一是 "About 70% cells survive during a cryopreservation cycle"，其二是 "The efficiency of blastoid formation is about 70%"。前者未说明存活以台盼蓝拒染、还是以复苏后贴壁克隆数计；后者未说明"形成"的判据是出现腔、还是腔加 ICM 加 TE 三者齐备。两处都没有 n、没有批间范围、没有失败批次的记录。值得注意的是文中另有 "70% confluency"、"70%–80% confluency" 反复出现，两个 70% 与传代阈值同值，读者无法排除这是把操作阈值误写成了产率。对一份以"可重复"为卖点的方案，唯一两个定量产率都不可核，等于没有性能指标。

### GFP 阳性率的区间前后不衔接

摘要与图形摘要都写 "0.1%–1% of 8C::GFP+ cells (with strong signal) can be isolated"，而 "Optimized culture of ci8CLCs" 一节写 "The percentage of GFP+ cells increased from less than 1%–4% in ci8CLC medium (Figure 3C)"。"less than 1%–4%" 这个表述本身歧义：可读作从不足 1% 升到 4%，也可读作落在 1% 到 4% 之间。若按前一种读法，提升约 4 倍；按后一种读法，提升幅度无法计算。分母也未定义——是占全部活细胞、占全部门控细胞，还是占 GFP 通道可分析事件。同一篇里 0.1%–1% 与 1%–4% 两个区间仅在一端相接，读者无法判断这是同一个量的前后测量还是两个不同实验的条件差异。

### 无法核实（需补充材料）

Embryoid bodies formation medium 与 basal N2B27 两张表的最终定容方式；维生素 C 与 BSA 的真实母液浓度；prEpiSC 从诱导到第 4 代的实测天数；"n = 3 replicates" 属生物学重复还是技术重复；两处"约 70%"的计数方法与批间离散度；GFP 阳性率的分母定义与门控策略；每个比较的检验方法与效应量——正文与可见表格均未提供，本批判无法核实。

DeepSeek
