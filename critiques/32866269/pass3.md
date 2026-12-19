# 视神经夹挫对侧视觉皮层树突棘减少（*Investigative ophthalmology & visual science*，2020）
证据基础：全文（*Investigative ophthalmology & visual science*，2020；DOI: 10.1167/iovs.61.10.55，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 结果文字与自己的数据方向相反

叙述 3 周结果的那一段写 "Three weeks after ONC, significant increases in the spine elimination rate and spine formation rate were observed compared to those in the 3-week NC group"，随即给出的数字是 "formation, ONC at 3 weeks 7.47 ± 1.0% vs. NC 3 weeks 10.83 ± 1.50%, t = 5.977, df = 3, P = 0.0094"。7.47% 低于 10.83%，是下降不是上升。同一段的小结又正确写成 "at 3 and 4 weeks after spine formation was decreased"。也就是说，同一自然段里"增加"与"下降"同时描述同一组数据，读者只能靠核对数字判断哪一句可信。这类错误直接影响摘要——摘要把"spine formation 下降"列为结论之一。

### 4 周那一行的对照组标错了时间点

同一段写 "elimination, ONC at 4 weeks 18.66 ± 0.58% vs. NC at 2 weeks 10.27 ± 0.68%, t = 47.85, df = 3, P < 0.00001"。4 周 ONC 组对应的应当是 4 周 NC 组，此处写作 "NC at 2 weeks"；而下一句比较形成率时又写 "NC at 4 weeks 15.90 ± 0.85%"。同一时点、同一批对照，两处标注不一致。若确实误用了 2 周对照，则 t = 47.85 这个全文最大的统计量所对应的组别是错的；若只是笔误，也说明该表未经二次核对。

### 整体检验不显著，事后比较却写成显著

Ndfip1 一段写 "The expression levels of Ndfip1 were significantly elevated in the 4 weeks after ONC group compared to the NC group (P = 0.0329) with a total uptrend, F(4, 10) = 3.21, P = 0.0613."。整体 F 检验 P = 0.0613 未过 0.05，作者仍以事后比较的 P = 0.0329 作出"显著升高"的判断，且用 "with a total uptrend" 这种非统计表述补足。按常规做法，整体检验不显著时应停止事后比较，或明确声明这是探索性分析并给出多重比较校正后的结果。同段 TrkB 的处理相反：整体 "P = 0.0363" 显著、事后 "P = 0.0106" 显著；Rab5 写 "P = 0.9738" 却未给 F 值。三个指标的报法各不相同。

### "3 天升高"与它自己的 P 值冲突

自噬一段写 "the initial autophagic compartments were increased at 3 days after ONC but did not significantly change at 1 week, 2 weeks, or 4 weeks in the after-ONC groups (P = 0.9788, P = 0.9788, P = 0.9788, and P = 0.7977, respectively)"。括号里四个 P 值对应四个时点，第一个（3 天）是 0.9788，与"increased at 3 days"直接矛盾；若这四个 P 值只对应 1 周、2 周、4 周三个时点，则多出一个。无论哪种读法，这句话都无法自洽。

### 图注的星号与 P 值映射有三套并存

Fig. 2 图注写 "*P < 0.05, **P < 0.001 compared with day 0"，缺少 0.01 一档；Fig. 3 至 Fig. 9 图注写 "*P < 0.05, **P < 0.001, ***P < 0.0001"，把 0.01 这一档整个跳过。于是正文里 P = 0.0139、P = 0.0205、P = 0.0167、P = 0.0222 这些值，读者无法从图注反推应标几颗星；而 "**P < 0.001" 与 "***P < 0.0001" 之间又留了一个不合理的大跳档。图注还一律写误差棒为 "mean ± SEM"，方法节未与此对应说明，读者只能采信图注。

### 报告项缺失：没有数据可得性、资助、利益冲突与伦理批号

全文结构在 "Supplementary Material" 之后直接进入 `## References`，中间没有数据可得性声明、没有资助来源、没有利益冲突声明、没有作者贡献。伦理部分只写 "All of the experiments were approved by Zhongshan Ophthalmic Center, Sun Yat-sen University, and performed in accordance with the ARVO Statement for the Use of Animals in Ophthalmic and Vision Research."，没有批准编号；Avertin 的使用写 "The use of Avertin was reported to the Animal Ethics Committee of Zhongshan Ophthalmic Center"，仍未给编号或日期。方法节也没有声明遵循 ARRIVE。对一篇以活体手术与反复麻醉为核心方法的研究，伦理批号与动物使用清单是可复现性的组成部分，不是可选项。数据方面，纵向成像的原始图像栈、棘突配对记录、ImageJ 计数表均无处可查，第三方无法复算 18.66% 与 10.27% 这两个数字。

### 单位、有效数字与拼写

四处需要核对。第一，取样体积写作 "The 1-mm3 visual cortex of the V1 region"，应为 mm³，同一写法在 TEM 部分重复出现。第二，成像视野写作 "509.117 µm × 509.117 µm; 2048 × 2048 pixels"，把像素换算结果报到小数点后三位，精度远超系统误差，属虚假精度。第三，缩写与拼写错误密集出现："the pervious study"、"RFNL thickness"（应为 RNFL）、"changes of changes in spine density"、"Dendritic spines are variational"、"a specific maker of oligodendrocytes"（应为 marker）。第四，基因型与品系写法不统一，"Thy1-YFP transgenic mice (YFP-H-Line)" 与 "Thy1-YFP transgenic mice" 混用。这些不影响结论，但说明全文未经一次完整校对，而同一篇里已经出现了方向相反的结果句与错标的对照组，校对问题就不是小事。

### 摘要与正文的三方一致性

摘要写树突棘 "Dendritic spines were reduced in the V1 region contralateral to the ONC eye at 2, 3, and 4 weeks after ONC, with an unchanged number of neurons"，正文相应数字为 2 周消除率 18.21% 对 10.83%、3 周 20.28% 对 11.67%、4 周 18.66% 对 10.27%，方向一致，这部分是全文最稳的。摘要另写 "Reactive astrocyte staining was increased at 2 and 4 weeks after ONC"，而正文给出的显著时点是 1 周（"P = 0.0167"）、2 周（"P < 0.0001"）、4 周（"P = 0.0010"）三个，摘要漏掉了 1 周——这不是致命错误，但同一篇文章对同一组 P 值的时点选择在摘要与正文之间不一致，说明摘要不是从结果段逐条核出来的。摘要写 "TrkB was reduced with changes in the major trafficking proteins"，正文的 TrkB 只在 4 周显著、整体 P = 0.0363，Rab5 无变化，而摘要用"trafficking proteins"统称，掩盖了 Rab5 阴性与 Rab7/Rab11 阳性并存的结构。

### 无法核实（需补充材料）

Fig. 4 各时间点的确切组别与配对方式；Fig. 4H 对照组是否为 4 周 NC；Ndfip1 的校正后 P 值；初始自噬泡在 3 天的实际统计量；Fig. 2 与 Fig. 3–9 的星号—P 映射是否另有说明；原始成像数据与计数表；伦理批号；资助与利益冲突；ARRIVE 清单——正文与图注均无，本批判无法核实。

## 版本与同行评审状态

本文所据文本为 PMC 正文 HTML，不是出版方 PDF 排版版，因此没有页码、没有期刊页眉页脚，无法从版式判断所读是出版方定稿还是接收稿。元数据中没有 peer_reviewed 字段，无法据此确认评审状态；正文也没有任何关于审稿流程、审稿人或编辑的说明，期刊采用的评审类型（开放评审、单盲或未声明）在本篇文本中无从判断。全文未提及预印本、勘误、更正或版本更新。可以确认的只有 DOI 10.1167/iovs.61.10.55 与 2020 年的卷期信息；至于是否存在后续更正或补充材料更新，无法核实。

DeepSeek
