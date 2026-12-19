# 中药复方全局定性定量表征的整合策略：以保元汤为例（*Scientific Reports*，2016）
证据基础：全文（*Scientific Reports*，2016；DOI: 10.1038/srep38379）

## 第二遍：证据强度与结论边界

### 化学图谱不是药效物质基础，两者之间没有桥

结论段写 "These findings systematically illustrated the comprehensive chemical composition of BYD and provided the valuable evidences for clarification of the therapeutic material basis and action mechanism of this formula"，讨论末段又用六种已知活性成分（人参皂苷 Re、Rb1、Rg1，黄芪甲苷 IV，毛蕊异黄酮，甘草酸，异甘草素）串起"心血管保护"的文献背景。但本文没有做任何生物活性测定：没有细胞实验、没有离体血管实验、没有动物模型，也没有把任何一组化学成分与效应做关联。"药效物质基础"在这里只是一个修辞，实际交付的是成分清单与含量表。这并非本文独有的问题，许多中药化学谱系研究都止步于此；但当摘要与结论反复使用"therapeutic material basis"时，读者容易把"成分清楚"误读为"成分与疗效的对应关系已经建立"。两者之间至少还差一步：把某一组成分的系统暴露（血中浓度、代谢物）与药效指标放到同一个实验里。

### "236"这个数字在引用时最容易被读高

作者在摘要中写 "As many as 236 compounds were plausibly or unambiguously identified"，"plausibly or unambiguously" 这层限定是诚实的，但正文与讨论随后都以 236 作为一个确定量使用（"Altogether, 236 compounds were identified from BYD"）。读者若只读摘要，会把它当作 236 个已确证成分；若细看 Table 1 的标注体系（* 表示有对照品、C 表示 UNIFI 鉴定、m 表示 Qtrap 多种筛查模式），会发现其中大部分属于"推测"。这一数字的可用边界应当写成"49 个确证 + 187 个推测"，而不是一个整数。这种分层在数据库录入与综述引用中往往是第一道信息损耗：数字被抽出来、限定被留在原文，几年之后就变成了"保元汤含 236 种成分"这样的确定表述。作者本可以在摘要里就写成"49 个确证、187 个推测"，代价很小，效果很大。

### 用单味药平行测定来"证明"成分来源，推理跨了一步

正文写 "The sources of the components detected in BYD were proved by parallel measurement of the single herbal medicines (see Table 1 and Supplementary Fig. S6)"。单味药里检出某成分，只能说明该药材含有它，不能说明复方中的这一峰就来自该药材：煎煮过程中成分可能降解、转化、成盐或被吸附，同一保留时间也可能对应不同来源的异构体。要坐实来源，通常需要缺味阴性复方（去掉一味后该峰消失）或加味实验。作者用的"平行测定"是必要条件，不是充分条件，而"proved"一词把它写成了后者。这一环在复方研究中并非苛求：缺味阴性复方是通行做法，成本不高，且能同时排除"同一保留时间对应不同化合物"的误判。本文既未做缺味实验，也未用标准品加标确认该峰的身份，来源归属因此只是合理推测。

### "复方中含量高于单味药"可能是基质效应

讨论写 "the content of isoflavonoids and astragalosides in BYD was significantly greater than those in the single herbs based on direct comparison of the peak areas. ... some new compounds, such as ginsenosides SPG-1 and SPG-24, along with licorice saponins SGU-2, SGU-25, and SGU-39, were revealed in BYD, which are found in trace amounts in Ginseng Radix and Glycyrrhizae Radix but in higher amounts in BYD"。峰面积直接比较未做内标归一，也未考虑不同基质对电离的抑制或增强；复方提取液的基质复杂度远高于单味药，"峰更高"既可能是浓度更高，也可能只是离子化更有利。这一结论若要成立，必须用同一内标、同一稀释倍数做基质匹配比较。这一条对"新成分在复方中更高"的论断尤其关键：所谓"新出现"的峰，也可能只是单味药提取液中该成分低于检出限，而在复方中因基质不同被增强到可见。若不排除这一点，讨论中"复方并非单味药的简单叠加"这一结论就缺少实证基础。

### 定量只覆盖百分之十五，标题却写"全局定量"

摘要的表述是 "175 compounds were quantified or relatively quantified by the scheduled multiple reaction monitoring (sMRM) method"，正文进一步说明其中 36 个为绝对定量、139 个为相对定量。相对定量没有对照品，只是以内标归一后的峰面积比值，无法换算成含量，也无法在实验室之间比较。相较 236 个被鉴定成分，真正有绝对含量的是 36 个，约一成五。方法学论文用"global qualitative and quantitative profiling"作标题，读者会预期覆盖全部或大部分成分，实际覆盖度与标题之间存在明显落差。这一落差对使用者的影响是具体的：若有人想用本文数据做"保元汤中某成分含量"的估算，只有 36 个成分可以；其余 139 个只能给出"某批中相对更高或更低"的判断，无法换算成质量分数，也无法跨实验室比较。

### 指标成分能否承担质控，本文的设计回答不了

作者建议 "it is usually feasible to conduct quality control of TCMFs by monitoring tens of components"，并以 36 个成分为例。但六个批次的含量波动很小（多数成分的批间差异在 10% 以内），这是因为它们来自同一批药材；换句话说，本文展示的是"同源样本重复测定的精密度"，而不是"不同来源样本的判别力"。要证明这 36 个指标可用于质控，需要至少纳入产地、采收期或炮制方式不同的真实商品批次，并证明这些指标能把这些批次分开。本文没有这样的样本集。更值得注意的是，若真要做批间判别，指标成分的选择也应随之改变：本文的 36 个成分是按"代表性与含量高"挑选的，而质控更关心"能区分批次"的成分，两者的筛选逻辑并不相同。作者没有讨论这一区别。

### 值得肯定：方法链条的分层设计清楚

撇开上述问题，文章的技术路线是清楚的：先用 Q-TOF 的 MSE 数据配合 UNIFI 做自动化初筛（113 个主成分，10 分钟内完成），再用 Qtrap 的 pMRM、MIM、Prec 三种 survey 扫描触发 EPI，把共洗脱的微量成分"拆"出来（同一保留时间 17.51 分钟处拆出六个母离子），最后用 sMRM 做大规模定量。Fig. 4 用 807.4、823.4、837.4、955.5、1077.6、1209.6 六个共洗脱离子为例，直观展示了 IDA 相对 MSE 的优势，这是全文最有说服力的一处。若把这一处与前面几处缺陷并置，可以看出本文的强项在"把混在一起的东西分开"，弱项在"把分开的东西量化并归属"。前者是技术问题，后者是设计与报告问题，后者恰好更容易被读者直接引用，因此也更需要在发表时就把边界写清。

### 无法核实（需补充材料）

缺味阴性复方的对照实验；基质效应对"复方含量更高"这一结论的影响；139 个相对定量成分的内标与响应比；36 个指标成分在真实商品批次间的判别力；"possibly new compounds"的结构推断依据；成分来源的同位素或标记验证——正文与所据文本所列补充材料均未提供，本批判无法核实。

DeepSeek
