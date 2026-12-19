# 食蟹猴急性低压低氧脑损伤模型与两种神经保护甾体的转录组药理学（*Zoological Research*，2020）
证据基础：全文（*Zoological Research*，2020；DOI: 10.24272/j.issn.2095-8137.2020.012，PMC 正文 HTML）

## 第二遍：证据强度与外推边界

### "severe brain injury" 由四个替代终点支撑，没有一个是临床诊断终点

全文用于证明脑损伤的指标共四类：行为缺陷评分（0–18 定序量表）、脑含水量、TEM 下的毛细血管周隙、Nissl 染色的变性神经元比例。人类 HACE 的诊断依赖影像（MRI 的脑白质水肿）与神经学检查，本文一项都没有。文中也没有动脉血气、血氧饱和度、颅内压、脑灌注，作者在结尾承认 "some routine physiological data such as arterial blood pressure, arterial oxygenation, and ventilation were not collected in this study due to the limitation of experimental conditions"。缺了这些，"hypobaric hypoxia-induced brain injury" 的"脑"字其实只落在含水量这一个数字上：HH 组 76.71%、NN 组 76.16%、给药组 76.12% 与 76.28%，四组全部落在 76% 附近的窄带里。以此支撑摘要的 "severe brain injury"，证据强度与措辞不匹配。更值得注意的是 TEM 的毛细血管周隙只有定性描述（"the pericapillary space was markedly wider in untreated HH brains than in other groups"），没有测量宽度、没有计数血管、没有给例数，却被用来支撑"血脑屏障破坏与血管源性水肿"这一机制判断。

### 呕吐与厌食几乎未被药物改善，却被并入"脑损伤被减轻"

行为段落写 "All six monkeys in the HH group displayed anorexia, vomiting, motor deficits, and ataxia"，给药后 "vomiting still occurred in some monkeys (two PROG-treated monkeys and four TRIOL-treated monkeys)"。也就是说，PROG 组 6 只中 2 只仍呕吐，TRIOL 组 6 只中 4 只仍呕吐，接近 TRIOL 组的三分之二。同时 "Several PROG or TRIOL-treated animals exhibited normal feeding behavior or short-distance movements"——"Several" 是几只，没有给数。摘要却写两种药 "significantly attenuated brain injuries"。呕吐在低压低氧中至少部分由前庭与胃肠机制驱动，未必等价于脑水肿，作者既没有区分，也没有讨论 TRIOL 组呕吐率反而高于 PROG 组这一现象（4/6 vs 2/6，n=6 下不足以下结论，但足以提示两药的行为学谱不同，与后文"两药机制不同"的说法方向一致，却没有被用上）。

### HIF-1 与 VDR 是网络拓扑的产物，不是功能证据

把 VDR 称为 "a novel key regulator involved in HH response" 的全部依据是：在 impulse module 中，VDR、RXRA、NCOA1、TRIM24 的 kME 超过阈值，被判为 hub（"genes with kME>0.9 were considered hub genes"），且早期上调。kME 是基因与所在模块特征向量的相关，模块本身由同一批基因的相关结构定义，因此"hub"与"模块成员"在数学上互相定义，拓扑中心性不等于因果上游。全文没有任何扰动实验：没有 HIF-1 抑制剂或 VDR 激动/拮抗剂，没有 siRNA，没有在体敲低，也没有测 25(OH)D 或 1,25(OH)₂D 水平。讨论中给 VDR 的旁证全部来自他人文献（"VDR can inhibit the transcriptional activity of NF-κB and HIF-1"），本文自己的数据只到"该基因在早期上调且连接度高"。同样的问题也适用于 FoxO、STAT3、LCK 那一串 hub 名单。

### PROG 的"促红细胞生成"结论建立在白细胞 mRNA 上

PROG 的机制主张是 "enhance erythropoiesis and elevate oxygen transport"，支撑数据是白细胞中 HBA1（FC=3.03）、HBA2（FC=2.99）、HBB（FC=3.40）、ALAS2（FC=3.43）、BPGM（FC=2.33）在 F 期上调，以及脑内 HBB、HBA2 的上调。全文没有血红蛋白浓度、红细胞计数、红细胞压积、网织红细胞比例、血清 EPO——恰恰是判断"携氧能力提高"必须的指标一项不缺地全缺。而白细胞的珠蛋白基因表达本身在文献中就有争议，作者自己在参考文献里列了 "Hemoglobin expression in nonerythroid cells: novel or ubiquitous?"，却没有在正文中讨论这一替代解释：白细胞 globin mRNA 升高可能反映的是外周血中幼红细胞污染或应激性红系基因去抑制，而不是骨髓造血增强。用转录本层面的改变去支撑一个生理学层面的机制，是本文机制部分最薄的一环。此外脑内 HBA1 的 FC 高达 10.69 并进入 top 1% DEG，脑组织中如此大幅度的珠蛋白上调更可能是血细胞残留，正文对此未作任何排除说明（如灌注后取材）。

### TRIOL 的谷氨酸通路基因属于"HH 未改变、药物单独改变"的一类

作者写 "we detected many genes that were specifically rewired by either PROG or TRIOL, even though their expression levels were not altered by HH treatment"，随后的谷氨酸通路基因（GRIN2A、GRIN2B、SLC17A7、SLC1A2、GRM5、ADCY1/3/5/9）正属于这一类。这意味着在 HH 条件下这些基因并未显著变化，是 TRIOL 把它们额外压低。把这一现象表述为"抑制 HH 诱导的兴奋毒性"，逻辑上多走了一步：数据支持的是"TRIOL 降低了谷氨酸能受体与下游腺苷酸环化酶的表达"，而不是"TRIOL 纠正了 HH 造成的兴奋毒性转录特征"。功能侧的补充是大鼠原代皮层神经元的钙成像，100 μmol/L 谷氨酸单次团注、TRIOL 浓度未列、"dose-dependent" 无剂量—反应统计，也没有细胞死亡终点（LDH、PI、caspase）。因此"TRIOL 通过抑制谷氨酸兴奋毒性保护脑"是一条由转录相关加上体外钙瞬变拼成的推断链，中间缺在体微透析测谷氨酸、缺 NMDA 受体拮抗剂对照、缺剂量组。

同样地，讨论中 "TRIOL may function through ... direct modulation of membrane permeability for calcium" 这句把转录调控与膜通透性两种机制混在一句里，而后者没有任何膜片钳或钙来源（胞外流入 vs 胞内释放）的区分实验。

### 单一剂量、无剂量—反应，使"部分有效"无法与"剂量不足"分开

PROG 的给药是 "intramuscularly injected with 15 mg/kg of PROG three times"，TRIOL 是 "10 mg/kg ... 5 min before HH treatment, and at stages B, C, D, and E" 加 "extended-release intramuscular injection of TRIOL (30 mg/kg)" 两次。每种药只有一个剂量水平，且 TRIOL 的给药时点（HH 前 5 min 起、共 5 次静注）与 PROG（HH 前 12 h、D 期、E 期共 3 次肌注）在暴露节律上完全不同，两药之间的效力比较因此不成立——文中确实做了这种比较："25 (56.8%) were PROG SRGs and 39 (88.6%) were TRIOL SRGs (Fisher's exact test, P=0.002). This implies that TRIOL may be more effective at improving the aerobic energy supply than PROG"。这个推断至少忽略了两点：SRG 比例取决于给药时点与采样时点的匹配（TRIOL 在 E 期还在给药，脑样本在 F 期末取，PROG 最后一次给药在 E 期，间隔更长），以及 SRG 分类本身的阈值敏感性。此外 TRIOL 的 "short half-life (t1/2) of 0.5 h" 没有给出处，若是大鼠数据外推到猴，暴露推算就无从核对。

### "acute HH" 的操作里藏着反复复氧

上升剖面是 320 m 起、3 m/s 至 6 000 m、2 m/s 至 7 500 m，中途在 3 000、4 500、6 000 m 各停 50 min，且 "At every stage, monkeys were maintained under HH conditions for 30 min at the corresponding altitudes, and were then subjected to blood sample collection and drug administration within 20 min"；E 期更要 "the altitude was decreased from 7 500 m to 6 000 m for blood collection and drug administration at stage E within 30 min"。这是典型的阶跃式减压加多次复氧，与人类乘机（座舱压约等效 2 400 m）或快速登山的一次性暴露都不同。反复的"降压—复氧"本身是缺血预适应样刺激，可能诱导保护性转录程序，而本文把 E、F 期基因表达"回落"解释为 "organismal acclimatization to hypoxia after 24 h of exposure"。这个解释与"复氧诱导"的替代解释没有被区分，而两者的药理学含义相反：若回落来自复氧，则"药物逆转 HH 转录特征"的对照组本身就不是纯粹的持续低氧。

### 阴性结果被当作"无效应"使用

白细胞部分的结论是 "neither PROG nor TRIOL treatment of HH animals had a significant impact on their WBC transcriptome dynamics, and the degree of HH exposure remained the primary differentiating factor between samples"，依据是 Figure 3A 的 PCA 目视。n=6、组间比较用 PCA 的二维投影判断"无影响"，既没有 PERMANOVA 也没有 ANOSIM，更没有给出组间距离的统计量。同一批数据里 TRIOL 在 F 期有 1 605 个 DEG，却说"整体转录组动力学无显著影响"，两个结论并存说明"无影响"只是"PC1/PC2 上分不开"的同义语。这类表述在外推时最容易被误读为"药物对外周血无作用"。

### 外推限制与无法核实

物种差距作者自己给了 "~25 million years of evolutionary divergence between cynomolgus monkeys and humans"，并承认病理与调控改变可能与人类不同，这是诚实的。但未讨论的还有：仅雄性（PROG 作为性激素用于雄性个体的内分泌副作用未评估）、6.0–6.5 岁的单一龄段、单中心单舱次、无重复实验、无不同上升速率对照。伦理方面，"monkeys were singly housed in cages" 与 "Efforts were taken to minimize suffering" 并列，单笼饲养的理由与缓解措施未写；实验在重庆的第三军医大学完成，伦理批件来自中山医学院，两地分离的监管关系未说明；全文未提人道终点标准与是否有动物在实验中死亡（24 只全部进入分析，只在 RNA 质量环节剔除 2 例，这一点反而应当明说）。

无法核实：脑内 HBA1 大幅上调是否经灌注排除血细胞污染；TRIOL 的剂量选择依据与猴体内暴露；PROG 组与 TRIOL 组给药节律差异对 SRG 比例的影响；PCA"无差异"的统计检验；毛细血管周隙的定量；Nissl 与含水量的判读盲法；补充表 S1–S4 的具体内容（PMC 正文未附，DEG 名单与行为评分量表均不可见）；文内引用标记缺失，无法核对具体论断的文献归属。

DeepSeek
