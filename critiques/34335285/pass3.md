# 雷帕霉素靶蛋白信号通路调控小鼠棕色脂肪细胞的线粒体质量控制（*Frontiers in Physiology*，2021）
证据基础：全文（*Frontiers in Physiology*，2021；DOI: 10.3389/fphys.2021.638352）

## 第三遍：写作、报告规范与可复现性

### 图注与结果正文有一处对不上

Figure 5 的四个面板中，(A) 与 (B) 是 leucine/rapamycin 处理后的线粒体自噬标志物，(C) 与 (D) 是两种基因修饰细胞。正文对 (C)(D) 的叙述是：TSC1 敲除细胞中自噬标志物显著下降，mTOR 敲除细胞中显著上升，均属自噬。但 Figure 5 的图注在 (D) 处写的是 "Real-time PCR was performed to evaluate the expression of genes related to mitochondrial dynamics"——把自噬的面板写成了动力学。图注是读者脱离正文读图时的唯一依据，这一处错位会让读者把 Beclin/Atg7/BNIP3 当作动力学基因。同一批图注在 (A)(B) 处又正确写成 "mitochondrial autophagy marker genes"，说明是局部笔误，但笔误落在最关键的一处。

### 术语：Cre 切除被写作 knock down，Tsc1 被压缩成"上游抑制物"

方法节说 "treated with Cre adenovirus to knock down the tuberous sclerosis complex 1 (Tsc1) gene"，结果节反复用 "TSC1 knockdown cells"、"mTOR knockdown cells"。Cre-loxP 对 floxed 等位基因的作用是位点特异性重组导致的基因缺失，属 knockout（条件性敲除），不是 knockdown（后者指转录后或转录水平的部分压低）。这一区分在本文并不只是措辞洁癖：knockdown 暗示残余表达，而 knockout 要求验证重组效率与蛋白缺失，本文只给了 mRNA 下降与下游 p-S6 变化，没有给 TSC1 或 mTOR 的蛋白印迹。把 knockout 写成 knockdown，反而掩盖了"蛋白层面未验证"这一缺口。此外，方法节把 TSC1 直接称作 "the upstream inhibitor of mTOR signaling"，把基因名当成了抑制剂本身；严格说应是 TSC1 蛋白通过其对 Rheb 的 GAP 活性抑制 mTORC1，这一层在文中被完全省略，读者会以为 TSC1 直接作用于 mTOR。

### 图注缺 n、缺误差棒定义、缺检验方法

Figure 1 至 Figure 5 的图注都写了 "Relative protein signal intensity was quantified and expressed as means ± SD"，但没有任何一幅图标出每组 n，也没有一幅图说明星号对应的是哪种检验。"*Denotes P < 0.05 relative to control" 与 "*P < 0.05 vs. Ad-GFP" 两种写法并存，暗示对照不同，但图注没有说明"control"在 leucine 组里指的是 saline 还是 DMSO——方法节写的是 "saline and/or DMSO was added to the control group"，这个 "and/or" 把对照的构成留成了不确定项。对一个同时使用水溶性（leucine）与脂溶性（rapamycin）药物的实验，对照究竟加了什么，直接决定比较是否成立。

### 数据可得性是一句套话，而最关键的补充图没有定量

Data Availability Statement 写的是 "The original contributions presented in the study are included in the article/Supplementary Material, further inquiries can be directed to the corresponding author/s"。这是模板句。问题在于，本文最需要被看见的数据恰好在补充材料里：Supplementary Figure 1A–D（分化验证）、Supplementary Figure 2（呼吸能力）、Supplementary Figure 3（膜电位）。正文对 2 与 3 只有一句定性描述，没有数值、没有检测平台（是 Seahorse 的 OCR/ECAR，还是 Clark 电极，还是荧光探针比值）、没有 n。读者若想判断"没有显著变化"是在多大的效应量下被判为阴性，唯一的途径是去附件里看图，而附件在本次可得文本中为空。

### 伦理只有委员会名称，指南版本过期

Ethics Statement 写 "approved by the Animal Care and Use Committee of Peking University"，没有批号、没有批准日期。方法节引用的福利规范是美国 NIH 的 "Guide for the Care and Use of Laboratory Animals (NIH publication no. 85–23, revised 1996)"——1996 年版，与 2021 年的发表年份相隔二十五年。引用旧版指南本身不构成违规，但当批号缺失时，读者无法确认这份研究实际遵循的是哪一版审查标准。摘要与正文也没有说明是否遵循 ARRIVE 清单，未报告纳入与排除标准（例如哪些批次因分化失败被剔除）、未报告人道终点（本研究不涉及生存实验，此项可略），也未报告随机化与盲法——方法节唯一出现 "randomly" 的地方是 "Isolated cells were randomly plated"，那是铺板的随机，与处理分配的随机不是一回事，且未提及定量分析是否盲法读片。

### 基金与作者贡献：经费持有人与署名作者不是同一人

文末 Funding 注明国家重点研发计划 2020YFA0803801、国家自然科学基金 81873568 与 81670780。Author Contributions 的分工是：BH、WY、LL、YJ、XX、YL 负责数据采集；BH 与 YL 撰写初稿；JH、WZ、YL 参与审阅与修改；YL 负责项目管理与经费获取。经费持有人是 YL，而元数据记录的作者为韩晶岩（JH），JH 在贡献声明中只出现于"审阅与修改"一项。正文没有任何通讯作者标记，读者无法判断责任作者是谁、实验设计与投稿决定由谁负责。这不是对署名的评价，而是文本层面的信息缺位：当一篇论文的经费、设计、写作分属三人，责任归属必须在文内写清。

### 无法核实（需补充材料）

Supplementary Figure 1–3 的具体数值、检测平台与 n；各组对照的确切构成（saline、DMSO 还是两者）；TSC1 与 mTOR 的蛋白水平验证；是否遵循 ARRIVE 清单；动物伦理批号与批准日期；通讯作者；是否有数据剔除与剔除标准——均无法从现有文本核实。

## 版本与同行评审状态

本文在元数据中没有 peer_reviewed 记录，本批判据此不推定其已通过同行评审。所据文本为 PMC/Europe PMC 形态的 JATS 全文抽取件，含摘要、引言、方法、结果、讨论、数据可得性、伦理、作者贡献、利益冲突与基金注，结构完整，但补充材料为空，因此 Supplementary Figure 1–3 的内容无法核对。期刊的同行评审类型在正文中没有交代；Frontiers 是否公开评审报告、本文是否有预印本、勘误或版本更新，文本中均无标记，无法核实。可确认的是：基金编号、伦理声明与作者贡献三者齐备，这在同类稿件中属较完整的一份。

DeepSeek
