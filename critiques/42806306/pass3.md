# 中性粒细胞胞外诱捕网经线粒体 ROS 与钙信号障碍驱动脓毒症 CD4⁺ T 细胞功能失调（*Molecular Medicine*，2026）
证据基础：全文（*Molecular Medicine*，2026；DOI: 10.1186/s10020-026-01607-0，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 正文的结论大量寄存在查不到的补充材料里

全文对补充材料的依赖程度远超一般论文。临床部分把 50 例患者的感染部位、病原体、抗生素方案、实验室指标全部推给「Table S1 and Table S2」；机制部分至少六处结论依赖图 S1 至 S4：血清诱导 NETosis 在患者与健康人中性粒细胞中同样出现（Figure S1C）、组织内 NETs 的定量（Figure S1B）、DNase I 处理后 Treg 比例下降（Figure S1D）、NETs 处理后增殖受抑（Figure S3A）、原代 CD4⁺ T 细胞的 IL-2 与 DNase 逆转（Figure S4A）、CD8⁺ 与 CD4⁺ 的钙流对比（Figure S4 B）。

这些图在 PMC 正文中都没有内嵌，`## Supplementary Inforamtion` 一节（标题本身拼写有误，Inforamtion）是空的，只在摘要下方留了一句「The online version contains supplementary material available at https://doi.org/10.1186/s10020-026-01607-0」。也就是说，读者能核对的只有正文与主图，而正文中若干句「we observed ...」的证据本体不在可读文本里。对一篇把「NETs 促使 Treg 比例下降」当作旁证、把「CD8⁺ 对 NETs 不敏感」当作特异性的论文，这两条都只存在于补充图，正文没有给出任何数值。

### 动物实验没有按 ARRIVE 报告，随机化、盲法与镇痛三项全缺

`## CLP mouse model and treatment` 写「Following randomization, sepsis was induced by the CLP procedure」，但没有说随机化的方法（随机数字表、区组还是按体重分层）、没有说由谁实施、没有说分组是否对手术者隐藏。全文没有任何一处提到盲法：组织学评分、TUNEL 计数、免疫荧光定量、流式 gating 这些主观性较强的判读，是否由不知分组的人员完成，读者无从判断。

样本量没有任何依据。CLP 手术的严重度由 21 号针穿刺两次决定，作者报告了 3 天约 50%、7 天约 75% 的死亡率，但既没有说明这一死亡率来自预实验还是正式实验，也没有说明每组 n = 4 与 n = 8 是如何确定的。以 n = 4 做四组比较（Fig. 3C、Fig. 6 的多组实验），在动物伦理上通常需要功效计算来支持，否则难以判断是否属于「用最少的动物获得可靠结论」。

更少被提及但同样属于 ARRIVE 核心项的是镇痛与人性化终点。CLP 是公认会引起显著疼痛与痛苦的操作，全文对围手术期镇痛没有任何描述；「Monitor the survival status of the mice daily for 7 consecutive days」也没有给出中止标准（何种状态下提前处死）。安乐死方法写得详细（CO₂ 逐步升浓度，5 至 10 分钟内完成），这一点是规范的，但它不能替代镇痛与终点标准。伦理批号 IACUC-Hebmu-P2022320 是齐全的，问题在于报告内容与批件所要求的内容之间是否一致。

### 图注的信息量与统计标注不完整

主图的信息结构大体清楚：每组图都标了 scale bar 与放大倍数，流式图注明了荧光通道，免疫荧光注明了三种共染标志物（DNA、MPO、CitH3）。但统计信息不齐。Fig. 1G–I 标了「(n = 4) and sham group (n = 4)」，Fig. 3C 标了四组各 n = 4，Fig. 7B 标了 n = 8，而 Fig. 4（凋亡剂量曲线、LDH、活力）、Fig. 5（ELISA、Western blot、钙流）与 Fig. 6（线粒体钙、ROS、膜电位、凋亡）的多组比较一个 n 都没有。图注里的显著性标记也不统一：Fig. 3 的图注在「** , P < 0.00」处截断，P 值写成 P < 0.00 显然不是完整表述；Fig. 1B 的相关分析写「R.2 = 0.4874」，R.2 应为 R²。

正文与图注之间还有一处数字口径不一致。Fig. 1J 的图注描述的是「lungs, liver, and kidneys」三器官的 NETs 免疫荧光，而 `## Results` 对应段落写「immunofluorescence staining of lung, liver, and kidney tissues showed extensive NETs structures」，两者一致；但 Fig. 7E 的 H&E 描述的是「lungs, liver, spleen, and kidneys」四个器官，正文对这四类病变的列举是「lung congestion/alveolar thickening, liver sinusoidal dilation, splenic white pulp atrophy, and renal tubular swelling」，没有严重度分级、没有评分者、没有半定量方法。组织学结论目前只有描述性文字加箭头，缺少可复核的量化。

### 小标题与图注被重复粘贴，版式暴露了模板化写作

每一个 `## Results` 小节的结构都是同一个模式：先一行小标题，紧接着一行与标题几乎逐字相同的句子，然后再开始图注内容。例如标题「NETs formation is elevated in sepsis and correlates with disease severity」，紧随其后就是「NETs formation is elevated in sepsis and correlates with disease severity. A Plasma levels of MPO-DNA complexes...」；「Septic serum induces NETosis via the NADPH oxidase pathway」与「NETs directly induce T cell Cytotoxicity in a concentration-dependent manner」也同样重复了一次。这是把图注首行与章节标题当作同一个字段处理留下的痕迹，读者在阅读时会以为标题被误插进了正文。

同类痕迹还有几处：Fig. 5B 的图注写「Transcriptional changes in (A) and (B) correspond to CD4.+ T cells」，CD4 后面多出一个句点；`## Results` 中小标题「NETs directly induce T cell Cytotoxicity」的 Cytotoxicity 首字母大写，与其他标题的句式不一致；正文中的破折号使用混乱，例如「driving ROS-dependent NETosis-critical for pathogen clearance in sepsis」缺一个破折号或冒号，「NETs formation was unaffected by mito-TEMPO」与图注里的「mitoTEMPO」拼写不一致（前者带连字符，后者不带）。细菌负荷的写法也有一处单位丢失：「the colony count in the peritoneal fluid ... was (1.2 ± 0.3) × 10⁶ CFU/mL, and in the blood it was (2.5 ± 0.8) × 104 CFU/mL」，后一处应为 10⁴。

### 数据可得性、伦理与资助是本篇最规范的部分

`## Data availability` 写转录组数据已存入中国国家生物信息中心，项目号 PRJCA049036，并给出可访问链接，其余原始数据与材料可向通讯作者索取。在当前批次里，能给出公共数据库登录号的基础研究并不多，这一点应当明确肯定。伦理方面，人体研究给出批号 2023-R-179，动物实验给出 IACUC-Hebmu-P2022320，两处都写明遵循赫尔辛基宣言与机构动物福利规范，书面知情同意覆盖患者与健康志愿者。资助列出三项（中央引导地方科技发展资金 246Z7709G、河北省京津冀协同创新共同体建设专项 22347702D、河北省自然科学基金青年项目 H2024206108），编号齐全。作者贡献按 Conceptualization、Data curation、Formal analysis、Investigation、Resources、Writing 等角色分列，通讯作者与经费负责人明确。

仍有两点需要补充。第一，人体样本的采集时间窗只写「within 24 h of both sepsis onset and ICU admission」，没有说明与抗生素使用、液体复苏、血管活性药物的先后关系，而这些处置会直接影响循环 DNA 的水平。第二，全文没有说明 31 名健康对照的来源、年龄与性别匹配情况；Table S1 不可得，读者无法判断两组是否可比。对一项以「患者 vs 对照」的组间差异为起点的研究，这一步是必需的。

### 无法核实（需补充材料）

Table S1 与 Table S2 的内容；Figure S1 至 S4 的数值；健康对照的招募方式与匹配；人体样本采集与治疗的时间关系；小鼠随机化方法、盲法、镇痛与中止标准；每组 n 的确定依据；组织学评分方法；流式 gating 策略与代表性散点图；NETs 制品中非 DNA 成分的定量。以上均无法从正文核实。

## 版本与同行评审状态

本文元数据中没有 peer_reviewed 字段，无法据此确认评审结论。所据文本是 PMC 正文 HTML，不是出版方 PDF 排版版，因此没有页码与期刊页眉页脚，无法从版式判断这是出版方定稿还是接收稿；文本保留了 Springer Nature 的 Publisher's note，可确认已进入正式出版流程。期刊采用何种评审形式（开放评审、单盲或未声明）在正文中没有交代，也没有评审历史链接，无法核实。是否存在预印本、勘误、更正或版本更新，正文与元数据均未提供，无法核实。

DeepSeek
