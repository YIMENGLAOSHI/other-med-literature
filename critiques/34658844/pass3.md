# 丰富环境可预防手术引起的持续性神经抑制与认知功能障碍（*Frontiers in Aging Neuroscience*，2021）
证据基础：全文（*Frontiers in Aging Neuroscience*，2021；DOI: 10.3389/fnagi.2021.744719，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复核性

### 全文没有一处交代动物的性别

"Animals" 一节写 "Adult (3-month-old) and aged (14-month-old) C57BL/6 mice were provided by the Laboratory Animal Center of Sun Yat-sen University"，随后只写了饲养温度、湿度、光周期与自由进食，没有任何一句提到性别。这一点在本文尤其突兀：同一课题组 2022 年发表的那篇小胶质细胞论文明确写道 "only male mice (8–10 weeks old) were included in this study"，说明作者知道该写；而本文的丙泊酚麻醉敏感性、术后炎症反应、丰富环境的效应都已知存在性别差异。缺这一项，读者无法判断结果适用于哪一性别，也无法判断是否混用了雌雄（若混用而未作性别因素分析，方差中会多出一个未控制的主效应）。性別是 ARRIVE 指南的必报项，这一缺失属于实质性的报告缺陷。

### 伦理声明用的是模板句，与动物实验的性质不符

"Ethics Statement" 写 "The animal study was reviewed and approved by the Institutional Animal Care and Use Committee of Sun Yat-sen University. Written informed consent was obtained from the owners for the participation of their animals in this study."。后半句是期刊为涉及私有动物的研究准备的模板，用在 SPF 动物中心提供、由课题组饲养的小鼠身上并不成立——实验动物没有"所有者"可言，也无从签署知情同意。这类模板残留虽然常见，但它出现在伦理声明这一最需要准确的板块里，会削弱读者对整份声明的信任。声明同时缺少伦理批号。

### 颅窗尺寸与成像条件自相矛盾

"Surgical Preparation for Imaging Awake, Head-Restrained Mice" 一节写 "A small skull region (∼0.2 mm in diameter) was located over the prelimbic cortex"，随后写 "a small piece of skull overlying the prelimbic cortex of interest and replace it with a square glass coverslip (approximately the same size as the skull being removed)"。0.2 mm 的骨窗约等于两根毛细血管的宽度，无法容纳 25× 物镜下的成像视野，更无法"replace with a square glass coverslip"；常规清醒小鼠颅窗的直径在 2–4 mm 量级。这几乎肯定是一处单位错误（应为 ∼2 mm），但它出现在方法的关键参数上：任何按字面复现的人都会失败。同一段还有 "Glue to the skull to cover the exposed cortex and reduce brain motion" 这样的残句，主语与动词都不完整。

### 摘要与正文在"改善认知"上互相拆台

摘要写 "the enriched environment (EE) completely prevented both the prolonged neural inhibition and neuroinflammation, and improved cognitive function in the aged mice"。正文的结论段写的是 "although EE was not an effective way to improve the cognitive function in adult and aged mice, EE completely prevented the aggravation of cognitive impairment induced by the surgery in the aged mice"。两句话对同一事实给出不同方向：正文说 EE 不能改善老年鼠的认知，摘要说 EE 改善了认知。考虑到作者在正文里特意用一整段解释"EE 的好处不可能只是提高神经活动"（并区分了"预防"与"改善"两种机制），摘要的这处表述更像是疏漏，但它恰恰是读者最先读到的内容。

### 统计描述不统一，图注普遍缺 n

统计一节写 "A value of P ≤ 0.05 was considered statistically significant"，图注一律写 "*P < 0.05"，两处不等号方向不同。P 值的报法也在两套之间：有的报到四位小数（"P = 0.0079"、"P = 0.0085"、"P = 0.0244"），有的只给阈值（"P < 0.0001"）。Figure 1、Figure 3、Figure 6 的图注都没有写每组动物数，只有 Figure 2 与 Figure 4 因为涉及细胞数而写得很详细（"n = 323 cells from 5 mice"）。这种不对称本身透露了作者的关注点：细胞层面的 n 被反复强调，动物层面的 n 被省略，而后者才是统计推断的正确单位。

### 基金信息中出现脱敏标记

"Funding" 一节末尾写 "Shanghai Science and Technology Experimental Animals Project ([手机号已隐去] to LZ)"。这显然是文本抽取时的自动脱敏，把一串类似电话号码的数字替换掉了，原文该处应是项目编号。这一处不影响科学判断，但它提醒读者：本批判所据的文本在数字型字段上并不可靠，任何引用基金编号的行为都应回到出版方版本核对。

### 值得肯定的报告要素

按 Frontiers 体例，本文的报告板块是齐的：Data Availability、Ethics Statement、Author Contributions（分工具体到谁做双光子、谁做免疫染色、谁做 qPCR、谁做行为）、Conflict of Interest、Funding 都有；讨论末尾单列 "There are several limitations in this study"，列出三条：EE 的环境成分与自愿运动成分无法拆分、只测了 Iba1 数量与细胞因子而没测形态与运动性、跨物种外推需谨慎。这三条都切中要害，尤其是第一条——EE 笼里同时有跑轮、玩具、隧道与每三天更换的布置，运动量与认知刺激混在一起，而运动本身对神经炎症与认知有独立效应，作者主动点出这一点，比把它藏起来要好。方法部分对丙泊酚剂量、手术步骤、探查顺序、缝合材料、保温温度、成像参数（920 nm、10–40 mW、2 Hz、512×512、120 帧）都写得足够具体，具备可操作性。

### 语言与修辞

"Strikingly" 在结果段出现三次（小胶质细胞密度、术后升高、EE 的预防效应），讨论中还有一处。单次使用无妨，反复使用会让读者以为每一处都是意外发现，而实际上这些结果都在作者的预期之内（讨论开头就把它们串成了预设的机制链）。另一处值得记录的表述是 "the aging in the brain is essentially a decline in the brain's ability to cope with external changes"——用 "essentially" 给一个 14 月龄小鼠的实验现象下本质性定义，语气强于数据。

## 版本与同行评审状态

本文文本取自 PMC 正文 HTML，非出版方 PDF 排版版，因此没有页码、没有期刊页眉页脚，无法凭版式判断所见是出版方定稿还是接收后未排版的稿件。正文未交代该刊的同行评审模式（Frontiers 系列通常提供开放评审选项，但是否在本文采用、审稿报告是否公开，文本中未见），评审过程无法核实。文中未见预印本声明、勘误或版本更新说明；考虑到本文摘要与正文在"EE 是否改善认知"上存在方向性出入，若后续有更正，本批判所据文本无法反映，此项无法核实。可以确认的是文章具备伦理声明、作者贡献、基金、利益冲突与数据可得性等板块，并带有 "Publisher's Note"，构成 Frontiers 正式发表版本的常规结构。

DeepSeek
