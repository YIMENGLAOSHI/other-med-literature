# 强迫症小鼠模型的行为特征差异及其相关脑区（*Behavioral and Brain Functions*，2021）
证据基础：全文（*Behavioral and Brain Functions*，2021；DOI: 10.1186/s12993-021-00177-x，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复核性

### 同一个脑区在同一段里给出两个不同的 t 值

描述 RU24969 组 c-fos 结果的一段，先写 "The PrL and IL, components of the medial prefrontal cortex (mPFC), showed increased c-fos expression in the RU24969-treated group (PrL: t(16) = 4.15, p < 0.001; IL: t(16) = 2.30, p < 0.05)"，同一段末尾又写 "we found that c-fos was elevated in the IPACL in RU24969-treated mice (IPACL: t(16) = 10.63, p < 0.0001; IL: t(16) = 3.94, p < 0.01)"。同一个 IL、同一个 n，t 值一次是 2.30、一次是 3.94。这不可能同时正确：要么其中一处把别的区域（如 AcbC 或 BSTLD）的统计量错标成了 IL，要么两处用了不同的量化或不同的数据集。无论哪种，读者都无法据此判断 IL 的效应量。这类错误出现在全文最核心的结果段，会连带影响读者对整张 c-fos 图谱的信任。

### 拼写与单位错误密集出现在方法段

"Animals" 一节写 "we only used male C57BJ6 mice (8–10 weeks old)"——标准品系是 C57BL/6。同一节写 "12-h light–dark cycle, lights on at 21:00"，若灯在 21:00 亮，则动物处于反相光周期，行为测试的时段与动物活跃期是否匹配、是否在暗期内测试，文中一句未提；而光照时段对小鼠标志行为与 c-fos 基线影响很大。"Chemicals" 之后的实验流程写 "the luminance intensity was maintained at 5w"——瓦特是功率单位，不是照度，应写 lux 或 fc。"Circling behavior test" 写 "SuperMaze (XR-Xmaze, Softmaze, Shanghai, Chian)"，"Chian" 应为 China。"Experiment 2" 写 "The OTC-embedded tissue was cut into 40-μm sections"，OCT 被写成 OTC。"OFT" 段写 "the total time in the inner zoom"，zoom 应为 zone。结果的小标题 "Neuronal activity is not significantly increased in MCPP-treated mice" 下方正文写 "we investigated MCPP-induced c-foc expression"，c-foc 应为 c-fos。讨论段还有 "These results contrasted with those in 8-OH-DPAT mice" 这类指代不清的句子。单看每一处都是小错，但它们在方法段成片出现，会让复现者不断停顿。

### 图注只给统计方法，不给 n 与具体比较

BMC 体例把图注嵌入正文，本文的图注一律是 "Data are expressed as the mean ± SEM. Unpaired t-test, except for the exploration time in the NOR using the paired t-test: **p < 0.01, ***p < 0.001, ****p < 0.0001"。没有写每组的动物数，没有写比较的是哪两组，没有写每个子图对应的指标。读者要反推 n，只能从 t 值的自由度倒算（如 t(22) 对应每组 12 只）。Figure 4 与 Figure 5 的图注甚至没有列出统计方法。对一篇以"多指标、多脑区"为特点的论文，图注本应是最重要的索引，而这里它退化成了一个符号说明。

### 摘要的形容词强于结果

摘要写 "8-OH-DPAT-treated mice exhibited excessive spray-induced grooming as well as impairments in recognition memory"。核对正文：诱导理毛只有总时长显著（"t(23) = 2.22, p < 0.05"），次数不显著（"t(23) = 1.19, p = 0.25"）；NOR 只报了辨别指数（"t(10) = 2.42, p < 0.05"），没有报 8-OH-DPAT 组对新旧物体的探索时间比较。用 "excessive" 描述一个次数不显著、时长刚过 0.05 的结果，形容词强于证据。同类问题还有摘要的 "RU24969-treated mice exhibited repetitive circling, anxiety, and impairments in recognition memory"——转圈在本文中的统计量是 "t(20) = 2.68, p < 0.05"，是三个模型里最弱的一个显著值，而同一课题组另一篇论文报告的转圈差异是 "t18 = 10.93, P < 0.0001"，量级相差极大，本文没有对此作任何说明。

### 全文没有局限一节

讨论从"药物诱导模型多用大鼠、本文补充小鼠模型"一路写到机制与受体分布，最后直接进入结论段，没有任何一段讨论本研究的设计局限。对比之下，同一课题组 2022 年发表的那篇 BDNF 论文设有 "There are some limitations of our study" 专段，说明作者有能力写、也知道该写。本文缺这一节，而它恰恰最需要：三个模型是急性给药、每个测试日的给药次数未交代、c-fos 是相关指标、比较次数超过三十而未校正、c-fos 与行为在不同时点采集。讨论中反而出现了一句自我加冕式的判断："To a certain extent, this was consistent between behavioral and c-fos expression"——MCPP 组的阴性行为与阴性 c-fos 被当作"一致性"的证据，这在逻辑上是把两个阴性结果相加当成阳性证据。

### 引文与数据可得性

正文中多处引用只剩残句："The protocol of the self-grooming test was adapted from."（from 后面没有内容）、"because repetitive action potentials were often accompanied by neuronal c-fos expression ]"（方括号里为空）。这几乎肯定是抽取时参考文献编号丢失，不应算作作者的写作问题，但它使本批判无法核对若干关键前提的出处，例如"8-OH-DPAT 大鼠模型的重复行为可被 SSRI 消除"这一效度依据究竟来自哪项研究。此外，抽取文本中没有 Data Availability 声明，也没有伦理批号（只有 "approved by the Institutional Animal Care and Use Committee of Sun Yat-Sen University"），而 BMC 系列通常要求前者，读者因此无法获取 c-fos 计数或行为原始数据。

### 结构上的一个不协调

文章开头有 "Highlights" 五条（"Three mouse models of obsessive–compulsive disorder (OCD) were established" 等），这是 Elsevier 系刊物的体例，出现在 BMC 系列期刊中显得突兀；同时正文缺少 BMC 常规的 "Availability of data and materials" 与 "Consent for publication" 板块。这种体例混杂提示稿件可能经历过转投，而转投过程中部分板块被删改，却没有补齐目标期刊的要求。这一点从文本内部无法确证，只能作为观察记录。

## 版本与同行评审状态

本文文本取自 PMC 正文 HTML，非出版方 PDF 排版版，因此没有页码、没有期刊页眉页脚，无法凭版式判断所见是出版方定稿还是接收后未排版的稿件。正文未交代该刊采用的同行评审模式（开放评审、单盲或双盲），也未附评审历史、审稿意见或作者回复，评审过程无法核实。文中未见预印本声明、勘误或版本更新说明；考虑到本文结果段存在同一脑区两个不同 t 值这样的内部不一致，若后续有更正，本批判所据文本无法反映，此项无法核实。可以确认的是文章带有摘要分节（Background/Methods/Results/Conclusion）、Highlights、缩略语表与补充材料索引，构成正式发表版本的基本结构。

DeepSeek
