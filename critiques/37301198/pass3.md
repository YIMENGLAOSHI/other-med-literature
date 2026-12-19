# 靶向细胞因子样蛋白 FAM3D 可降低高血压状态下的血压（*Cell Reports Medicine*，2023）
证据基础：全文（*Cell Reports Medicine*，2023；DOI: 10.1016/j.xcrm.2023.101072）

## 第三遍：写作、报告规范与可复现性

### 同一张图，正文与图注描述的是两种统计量

Fig 1A 的图注写 “Data are represented as mean ± SEM. Mann-Whitney test”；正文对应的句子却是 “A significant increase in plasma FAM3D levels was observed in patients with hypertension (7.27 [5.33–10.70] ng/mL) compared with responding controls (5.54 [4.51–7.15] ng/mL)”，用的是中位数与四分位距。一个面板不可能既是均值±标准误又是中位数（IQR）。这不只是排版问题：均值±SEM 与中位数（IQR）对应两种不同的分布假设，也对应两种不同的检验选择，读者无法判断图里画的到底是哪一种。

### 收缩曲线的标签写成了舒张曲线的术语

Fig 3 的图注把 (A) 与 (B) 分别称为 “concentration-response curves of endothelium-dependent contraction (A) and endothelium-independent contraction (B)”，而这两张是苯肾上腺素的收缩曲线；(C) 与 (D) 同样被这样标注。内皮依赖性/非依赖性这组术语本应用于舒张（乙酰胆碱与硝普钠，对应 (E)–(H)）。术语错位的直接后果是读者会误解 L-NAME 实验的层级：正文说“L-NAME 取消了两组动脉收缩反应的差异，说明 FAM3D 通过内皮功能调节收缩”，而按图注读，A/B 本身就被称为“内皮依赖性收缩”，逻辑闭环就消失了。

### 遥测 24 小时记录的时点前后矛盾

正文写 “we performed telemetric monitoring of 24-h blood pressure in WT and FAM3D−/− mice after 14 days of AngII infusion”，Fig 2E–F 的图注写 “24-h recordings … following 7 days of AngII infusion”，n 也从正文隐含的 5–6 变成图注的 3–5。24 小时血压是本文“血压下降”的第二套独立证据（另一套是尾套法），时点究竟是 7 天还是 14 天，直接决定这条证据对应的是血压上升期还是平台期。

### 数据可得性的三条都是同一句话

文末 “Data and code availability” 只有三行：数据由 lead contact 按请求提供、本文不报告原始代码、其余信息同样按请求提供。对一篇以动物实验为主、图表全部来自自家实验的论文，这意味着第三方无法复算任何一个 P 值。至少应当提供：遥测的逐日汇总（而非只给均值曲线）、尾套法每次读数的原始记录、ELISA 的标准曲线与批间变异、以及所有 Western blot 的未裁剪原图。相较之下，试剂信息的交代是充分的：Key resources table 给了抗体货号与 RRID，ELISA 试剂盒分别注明 CircuLex（人）与 CUSABIO（鼠），AAV 血清型、启动子与剂量都写了。

### 伦理与知情同意写了两遍，批号只出现一次

人群部分先写 “This study was approved by the ethics committee of Peking University First Hospital, and performed in accordance with the principles of the Declaration of Helsinki”，隔了两句又写 “The study project was approved by Peking University First Hospital (Ethics No. 2021[302])”。批号年份是 2021，而队列招募时间是 2011 年 12 月至 2012 年 4 月——回顾性审批本身可以接受，但正文没有说明这是事后补批，也没有说明当时采血所依据的知情同意是否覆盖后续 FAM3D 检测。HUVEC 分离只写 “approved by the Ethics Committee of the Peking University Health Science Center”，没有批号；动物实验只写遵循北京大学医学部 IACUC 指南，同样没有批号。

### 细胞实验的生物学重复来源不明

HUVEC 取自脐带，用第 4–6 代，但全文没有写用了多少条脐带、每次实验是否来自同一批细胞、n=3 或 n=4 指的是独立脐带还是同一批细胞的复孔。原代内皮细胞在不同脐带之间的表型差异很大，这一点直接决定 Fig 5 各面板的可重复性。同理，FAM3D 重组蛋白是自 HEK293T 表达后镍柱纯化，正文没有给纯度（SDS-PAGE 或银染）、内毒素检测与标签对照，而带 Myc-His 标签的蛋白本身可能引起非特异反应。

### 单位、排版与数字的小错

正文有一处写成 “the highest tertiles (≥7.89 ng/m:)”，单位被截断成 “ng/m:”；Fig 1A 图注写 “N = 80 pairs”，Fig 1B 写 “N = 80”，同一批人一处按对计一处按人计，读者需要自己想明白 80 对即 160 人（Methods 里确实写了 160 subjects、80 pairs）。摘要用 “Conclusively” 收尾，而全文的证据结构是“人群横断面 + 三个小鼠模型 + 细胞”；这个词在方法学论文里通常应避免。

### 结构与报告规范

全文没有声明遵循 ARRIVE 或 STROBE，也没有随文提供清单。人群部分的流程（初始队列多少人、逐级排除各多少、最终 80 对如何匹配成功）在正文完全没有数字，只有一句 “Finally, a total of 160 subjects (80 pairs) were used”，所有细节推到 Table S1。动物部分缺样本量估算依据、缺排除标准、缺 humane endpoint 的记录。局限性一节写得实在（四条，含“预防性给药”与“抗体需人源化”），这是加分项；但四条都没有被写回摘要。

### 无法核实（需补充材料）

Fig 1A 究竟画的是均值还是中位数；24 小时遥测的时点（7 天还是 14 天）；人群逐级排除的具体人数；FAM3D 的单位定义；HUVEC 的脐带条数与批间一致性；重组 FAM3D 的纯度与内毒素检测；伦理批号与知情同意的具体覆盖范围；ARRIVE/STROBE 清单；遥测与尾套的原始读数——正文与可见补充材料均未提供，本批判无法核实。

## 版本与同行评审状态

本文在元数据中没有 peer_reviewed 记录；正文末尾有明确的 “Published: June 9, 2023”，说明所据文本是出版版本，含完整 STAR★Methods、Key resources table、Supplemental information 与 Declaration of interests，不是接收稿。全文没有出现评审历史、审稿人报告或主编信息，期刊的同行评审类型（是否公开评审报告、单盲或双盲）在正文中未交代，本批判无法核实。正文未见预印本声明，也未见勘误、更正或版本更新记录；元数据头与正文对年份的记载一致（2023）。

DeepSeek
