# 左房 BOX 消融治疗持续性心房颤动的安全性与有效性：一项 Meta 分析（*Reviews in Cardiovascular Medicine*，2024）
证据基础：全文（*Reviews in Cardiovascular Medicine*，2024；DOI: 10.31083/j.rcm2509316，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 没有 PRISMA，没有注册号，流程图也只剩两个数字

全文找不到 PRISMA 或 PRISMA 2020 的字样，也没有 PROSPERO 或其他平台的注册号。`3.1` 对筛选过程的全部叙述是「Initially, the search yielded 2554 records. After removing duplicates, screening titles and abstracts, and full-text reviews, six RCTs were ultimately included (Fig. 1)」。从 2554 到 6，中间四个环节（去重多少条、题录筛除多少条、全文获取多少篇、全文排除多少篇及原因）一个数字都没有。Fig. 1 的图注只有一句「The literature search process」加一串缩写解释，正文没有复述图中的任何数字。

这一点对 Meta 分析不是格式问题。全文排除的数量与理由决定了纳入研究是否是一个有偏的子集：如果被排除的全文研究中有若干项因为「结果不利于 BOX」而未能进入，那么合并的 RR 0.86 就是一个被抬高的估计，而这种可能只能通过流程图与排除清单来判断。本文把这一整块留给了一张无从核对的图。

同样缺席的还有检索式的完整形式。`2.2` 只给出三个概念组的三行布尔式（「atrial fibrillation」组、「posterior wall / posterior left atrium / box」组、「ablation / isolation」组），没有给出各库的字段限制、主题词与自由词的搭配、语言与年份限制、是否有手工检索与参考文献追溯。以这样的检索式在 PubMed 检出 2554 条并不奇怪，但它无法被第三方重复。

### 正文没有任何一处编号引用，参考文献表也没有编号

全文的叙述里出现了「the STAR AF II study」「the study by Aryana et al.」「Kistler et al.」「Kim et al.」「Lee et al.」「Yamaji et al.」「Pak et al.」，但没有一处标注数字或年份。参考文献表共 20 条，同样没有编号，只有题名，没有期刊、卷、页与年份。结果是任何一句引用都无法定位：读者不知道「STAR AF II」对应的是哪一条，「Concomitant Pulmonary Vein and Posterior Wall Isolation Using Cryoballoon With Adjunct Radiofrequency in Persistent Atrial Fibrillation」这一条是否就是本文反复讨论的 Aryana 研究，也无从确认。

这一缺陷对 Meta 分析尤其致命，因为纳入研究必须可识别。表 1 与表 2 的作者行只写「Kim et al. 2015」「Lee et al. 2019」这样的简写，文献表中没有任何一条标出年份，读者只能靠题名去猜哪一条对应哪一项研究。若要把本文的 967 例与 468/499 的分配追溯到原始 RCT，只能靠外部检索。

正文还有一处引用缺失的痕迹：`4. Discussion` 写「ablating the posterior wall is a supported strategy .」——句号前多出一个空格，原有的引用标记在排版或抽取中丢失。这提示全文的引用是以上标或数字形式插入的，而在当前 HTML 文本中被整体剥离；无论原因是排版还是抽取，读者拿到的是一个无法核验引用的版本。

### 表 1 与表 2 的自明性：三类问题

第一类是数值不闭合。Yamaji 等（2020）一行给出 CPVI + BOX 臂 42 ± 5 mm（n = 24）与 CPVI 臂 45 ± 5 mm（n = 54），合计行的左房内径却写 45 mm。以两臂人数加权应为 (24 × 42 + 54 × 45) / 78 ≈ 44.1 mm，与 45 mm 差近 1 mm，超出四舍五入的范围。其余五项研究的合计值都能由两臂复算（Kim 42.3/42.1 得 42.2；Aryana 44/44 得 44；Kistler 46/44 按 170:168 加权得 45.0），唯独 Yamaji 不闭合。而这一行的合计值恰好决定了该研究被划入哪个亚组——前文已指出它被划入了「>44 mm」一侧。

第二类是信息缺失与挤压。Kistler 等（2023）一行写「170 131 (77.1) 65.7 29.1 46 5」，按其余各行的列序（人数、男性、年龄、BMI、左房内径、病程），年龄应是「均值 ± 标准差」两个数，这里只有一个 65.7，随后紧接 29.1 与 46 5。读者无法判断 29.1 是年龄的标准差还是 BMI 的均值，也无法判断 65.7 的离散度。Kim 等（2015）的合计行 BMI 为 NA，而两臂分别有 24.4 ± 2.8 与 24.4 ± 4.1，合计值本可算出。Lee 等（2019）的 CPVI 臂 BMI 为 NA，Aryana 的病程为 NA，缺失的分布缺乏规律，读者无法判断是原文未报告还是提取时遗漏。

第三类是命名与单位。表 2 的「Catheter type」列写「Smart Toch」，应为 SmartTouch，同一拼写错误在同一列出现两次；「Cool flex」「Flex Ability」的分词也与厂商命名不符。表 2 的「Ablation category」列用 RA 与 CA 两个缩写，表注解释了 RA（radiofrequency ablation）与 CA（cryoablation），但正文从未使用这两个缩写。Kistler 行的消融功率写「40 W」而 AI/LSI 一栏写「Front wall: 500–550 Posterior wall: 350–400」，把消融指数（AI）与功率混排在同一单元格，读者需自行判断 500–550 是 AI 值还是别的量。

### 三个时间指标的名称在全文混用，方法小节被写成了结果标题

`3.4.4` 的标题是「Ablation Duration」，`3.5` 的标题是「Operation Duration」，而摘要与讨论里又出现「the durations of both the ablation ... and the overall procedure」与「procedure time」。表 2 的列头分别是「Ablation time (min)」与「Procedure time (min)」。也就是说，同一个指标在不同位置被叫作 operation duration、procedure time、overall procedure 三种名字，另一个指标被叫作 ablation duration 与 ablation time。对一项把「时间延长」作为次要结局的 Meta 分析，指标名称不统一会让读者无法确认 15.64 与 19.77 各自对应哪一个时间。

更明显的一处是 `3.4` 的标题：「The Outcome Processed by R Version 4.1.2」。这是一个把软件版本写进结果小节标题的做法，等于把方法学信息放错了位置；而真正的软件描述在 `2.4` 已经写过一次（R 4.1.2），两处重复且都缺乏必要细节——没有说明用的是哪个包（meta、metafor 还是别的）、随机效应模型用的是 DerSimonian-Laird 还是 REML、连续性校正如何处理零事件研究。

### 术语、符号与版式上的可核查缺陷

`3.4.2` 写「CPVI plus left atrial BOX ablation substantially lowered the recurrence rate of moderate atrial fibrillation」——「moderate atrial fibrillation」不是通行的房颤分类术语，从上下文看应为持续性房颤，属于笔误或翻译残留。

同一节的两句「in patients with a diameter 44 mm ... (RR = 0.53)」与「for diameters 44 mm, no difference ... (RR = 1.15)」中，不等号全部缺失，两句话在字面上完全相同却给出相反结论。摘要里的写法是完整的「≤44 mm」，因此可以确认是正文排版或抽取时丢了符号。无论原因是哪一种，读者读到的是一段自相矛盾的文本。

`## Abbreviations` 把 RR 解释为「relative ratio」，而正文与表注使用的都是 risk ratio（`2.4`「Dichotomous outcomes were reported as risk ratios (RRs)」）。同一张缩写表里 WMD 被解释为 weighted-mean difference，而结果部分一律用 MD，两个缩写并存却只用了一个。`2.3` 的小节标题写「Extraction Data」，词序应为 Data Extraction。

`## Supplementary Material` 一节写「Supplementary material associated with this article can be found, in the online version, at .」——链接地址为空。`## Availability of Data and Materials` 写「The datasets used and analyzed during the current study are available from the corresponding author on reasonable request」，对一项只使用已发表 RCT 汇总数据的 Meta 分析，最起码应随文提供每项研究的 2×2 表与连续变量的均值、标准差，否则第三方的复算只能从原始论文重新开始。

### 伦理、资助与作者贡献

`## Ethics Approval and Consent to Participate` 写「Not applicable」，对二次研究是正确的。`## Funding` 写「This research received no external funding」，`## Conflict of Interest` 声明无利益冲突，两项都明确。`## Author Contributions` 写 YL 与 JH 设计研究、YL 与 YX 实施、WYZ 整理数据、YX 完成统计分析与结果解释，四人分工具体，比许多同类稿件清楚。需要提出的是，全文没有指定通讯作者与数据保管人，而数据可得性声明又指向「通讯作者」，读者因此无法知道应当联系谁。此外，`## Publisher's Note` 保留了 IMR Press 的标准声明，可据此确认该文已进入正式出版流程。

### 无法核实（需补充材料）

PRISMA 清单是否使用；是否注册及注册号；各筛选环节的文献数量与全文排除理由；完整检索式与语言限制；纳入研究的完整引文信息（期刊、卷、页、年份）；Yamaji 研究合计左房内径与两臂不闭合的原因；Kistler 行年龄的标准差；缺失值的来源；R 包与随机效应估计方法；零事件研究的处理；补充材料是否存在及其内容；通讯作者身份。以上均无法从正文核实。

## 版本与同行评审状态

本文元数据中没有 peer_reviewed 字段，无法据此确认评审结论。所据文本是 PMC 正文 HTML，不是出版方 PDF 排版版，因此没有页码与期刊页眉页脚，无法从版式判断这是出版方定稿还是接收稿；文本保留了 IMR Press 的 Publisher's Note，可确认已进入正式出版流程。期刊采用何种评审形式（开放评审、单盲或未声明）在正文中没有交代，也没有评审历史链接，无法核实。是否存在预印本、勘误、更正或版本更新，正文与元数据均未提供，无法核实。

DeepSeek
