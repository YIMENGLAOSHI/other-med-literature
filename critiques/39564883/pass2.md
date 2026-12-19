# 整合转录组分析揭示精神分裂症表征的新分子标志（*Advanced Science*，2025）
证据基础：全文（*Advanced Science*，2025；DOI: 10.1002/advs.202407628，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 病例对照分类器撑不起"早期精准诊断"

`## 3. Discussion` 的收束句写 "The findings have important implications for clinical practice, potentially aiding in earlier and more precise diagnosis"，`## 4. Conclusion` 进一步写 "suggest new potential therapeutic targets"。前者把一项病例对照的组间判别任务翻译成了临床诊断能力，后者把一组在血与鼠脑中被测出表达差异的基因称为治疗靶点。判别模型的前提是"已经知道谁是病例、谁是健康人，然后看能不能分开"；临床要解决的是"尚不知道诊断的人该不该被诊断为病例"。两者之间缺三样东西：前瞻队列中的阳性预测值、在真实患病率（Introduction 自述约 0.3%）下的校准、以及与其他可用信息（症状量表、病程、家族史）相比的增量价值。本文一样都没有，却用 "characterization" 一词把判别包装成"表征"——这个术语替换让越界显得温和，但证据等级没有因此改变。

### 用药史使"疾病信号"与"状态信号"不可分

`## 5. Experimental Section` 交代 "All patient samples had more than one-month medication-free history, and Dataset 1 consisted of medication-naïve first-episode patients"，对照组则来自不同医院。一月停药并不能消除抗精神病药的长期转录组影响，而 Dataset 1 的"首发未用药"与 Dataset 2 的"停药一月"在生物学上不是同一状态，两者却与外周血表达谱一并进入同一训练与测试流程。更要紧的是对照的来源结构性不同：病例来自精神专科医院，对照来自综合医院体检或社区，采血时间、空腹状态、RNA 提取批次、甚至季节都可能与分组共变。作者用 SVA 处理批次，但 SVA 只能校正已知或可估计的隐藏因子，无法校正"分组与中心完全重合"的设计性混杂——在 Dataset 1 与 Dataset 2 中，组别与招募点几乎是一一对应的。

### 从血推脑、从鼠推人，两条外推都没有桥

外周血与脑组织在本文被当作同一疾病的两个观测窗口：Figure 1 把两者并列进管线，`## 3. Discussion` 用 "demonstrating parallels in expression patterns between human and animal models in both central and peripheral tissues" 概括人与鼠、中枢与外周的"平行"。平行的判定标准是"变化方向一致"，而非表达量、细胞来源或调控机制的对应；血液中的基因表达主要反映免疫细胞构成，脑内则反映神经元与胶质，两者同步变化的合理解释是共同的上游扰动，也可能是外周免疫反应继发于疾病过程。MK-801 是 NMDA 受体拮抗剂，其转录组更像"急性谷氨酸能低传递"的药理状态，与人类 SCZ 的慢性发育性病理相距甚远。把这两条外推合并陈述，会让读者以为中枢证据与外周证据互相加固，实际上它们是两个各自独立、各自薄弱的推断。

### 网络与富集结果的稳健性依赖于三个自定阈值

`## 2.2.1.` 报告自建互作组 "24 178 genes and 2 544 177 interactions"，184 个 DREGs 中 155 个有直接互作，构成 900 条边的网络，与 1000 个随机网络比较 P<1×10−16。`## 2.2.2.` 定义 hub 为"至少 20 个直接互作"，得 8 个基因；ClusterONE 得两个模块，P=0.019 与 P=0.03。这两处需要分开看：与随机网络比较的极显著结果几乎是必然的，因为 DREGs 是从"共有富集通路的基因"里挑出来的，本身已是功能相关基因集合，拿它和随机抽样的 155 个基因比连通性，等于用已知答案考随机对照；而模块的两个 P 值（0.019、0.03）在多重搜索下处在边缘，模块 2 只有 3 个基因（PLXND1、PLXNA2、SEMA7A），却承担了 Figure 4F 关于"突触可塑性、神经发育"的全部解释。hub 阈值取 20 还是 15、模块聚类分辨率取多少，都会改变"19 个关键 DREGs"的名单，而后续的动物验证、通路解释、乃至"新靶点"的提法都建立在这份名单上。正文没有给阈值敏感性分析。

### 唯一具鉴别意义的反例被当作花絮

Figure 7C 的 6 例非 SCZ 精神障碍中，"only methamphetamine-induced psychosis was not differentiated"。对一项声称"specificity for SCZ"的分析，这是唯一一个能检验特异性的观察，也是唯一一个失败点：甲基苯丙胺所致精神病与 SCZ 在临床症状上高度重叠，而模型把它判成了 SCZ，说明判别依据可能是"精神病性严重度"而非"疾病类别"。`## 2.4.` 的标题写 "DREGs Exhibit Characteristic Capabilities and Specificity for SCZ"，正文却把这个反例写成图注里的一句附注。若把 6 例非 SCZ 的构成摊开（抑郁、双相、物质所致精神病各几例），读者本可以判断 79% 的 AUC 究竟在区分什么；现在只能看到一个总数。

### 与既往文献的关系被"我们更全面"的叙述替代

`## 1. Introduction` 批评前人 "the absence of external validation and functional analysis on the identified genes has undermined reproducibility"，`## 3. Discussion` 反复以 "unlike the broad approach of Wang et al."、"Unlike their literature-based approach" 定位自身。这类比较停留在方法描述层面：既没有在同一数据集上复现被批评者的模型，也没有给出任何量化对比（同一测试集上的 AUC 差、基因重叠率）。本文的"external validation"是 30 人的血液样本，"functional analysis"是 9 个基因在 8 只鼠上的 qRT-PCR，用这两个尺度去衡量他人的不足，标准本身需要先被交代。真正可比的信息——184 个 DREGs 与既往报道的 SCZ 差异基因清单重叠多少、与 GWAS 位点重叠多少——正文没有给，只在 `## 2.3.` 用 PRS 的显著性代替。

### 作者自陈的局限与未自陈的局限

`## 3. Discussion` 末段列了四条：基因表达受多因素调控、样本量偏小且以汉族为主、外周血不能完全反映脑内变化、缺 miRNA 等调控数据。这四条诚实，但避开了三处更要害的：其一，差异分析未做多重检验校正；其二，训练集混合了脑与血两种组织；其三，Dataset 3 只有 12 人却承担"特异性"结论。作者用 "Despite these limitations, our model offers significant value in accurately characterizing SCZ" 一句收尾，把已承认的局限与被回避的局限一起打包成了"价值仍在"。承认局限是态度，补齐局限才是证据；目前的状态是前者有、后者无。

### 无法核实（需补充材料）

三个招募点各自的病例构成与对照来源（`## 5. Experimental Section` 只给站点名与总人数）；Dataset 2 与 Dataset 3 中病例的病程、症状量表评分与合并用药；对照组是否做过精神障碍筛查、用何种工具；血液 RNA 的测序深度、RIN 值与批次分布；四个内部测试集的组织归属与各自 AUC 的区间；模块划分的聚类参数与 hub 阈值的敏感性；184 个 DREGs 与既往 SCZ 差异基因清单、PGC3 位点的重叠率——这些决定"表征"能否成立的信息，正文与可见补充材料均未提供，本批判无法核实。

DeepSeek
