# 人类植入前上胚层干细胞与 8 细胞期类胚胎细胞的诱导方案（*STAR protocols*，2024）
证据基础：全文（*STAR protocols*，2024；DOI: 10.1016/j.xpro.2024.103446，PMC 正文 HTML）

## 结论汇总

**三条核心问题**

1. **两张基础培养基表的算术不成立，且误差落在关键组分上（第一遍发现，最要害）**："Embryoid bodies formation medium" 表六项相加为 600 mL，表末 "Total" 写 500 mL，而 KnockOut serum replacement 标为 "20% (vol/vol)" 又反推出 KnockOut DMEM 应为 384 mL 而非表中的 484 mL；"The basal N2B27 medium" 表相加约 496 mL 却写 500 mL，其中 Vitamin C 一行给 "100 μg/mL 1 mL"，而文中明确定义的母液是 "L-Ascorbic acid (5 mM Stock)"，5 mM 约合 0.88 mg/mL，1 mL 入 500 mL 只得 1.76 μg/mL，与目标差约 57 倍；同一表 BSA 写 "50 ng/mL 330 μl"，比常规用量低四到五个数量级，且未给母液浓度。基础 N2B27 是 prEpiSC 诱导培养基、GIX、ci8CLC 培养基与 blastoid 培养基的共同底座，底座错两处，后面四种"化学成分明确"的配方都失去确定性。

2. **定义"8C 身份"的核心试剂不在资源表，长期维持的证据换了报告基因（第二遍发现，最要害）**：正文称 "The protein level of LEUTX increased dramatically in ci8CLC (Figure 3B)"，但 "Key resources table" 的抗体栏只有 SOX2、OCT4、GATA3、NR2F2、SOX17、SSEA4、TFCP2L1 七种，没有 anti-LEUTX，也没有 anti-DUX4 或 anti-ZSCAN4；同时 "In Figure 5 we have used the cells which contain LEUTX-mCherry reporter from our related article"，Figure 5B 图注亦写 "FACS analysis shows mCherry positive cells"，即"可传 2–3 代仍维持 LEUTX+"这一唯一长期性证据来自另一构建、可能另一细胞系，而 Figure 5 只显示 passage1 与 passage2。定义细胞身份的抗体缺失、维持性的证据跨体系，两项叠加使"ci8CLC 即人类 8C 样细胞"这一命题在本文内部无法自证。

3. **三遍共有的统计与产率口径问题：全文无一 P 值，两处"约 70%"无定义（第一遍发现，重要）**："Quantification and statistical analysis" 全节只有 "The relative expression of genes was calculated using ΔΔCT method, data are presented as mean ± SD."，而五处图注统一写 "n = 3 replicates"，在单孔来源的细胞实验中最可能是技术重复；正文却用 "significantly activated" 描述 Figure 3D。性能数字只有 "About 70% cells survive during a cryopreservation cycle" 与 "The efficiency of blastoid formation is about 70%"，均无 n、无计数判据、无批间范围，且与文中反复出现的 "70% confluency" 传代阈值同值。

**可信度评级与判断**

评级：**低**。判断：**需修正后引用**。如需引用，只能这样写：**"该方案描述了以 H9 人胚胎干细胞为起点、经含 BMP4/DZNep/GSK1120212/A419259/XAV939/Go6983 的诱导培养基在饲养层上转换出 prEpiSC，再以 LEUTX 转录起始位点驱动的 GFP 报告基因经流式分选出 8C 样细胞，并在补充 DZNep、CBL0137、AG14361、GSK872、Ac-DEVD-CHO 的 ci8CLC 培养基中短期扩增、聚集成类囊胚结构的操作流程；该文未报告任何统计检验与生物学重复，两处 70% 产率未给计数判据，LEUTX 免疫染色所用抗体未列入资源表，图 5 的长期维持数据来自另一种荧光报告构建，胚胎体与基础 N2B27 两张培养基表的体积与浓度不自洽，故方案的整体流程可作参考，具体配方与'8C 样细胞'的身份判定均须先行验证，不可直接照搬。"**

理由：这份方案并非无价值。它把 prEpiSC 的转换、报告基因构建、FACS 分选、ci8CLC 富集与 blastoid 形成串成了一条完整的操作链，每步都给了 Timing、CRITICAL 与 Note，五种 Troubleshooting 也写得具体（"Try to heat the solution at 40°C with gentle vortex, but try not exceed 50 degrees"），这是 STAR Protocols 体例下合格的部分。作者在 Limitations 里主动承认 ci8CLC "are also transient and can be maintained only 2–3 weeks"，并承认 "the LEUTX-driven transcriptional profiles in the current ci8CLCs are slightly different from those of the human 8C embryos"，这两句是诚实的自我限定，值得记一分。扣分集中在三处：可执行性上，两张培养基表的算术错误、LIF 被列入关键试剂却不出现在任何配方、全文 "step 12 / step 24 / steps 16–17 / STEP 34" 的交叉引用因编号被剥离而全部悬空；证据上，报告基因的特异性依赖一句 "we tested our LEUTX reporter in early human embryos, hESCs as well as somatic cells"，而本文既无该数据也无任何伦理批件表述，"No karyotype aberration was observed in most of prEpiSCs even after 80 passages" 同样无核型图、无检测株数与分裂相数目，"most of" 三字还自行承认了部分异常；推理上，把 "blastoid formation assay" 直接等同于 "Totipotency"，且以 "Select well-formed blastoids" 的主观挑选作为判读，产率的分母因此不可定。另有一处内部矛盾值得单独记下：Limitations 把 ZSCAN4 激活归因于诱导期 DZNep 降低 H3K27me3，但维持培养基 GIX 不含 DZNep，稳定 prEpiSC 仍 "expressed the 8C-specific ZGA genes robustly"，作者未做撤药实验，假设与观察并列却互不检验。

**无法核实清单**

- LEUTX 报告基因在人类胚胎、hESC 与体细胞中的特异性验证数据及其伦理批件号；
- 报告基因的整合位点、拷贝数，以及无启动子/随机片段两种阴性对照是否存在；
- "most of prEpiSCs" 对应多少株、多少中期分裂相、何种核型检测方法；
- "n = 3 replicates" 属生物学重复还是同孔技术重复，以及全部比较的检验方法；
- 两处"约 70%"的计数判据与批间离散度；
- FACS 门控策略、FMO 对照、分选后纯度回测，以及"按大小剔除饲养层"的散射边界；
- anti-LEUTX 一抗的货号、稀释比与验证方式；
- Figure 5 所用 mCherry 构建的序列、细胞系与传代次数；
- blastoid "well-formed" 的评分表、判定人数与是否盲法；
- Table S1 的引物序列与 LEUTX TSS 的 2231 bp 序列（补充材料不在本文本内）；
- 五项资助的机构与项目编号（正文五个括号全为空）。

**最关键的三条修改建议**

1. 重算并重排两张培养基表：以终体积 500 mL 为约束逐项反算，把 Embryoid bodies formation medium 的 KnockOut DMEM 改回 384 mL 或把 Total 改为 600 mL，把 Vitamin C 一行的母液浓度与取样体积改成能得出 100 μg/mL 的组合（或把目标浓度改为实际可达值），BSA 必须写明母液浓度与终浓度（mg/mL 而非 ng/mL）；同时删掉从未使用的 LIF，或在用到它的配方里补上浓度。这一条决定方案能否被照着做。
2. 补齐身份判定与长期维持的证据：把 anti-LEUTX（及 DUX4、ZSCAN4）的货号、稀释比、验证方式写进资源表；把 Figure 5 换回 8C::GFP 体系并给出 passage3 的数据，若必须用 mCherry 构建，须说明两份构建的对应关系与细胞系来源；报告基因至少补"无启动子 GFP"与"随机基因组片段 GFP"两种阴性对照，并给出分选门控图与分选后纯度回测。
3. 把统计与产率说清楚：为每张 qPCR 图注明 n 是独立诱导批次还是同批技术重复，给出所用检验与 P 值；两处 70% 必须写明计数方法、样本数与范围；blastoid 判读改为"预设形态学评分 + 双人独立盲评 + 全部聚集体入统计"，并在正文明确区分"形成类囊胚结构"与"全能性"两个层级。此外，报告基因在人类胚胎上的验证必须补伦理批件号，否则应把这句特异性声明移出结论性表述。

DeepSeek
