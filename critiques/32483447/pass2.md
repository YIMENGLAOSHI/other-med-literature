# Kindlin-2 缺失导致小鼠致死性肠梗阻（*Theranostics*，2020）
证据基础：全文（*Theranostics*，2020；DOI: 10.7150/thno.46553）

## 第二遍：证据强度与结论边界

### "死于肠梗阻而不是血管功能障碍"是一句排他性断言

Discussion 的原话是 "iKO mice died from severe intestinal obstruction, not vascular dysfunction"。支持前者的证据是尸检 "the incidence of colon expansion was 100%"、全肠传输时间延长约三倍、摄食与排粪减少；支持后者的证据同样存在：收缩压与舒张压显著下降、离体主动脉环对苯肾上腺素的反应减弱。作者排除血管因素的理由是"离体血管环张力下降说明血管平滑肌确有功能障碍，但死因仍是梗阻"，这等于承认两条通路同时受损却只认定一条。文中没有解除梗阻的实验（如肠段减压、软化粪便、肠动力药），没有梗阻部位的连续切片（有无机械性狭窄、肠壁纤维化、神经节改变），也没有 pair-feeding 或配对补液的对照——而 iKO 组体重低 33.1%，营养不良本身足以解释死亡。

### 钙内流下降与收缩力下降之间没有一次回补

机制句写 "loss of Kindlin-2 decreases Ca2+ influx in primary vascular smooth muscle cells (PVSMC) by downregulating the expression of calcium-binding protein S100A14 and STIM1"。这是一个三点链条（Kindlin-2→S100A14/STIM1→钙内流→收缩），三段的证据强度递减：第一段有 qPCR 与免疫印迹（Fig. 7F–7H），第二段只有 Fluo-3 的单波长信号（Fig. 7A、7B），第三段靠的是主动脉环与肠环的张力曲线（Fig. 6）。全文没有一次回补：在 Kindlin-2 缺失的细胞中过表达 STIM1 或 S100A14，看钙内流与牵引力是否恢复；也没有 SOCE 的直接测量（Mn2+ 淬灭、全细胞膜片钳），因此"钙内流"实际上只是"AngII 刺激后荧光上升幅度"。S100A14 这一环同样空着：它是钙结合蛋白，本文只把它与 STIM1 并列写进同一句结论，没有说明它如何影响钙内流（稳定 STIM1、参与 SOCE 组装，还是改变膜电位），也没有单独敲低 S100A14 看能否复制表型，两点之间的箭头目前没有任何实验。

### 失黏附导致的 anoikis 是一条未被排除的替代解释

Kindlin-2 的核心生化功能是激活整合素，缺失后细胞与基底膜的连接瓦解，内皮与上皮的脱离在既往全身敲除模型中就是致死原因。作者在 Discussion 自己写 "depletion of Kindlin-2 results in inactivation of smooth muscle integrins, which further lead to SMC apoptosis"，说明这条通路在作者心中是成立的，但全文的实验设计没有把它与钙通路分开：没有用 β1 整合素激活抗体、Mn2+ 或高浓度细胞外基质包被去挽救凋亡，也没有比较"只抑制钙内流"（如 2-APB、SKF96365）能否复制 TUNEL 阳性表型。若失黏附已足以引起凋亡，Ca2+ 通路就只是并行现象而非主因。细胞牵引力实验（Fig. 6H、6I）本可以参与区分，但失黏附与收缩减弱都会让牵引力下降，同一读数无法分辨两者，作者却把它当作"收缩功能受损"的独立支持。

### 胚胎期表型可能混入内皮成分

cKO 用 SM22α-cre 驱动，作者称 Cre 活性见于 "vascular SMCs of the aorta, gastrointestinal tract, and uterus"。但同篇又报告 Tie2-cre 背景下 "no Kindlin-2fl/fl;Tie2-cre+ embryos were found at E10.5"，说明 Kindlin-2 在内皮同样必需。SM22α-cre 在内皮细胞中有已知的异位活性，本文未用内皮标记（如 CD31、VE-cadherin）与 Kindlin-2 共染去确认内皮中是否也被删除，也未比较内皮特异敲除的死亡时间与 cKO 的 E14.5 之间差多少。cKO 胚胎的 "thinner vessel walls, and smaller diameters"（Fig. 1C）与血肿，因此既可能来自平滑肌层缺失，也可能来自内皮缺陷。时序上本可提供线索：SM22α-cre 在 E9.0–9.5 启动，而平滑肌向血管壁的招募发生在 E11.5–12.5，内皮先受损再继发平滑肌崩解与平滑肌原发缺失，都会得到"E13.5 才见异常"的同一结果，作者没有用谱系追踪或嵌合体把两种可能分开。

### "剂量依赖"只由两个基因型支撑

Discussion 写 "heterozygous depletion of Kindlin-2 led to downregulation of smooth muscle structural proteins (Figure 3I-J), which suggested that Kindlin-2 affected smooth muscle structural proteins in a dose-dependent manner"。但可用的基因型只有 fl/fl 与 fl/wt 两级，两点连一条线不能证明剂量依赖；蛋白层面也没有给出 Kindlin-2 相对丰度的梯度定量（杂合子究竟剩 50% 还是 30%，文中未测）。更矛盾的是：杂合子"did not significantly affect smooth muscle function in vivo"，作者据此说"只有完全敲除才出现严重表型"，这与"剂量依赖"所暗示的连续关系并不一致。此外，Fig. 3H 把三种对照（fl/fl;MYH-cre-、fl/wt;MYH-cre+ 与野生型）与 iKO 并排上样，却没有给出内参归一化后的相对丰度表；所谓"杂合子结构蛋白下降"实际上只由一条泳道的深浅支撑，读者无法把它与"上样量差一点"区分开。两个基因型只能画出两个点，文献里通常把这种情形写作"杂合子中间表型"，而不是"剂量依赖"。

### 动物模型的价值主张超出了数据

摘要末句写 "Mice with Kindlin-2 depletion in adult smooth muscle could be a potent animal model of intestinal obstruction for disease research, drug treatment and prognosis"。但全文没有任何药物干预（没有促动力药、没有通便药、没有验证模型对治疗的反应），没有预后指标（没有分级、没有生物标志物），也没有与人类 CIPO 或 MMIHS 组织的对照，更没有在患者中筛查 FERMT2 变异——Discussion 只写 "it is worthy to identify potential Kindlin-2 mutations in patients"。因此这份工作做到的是"表型复制"：小鼠在敲除后出现肠腔扩张与传输延迟；把它称为可用于药物与预后研究的"模型"，还需要至少一次干预验证。相对值得肯定的是，Discussion 的措辞比摘要克制：它只说 "the iKO phenotype was similar to that of patients"，没有宣称复制了 CIPO 或 MMIHS；问题出在摘要，而摘要恰恰是被索引与二次引用原样搬运的那一段。

### 无法核实（需补充材料）

梗阻部位的组织学与肠神经系统评估；pair-feeding 或补液对照；内皮中 Kindlin-2 的敲除验证；Kindlin-2 蛋白丰度的梯度定量；STIM1 与 S100A14 的单基因敲低/回补；SOCE 的直接电生理或锰淬灭数据；β1 整合素激活后的凋亡挽救；任何药物干预、预后指标或患者样本——所据文本均未提供，本批判无法核实。

DeepSeek
