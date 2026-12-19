# FUBP1 通过 DVL1 介导的 Wnt/β-catenin 激活促进结直肠癌干性与转移（*Molecular Oncology*，2021）
证据基础：全文（*Molecular Oncology*，2021；DOI: 10.1002/1878-0261.13064，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 标题写了"转移"，全文没有一个转移实验

标题与摘要把"转移"作为核心主张："FUBP1 promotes colorectal cancer stemness and metastasis"，结论段写 "increasing stemness, promoting metastasis, and conferring a poor prognosis"。但 `## 3.4.` 与 `## 2.14. Tumor xenograft` 交代的全部体内工作是皮下接种（腹股沟皱褶）后测瘤体积与致瘤细胞频率，`## 3.6.` 的体内验证同样是皮下移植瘤的体积与成瘤率。全文没有肝转移灶计数、没有肺转移切片、没有尾静脉注射或脾内注射模型，也没有对原发瘤侵袭边界的定量。支持"转移"的只有体外的 transwell 与划痕实验，以及人组织中"高 FUBP1 与淋巴结转移相关"的横断统计。前者是运动能力的替代终点，后者是相关性。以这两类证据支撑标题里的"转移"一词，跨度过大。

### 干性的定义依赖两个争议中的标志物，且未做限稀的功能验证

CD133 与 ALDH1 双阳性被当作 CSC 的操作定义，Figure 3B、3C 的流式比例、Figure 3G 的分选验证都建立在这一组合上。但全文没有做这样一个关键对照：把 LoVo 细胞分成双阳性与双阴性两群，分别做限稀皮下接种，证明双阳性群体的致瘤频率显著更高。`## 3.4.` 虽然对分选后的双阳性细胞做了 shFUBP1 与对照的成瘤比较（Table S4），却没有把双阳性与双阴性放在同一张表里比较。于是"双阳性等于 CSC"这一前提在本文中未被检验，而所有"干性增强"的结论都从这一前提推出。

### KRAS 突变组的上调机制与自家数据相反

摘写 "FUBP1 was upregulated in KRAS‑mutant patients through both inhibition of caspase 3‑dependent cleavage and decreased Smurf2"，即两条机制在 KRAS 突变组同时起作用。但 `## 3.7.` 的结果明确写 "lower expression of Smurf2 was found only in the high FUBP1/KRAS wild‑type group"（Figure 7E、7F）——Smurf2 下降只发生在 KRAS 野生型的高 FUBP1 组。按此数据，KRAS 突变组的 FUBP1 升高不能归因于 Smurf2 减少。摘要与正文在同一条机制上给出相反描述，而这条描述正是本文"两条通路并行"这一卖点的全部内容。

### caspase 3 剪切这一环只有药理学旁证

`## 3.8.` 的推理是：KRAS 激活 ERK 与 AKT，抑制 caspase 3，FUBP1 因此不被剪切而累积。支撑材料是 Figure 8A 的 Western：AKT 激活剂 SC79、ERK 激活剂 LM22B‑10 使 FUBP1 升高，凋亡激活剂 Nocodazole 可阻断；AKT 抑制剂 MK2206、ERK 抑制剂 AZD0364 使 FUBP1 下降，凋亡抑制剂 Z‑VAD‑FMK 可挽救。全程没有检测 FUBP1 的剪切片段，没有 caspase 3 位点突变体，没有体外剪切实验。药理学工具化合物的效应可以经由无数条通路实现，"cleaved caspase 3 的 Western 条带变化"只能说明凋亡通路被调动，不能说明 FUBP1 是被剪切的底物。这条机制目前是三种药物效应拼出的推断。

### 人组织证据是横断相关，却被当作预后与因果依据

Figure 1F 的生存曲线、Figure 4H–I 与 Figure 5H–I 的相关散点、Figure 7D 的三组生存比较，都是单中心回顾性组织芯片的横断数据。FUBP1 与 CD133、ALDH1、DVL1 的正相关（R² 分别为 0.519、0.588、0.582）只能说明三者常在同一肿瘤中高表达，不能说明 FUBP1 驱动了后两者；而正文的表述是 "FUBP1 positively regulated"、"FUBP1 increased the protein expression of DVL1"。真正的因果证据在细胞与小鼠层面（过表达、敲低、启动子报告基因、ChIP、DVL1 挽救），这些做得相对完整，但它们回答的是"在体外培养的癌细胞里 FUBP1 能否上调 DVL1"，不能回答"在人肿瘤发生过程中是否如此"。

### 模型与人群的差距未讨论

体内实验用 BALB/c 裸鼠、皮下接种、4 周龄雄性，观察 28 天；人类结直肠癌的转移发生在有免疫监视、有原发器官微环境、历经数月到数年的条件下。裸鼠缺乏 T 细胞，而 FUBP1 与 DVL1 的效应是否依赖免疫微环境完全未知。皮下部位也不是结直肠的浆膜与门脉系统，而后者是肝转移的解剖基础。文章在讨论中只写 "it is not available for us to test whether this inhibitor can be therapeutically employed in CRC treatment"，把局限集中在抑制剂可得性上，对模型与人群的差距一字未提。

### 治疗靶点的建议跑在药理学数据之前

讨论末段写 "Since FUBP1 is a transcriptional factor and DVL is the main functional molecule in cytoplasm, we speculate that DVL1 may be more effective and less side effects as a therapeutic target"，依据是 NSC668036 在皮下瘤中抑制肿瘤体积（Figure 6G、6H）。NSC668036 是以 DVL PDZ 结构域为靶的工具化合物，本文只用了单一剂量、单一给药方案，没有测血药浓度、组织分布、肝肾功能与体重以外的毒性。以这样的数据提出"更有效、副作用更少"，是把自己未测的指标当作已知优势。对 DVL1 而言更根本的问题是：DVL 家族有三个成员，本文只敲低 DVL1 即观察到表型逆转，是否提示 DVL2、DVL3 可以代偿，文中没有讨论；若存在代偿，单一靶点的治疗窗口会比文中暗示的窄。

### 无法核实（需补充材料）

双阳性与双阴性 LoVo 细胞的限稀致瘤频率对照；任何转移灶的计数；FUBP1 剪切片段的检测；caspase 3 位点突变体；Smurf2 在 KRAS 突变组中的表达（与摘要矛盾处）；多因素校正后的 HR；免疫缺陷对 FUBP1 效应的影响——正文与可见补充材料均未提供，本批判无法核实。

DeepSeek
