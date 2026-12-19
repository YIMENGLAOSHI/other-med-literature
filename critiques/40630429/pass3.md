# 血管平滑肌细胞：动脉粥样硬化的治疗靶点（*Reviews in Cardiovascular Medicine*，2025）
证据基础：全文（*Reviews in Cardiovascular Medicine*，2025；DOI: 10.31083/rcm28240，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 希腊字母与上下标大面积丢失，导致多个分子名不可读

本批判所据文本中，多处的希腊字母与上下标缺失。缩写表里写 "NF-B, nuclear transcription factor kappa B"——正文与缩写的对应关系说明这个 B 应当是 κB，但排版后只剩 B；"TGF-, transforming growth factor-" 同样丢了 β；Table 1 里写 "17-estradiol"，而正文讨论的是 17β-雌二醇；缩写表的 "CTH-HS, cystathionine gamma-lyase-hydrogen sulfide" 应当是 H₂S（硫化氢），下标丢失后变成一个不存在的缩写；"TRPV 1" 在 C 与 1 之间多了一个空格。

这些失真是系统性的，因此很难判断究竟是原刊排版如此，还是文本抽取造成。但无论哪种，后果一致：读者按字面检索 "17-estradiol" 或 "NF-B" 都不容易找到对应文献，"CTH-HS" 更是无法还原。综述的可核查性依赖于分子名的准确性，而这一层在本文里是受损的。

同一类问题还有一处属于拼写而非符号：Background 一节写 "at least 50% of the foam cells in atherosclerotic plagues are derived from VSMCs"，"plagues"（瘟疫）应为 "plaques"（斑块）。这个词在动脉粥样硬化文献里出现频率极高，出现在综述的首段，说明成稿未经过一次逐句校对。

### 缩写表与正文对不上

文末 "Abbreviations" 一节收了数十条，其中包括 CTBP1-AS2（C-terminal binding protein 1 antisense RNA 2）、P2RY12、CTSS（cathepsin S）、TRPV1 等相当专门的条目。这些条目在正文中出现的位置很少，有的只在一句话里被提到一次。

反过来，正文里使用频率最高的两个缩写——AS（atherosclerosis）与 VSMC（vascular smooth muscle cell）——没有进入缩写表。它们在正文首次出现处有定义（"Atherosclerosis (AS), a chronic inflammatory disease"、"Vascular smooth muscle cells (VSMCs), endothelial cells, and macrophages"），因此不影响阅读；但一张把冷门缩写全收、把核心缩写漏掉的表，说明它的生成方式是机械的（可能直接从某一节的用词表导出），而不是按"首次出现处定义、表内汇总"的规范整理。

还有一处术语不一致：正文里 "ANG II" 与 "Ang II" 交替出现（Table 1 用 "ANG II"、部分段落用 "Ang II"），而血管紧张素 II 的规范缩写是 Ang II。

### 摘要的"结构化"外壳与不可读的正文

摘要分三段：Background、Main Body、Conclusion。这个外壳是结构化的，但 Main Body 一段里塞进了五个主题的长句："Foam cell formation promotes … The VSMC phenotype, switching from contractile to other forms, is important … VSMC proliferation, migration, and apoptosis affect the stability … However, apoptosis can accelerate plaque rupturing … The autophagy of VSMCs has a protective influence … However, increased autophagy of VSMCs in the late stages …"。整段没有分段，每句都在切换主题。

Conclusion 一段与正文第 7 节 "Conclusion" 的内容高度重叠：两处都按"泡沫细胞、表型转换、增殖迁移、凋亡、自噬"五个主题各写一句，结尾都落在"有助于识别新靶点与新方向"。也就是说，读者在摘要、结论、以及第 8 节的引言性句子中会三次读到同一份主题清单。

### 六张图的来源标注同一句话，缺少许可与数据说明

六张图的图注都以 "Created by Figdraw." 结尾。Figdraw 是一个在线示意图绘制平台，标注来源是这个平台的使用惯例，这一点作者做到了。

缺的是三样：其一，图注没有说明图中所画的通路各自依据哪些文献（对综述示意图，这是让读者回溯的唯一线索）；其二，图注没有交代该图是否改编自他人已发表的图（若是改编，需要原出版方的许可声明）；其三，六张图全部是概念图，没有一张把不同研究的结论并列呈现（例如按物种、模型、斑块分期分层的汇总图），因此图在证据层面是零负载的。

Table 1 的情况前面已述：References 列全部写作 "Ref."，正文引用形式为 "(Table 1, Ref.)"。"Ref." 这个占位符在正式发表版本里不应存在——它意味着这张表的每一行都没有指向具体文献，而这张表是全文唯一的证据汇总。

### 作者贡献声明显示确实做过检索，因此检索策略更应公开

`Author Contributions` 写 "LNZ, LZ, DSL: conceptualization, literature retrieval, writing-original draft. SYZ, XL, JGZ: conceptualization, writing-review and editing. … FZH, QBP, JL: reviewing important intellectual content of the manuscript and designing the figures and tables."

"literature retrieval" 被单列为一项贡献，说明文献的检索与筛选确实发生过、并且被视为一项实质工作。既然如此，把检索的数据库、时间窗与关键词写进方法或补充材料，成本很低，收益是把"全面综述"从自我评价变成可核查的事实。目前的处理是：承认做过检索，但不披露怎么检索。

`Ethics Approval and Consent to Participate` 一节写 "Not appl…"（应为 Not applicable），这一项对综述是恰当的。`Funding` 与 `Conflict of Interest` 两节在文本中存在，但本批判未能读到其完整内容，因此资助来源与利益冲突无法核实。

### 可复现性：综述的"复现"意味着什么

对原始研究，可复现意味着他人能重做实验；对综述，可复现意味着他人按同样的检索与纳排标准能得到同样的文献集，并据此判断作者的取舍是否合理。

按这个标准，本文的可复现性接近于零：没有检索式、没有时间窗、没有纳排标准、没有文献计数、表格无出处、图中通路无文献指向。读者能做的只有相信作者的判断，而作者为这个判断提供的可核查线索，只有一份按主题排列的参考文献列表——在本批文本里，这份列表只剩文献标题，期刊、年份与卷页均未保留。

### 无法核实（需补充材料）

检索数据库、检索式与时间范围；纳入与排除的文献标准；参考文献总数与各节分布；Table 1 每一行的原始出处（References 列的 "Ref." 所指）；六张示意图所依据的文献与改编许可；希腊字母与上下标在原刊中的实际形态；Funding 与 Conflict of Interest 的完整内容；同行评审的具体形式。以上在可见文本中均未提供，本批判无法核实。

## 版本与同行评审状态

本文元数据中没有 peer_reviewed 字段，所据文本是 PMC 正文 HTML，不是出版方 PDF 排版版，因此没有页码、没有期刊页眉页脚，也无法从版式判断所见是出版方定稿还是接收稿。文本中没有出现任何同行评审信息——既没有致谢审稿人的段落，也没有评审报告可获取的说明，因此该刊对本文采用何种评审形式（单盲、双盲或发表评审记录）无法核实；可以确认的只是文本保留了该刊体例要求的 "Ethics Approval and Consent to Participate"（内容为 Not applicable）、"Author Contributions"、"Funding"、"Conflict of Interest" 等小节，说明稿件经过了期刊的格式与编辑流程。正文中未见预印本、勘误、更正或版本更新的文字；本批判所据文本的参考文献列表只剩文献标题，期刊名、年份与卷页均未保留，因此无法据此判断本文引用的时效性，也无法核实"最新研究"这一说法。资助与利益冲突的完整内容在本批文本中不可读，相应信息无法核实。

DeepSeek
