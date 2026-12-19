# 模拟尼帕病毒生命周期的新型转录复制competent病毒样颗粒系统（*Emerging Microbes & Infections*，2024）
证据基础：全文（*Emerging Microbes & Infections*，2024；DOI: 10.1080/22221751.2024.2356144，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### "疫苗潜力"没有任何免疫学数据支撑

讨论写"These characteristics suggest that trVLP-NiV has a higher level of safety and potential as a candidate vaccine"，摘要的落点是"contribute to the development of medical countermeasures"。但本文唯一的体内实验（仓鼠）测的是体重、直肠温度、临床症状、六个组织的病毒 RNA 与肺/脑病理，没有任何一项免疫学指标：没有测中和抗体，没有测 IgG 滴度，没有做攻毒保护，也没有测细胞免疫。也就是说，本文从未证明 trVLP-NiV 能诱导免疫应答，"candidate vaccine"这一提法在数据层面完全没有落点。它的依据是一个类比——"Similar to the VRP, trVLP-NiV possesses all the structure proteins of NiV"——而"具备结构蛋白"与"能诱导保护性免疫"之间隔着整个疫苗学。作者也承认"the protective efficacy of trVLP-NiV against NiV needs to be verified in animals under BSL-4 containment"，这句限定是对的，但既然保护性研究尚未做，"candidate vaccine"这个词就应当留到那时再用。

### 仓鼠的"安全性"几乎是设计上必然的结果，而不是发现

trVLP-NiV 的设计是删去 N、P、L，因此在没有外源表达这三种蛋白的动物体内，它进入细胞后无法转录复制。在这样的设计下，给仓鼠接种 5 × 10^5 TCID50 后观察不到疾病，是预期结果而非新发现。真正需要检验的安全性问题有两个，本文都没有正面处理：其一，颗粒本身在体内是否引起非特异炎症（肺在 1 dpi 出现"mild transient inflammatory infiltration"，作者归因于接种，但没有做对照）；其二，是否存在重组产生复制competent病毒的风险（只用 Sanger 共识序列作答，见第一遍）。更关键的是对照设置：接种物是 293T 细胞经 MVA-T7 感染、四种质粒转染后的上清，其中可能含有残余 MVA、质粒 DNA 与转染试剂；对照组只给了 DMEM。1 dpi 的肺部炎症恰好可以用"上清中的非病毒成分"来解释，而一组"同样处理但不含 MG 质粒的 293T 上清"就能排除它。缺这一组，体内安全性结论的归因是不完整的。

### "完整生命周期"这一核心主张缺最关键的受体依赖性验证

NiV 进入细胞依赖 G 蛋白与 ephrinB2/ephrinB3 的结合、以及 F 蛋白的膜融合。trVLP-NiV 携带 G 与 F，理论上应当保留这一途径；但本文从未验证它的进入是否真的依赖 ephrinB2。可做的验证很简单：用可溶性 ephrinB2 竞争阻断、用抗 G 抗体预处理、或在 ephrinB2 敲除细胞上比较感染效率。三者一项都没做。于是"recapitulate the entire NiV life cycle"这句话中的"进入"环节，实际只被"颗粒表面有糖蛋白突起"（TEM）与"能感染 293T"两件事支持；而 293T 本身就高表达 ephrinB2，无法区分"受体特异进入"与"某种非特异吸附"。对一个要被当作 NiV 替代模型（surrogate）的系统，受体依赖性是最基本的身份验证。

### tunicamycin 的结果是"必然"而非"发现"

tunicamycin 抑制 N-连接糖基化，而 trVLP-NiV 的进入完全依赖糖基化的 G 与 F；在这种系统里，任何阻断 N-糖基化的化合物都会表现出"抗病毒"。作者自己写"tunicamycin can inhibit the replication or infection of viruses with glycoprotein envelopes, such as Influenza viruses, Measles virus, Sendai virus, RSV, Mumps virus..."——既然对六七种包膜病毒都有效，它对 NiV 的活性就不构成 NiV 特异的发现。更实际的问题是选择性：IC50 1.02 μg/mL 对 CC50 107 μg/mL，治疗指数约 105 倍，看起来宽；但 tunicamycin 是经典的 ER 应激诱导剂，在 24 小时的短期读数里，宿主细胞糖基化被抑制本身就会影响膜蛋白转运与报告基因的成熟，而本文的读数（RLuc 活性）恰恰依赖一个糖基化的报告蛋白吗？至少没有排除这一可能。Fig 7C 的"颗粒数不变"与 Fig 7D 的"感染力下降"是这个结论的核心，而 Fig 7C 缺 DNase 处理（见第一遍）。

### 与真实 NiV 的定量一致性只靠一句"aligning with previously reported"

结果写"The IC50 of ribavirin (3.39 μM) and remdesivir (0.03 μM) were further determined using trVLP-NiV (Figure 6(B,C)), aligning with previously reported results observed in authentic NiV"。这句话是整篇"替代模型有效性"论证的关键，却没有给出任何具体数值对照、没有引用哪一篇、没有说明真实 NiV 的 IC50 是在什么细胞、什么读出、什么感染复数下测的。IC50 高度依赖这些条件，跨研究比较本身就不稳。要证明 trVLP 能替代真实病毒，最低限度应当做一张表：同一药物在 trVLP 与真实 NiV（或已发表的假病毒）上的 IC50 并列，并说明条件差异。本文没有这张表。

### N 蛋白突变体的"增强"表型没有机制解释，也未排除表达量差异

Fig 5F 报告四个突变（T181A、P324A、M345A、L348A）显著提高子代产量，八个突变显著降低，两个接触碱基的突变（Q199A、Q200A）无影响。作者对"降低"给出的解释是这些残基对核衣壳组装重要，对"增强"则直言"Although the mechanism by which these mutations promote viral replication is unrevealed"。问题在于，这些突变体是以质粒形式与 P、L 共转染提供的，转染效率与质粒批次的差异会直接影响 N 的供给量，而 N 的剂量本身就会改变复制效率（N 过量会抑制、不足会限制）。正文只用一张 Western blot 说"none of these substitutions affect the protein expression"，没有定量、没有剂量梯度。因此"增强"与"减弱"都可能只是"N 表达水平略有不同"的副产品。

### 无法核实（需补充材料）

受体依赖性实验（ephrinB2 阻断或敲除）；仓鼠的免疫学指标（中和抗体、IgG）；接种物中 MVA 与质粒残留的检测；tunicamycin 处理对报告蛋白成熟的影响；真实 NiV 与 trVLP 的 IC50 并列比较；N 突变体的表达定量。以上任一项都会改变某条核心结论的强度。

DeepSeek
