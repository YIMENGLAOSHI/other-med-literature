# 普通拟杆菌经丁酸–TGF-β1/MAPK 通路缓解心力衰竭（*Journal of Advanced Research*，2025）
证据基础：全文（*Journal of Advanced Research*，2025；DOI: 10.1016/j.jare.2025.09.057）

## 第三遍：写作、报告规范与可复现性

### 三类组学数据没有任何登录号

本文同时产生了 16S rRNA 测序（60 例患者、30 例对照、若干批小鼠）、心脏转录组（每组 3 只）与靶向 SCFA 代谢组（人血清、鼠血浆与粪便）。全文没有 Data availability 段落，没有 SRA/PRJNA、GEO 或 MetaboLights 编号，也没有把原始数据作为补充文件提供；Methods 只写测序与代谢组由 Metware、上海 Applied Protein Technology、Smartgenomics 完成，流程细节"见 Supplementary Part 1/2"。对这些数据，第三方能做的只有读图，无法重算多样性指数、差异基因或 SCFA 定量。以本文的结论高度依赖组学结果而言，这是最实质的复现障碍。

### 图号引用出现成串的占位残留

正文多处写成"（Fig. 4, Fig. 4）""（Fig. 5, Fig. 5）""（Fig. 3C-3E）"，同一句里图号重复而没有任何具体面板；Fig. 2 的描述又出现"as shown in Fig. 2, Fig. 2, in the Masson-stained sections"。更实质的问题是面板错配：正文写"the fractional shortening (FS) and ejection fraction (EF) ... were significantly lower ... (Fig. 2B)"，而 Fig. 2 的图注把 B 指派给 BNP 与 NT-proBNP、把超声放在 C。读者按正文查图会看到错误的指标。这类错误在图注、正文、补充图之间反复出现，说明校样阶段没有做图号与面板的逐条核对。

### 一处把小鼠写成大鼠

讨论写 "Our study provides the first evidence that B. vulgatus can improve cardiac function by elevating butyric acid levels in HF rats"。全文动物均为 C57BL/6 小鼠，没有大鼠实验。同一段前文还写"the first to determine that B. vulgatus has the ability to improve HF"，"first"在摘要、讨论首段与结论段各出现一次，措辞层层加码，而实验只覆盖两个急性损伤模型。

### 术语与单位不统一

丁酸在不同段落写作 butyric acid、butyrate、BA，缩写表里"BA"既指 butyric acid 又可能与其他条目冲突；样本类型在"serum"（人）与"plasma"（鼠）之间切换，方法学上二者不可互换，文中未说明是否分别处理；菌名有时斜体有时正体；"Bacteroides"在属水平与"B. vulgatus"在种水平混用，而 16S 的物种级判定精度有限。基线表中 GA 的单位写作 g/dL，数值 36.600 与 16.440 都超出糖化白蛋白的常规范围，方法节亦未说明检测平台。这类问题单独看是编辑层面的，但对一个把"丁酸浓度"作为核心变量的研究，单位与标本类型直接关系到可比较性。

### 人体研究的报告规范缺项

这是一项横断面加两年随访的观察性研究，按 STROBE 应报告：样本量的估算依据、受试者招募流程（连续还是便利抽样）、失访人数、随访方式与结局判定者、混杂因素的校正策略。文中给出的是入排标准、随访时点（6、12、18、24 个月，电话询问）与终点定义（全因死亡），缺的是招募流程、失访与切点选择的预先设定。前瞻性随访但未见注册号或分析计划，属于回顾性分析框架下的前瞻采样，报告时应说明这一点，否则读者会误以为切点与主要终点是事先锁定的。

### 动物实验的报告规范缺项

按 ARRIVE 对照：品系、性别（雄性 C57BL/6，约 20 g）、SPF 环境、来源（北大医学部实验动物科学部）、麻醉与处死方式都有交代，随机分组也写了"at random"；缺的是每组例数的依据（一律 5 只）、超声与组织学判读是否盲法、剔除标准、术后镇痛与 LADCA 结扎的手术成功率、以及抗生素处理对动物体重与肠道屏障本身的影响。抗生素鸡尾酒（万古霉素、新霉素、甲硝唑、氨苄西林，14 天）是强干预，它本身会改变肠道通透性与系统性炎症，这一点在解释 FMT 结果时应作为混杂因素讨论。

### 伦理、资助与声明

人体部分给出伦理批号 2023142X（首都医科大学附属北京安贞医院伦理委员会）、书面知情同意与赫尔辛基宣言声明；动物部分给出 LA2022511（北京大学医学部实验动物伦理委员会）。资助列出七项基金编号，利益冲突声明为无。本文本未见作者贡献声明（CRediT）段落，也未见数据可得性声明；这两项在 Elsevier 期刊属常规要求，可能是抽取缺失，本批判无法确认原文是否包含。

## 版本与同行评审状态

所据文本为 PMC 全文 HTML，对应 *Journal of Advanced Research* 的在线发表版本，含 Introduction、Materials and methods、Results、Discussion、Conclusion、Compliance with ethics requirements、Funding、Declaration of competing interest 与 Supplementary data 各栏。文本未见投稿、修回与接受日期，未见卷号与页码；年份依 DOI（j.jare.2025）推定为 2025 年。文本开头同时出现 Highlights 与一段以 Methods/Results/Conclusion 为小标题的摘要式文字，属结构化摘要的抽取形态，不宜据此判断正文结构重复。该刊的评审报告、轮次与审稿人身份不在文本内，无法核实；是否预印本、有无更正或撤稿，无法核实；期刊分区与影响因子不在文本内，无法核实。Supplementary Part 1/2 与 Fig. S1–S7 的具体内容不在本批判可及范围，相关方法细节无法核实。

DeepSeek
