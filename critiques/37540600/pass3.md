# TCF-1 调控不同组织中淋巴组织诱导细胞的函数而非发育（*Cell Reports*，2023）
证据基础：全文（*Cell Reports*，2023；DOI: 10.1016/j.celrep.2023.112924）

## 第三遍：报告规范与可复现性

### 图注的样本量给得比多数论文细，但内部有错位

以 Fig. 5 的图注为例："mean ± SD; n = 3 in (E), n = 4 in (G), and n = 7–9 in (H)"，而同一图注又写 "Data are representative of at least three independent experiments (C–H)"。当 n = 3 时，"至少三次独立实验"与"三只小鼠"在数值上无法区分，读者不知道 3 是实验次数还是动物数。Fig. 4 的图注则写 "n = 15–16 in (B), 2–4 in (C)–(D), and 10–15 in (E)"——同一张图里样本量从 2 跨到 16，却没有说明哪些面板是流式比例、哪些是绝对计数，n 的含义随面板变化。

### 动物实验的报告要素缺口明显

在所据文本中，找不到动物伦理批准号、批准机构、饲养条件（SPF 与否）、饲料、运输与适应期、安乐死方式、随机化与盲法说明。STAR Methods 的 "Experimental model and subject details" 只交代了 Tcf7 条件等位基因的来源（UC Davis KOMP，ES 细胞打靶后注射 C57BL/6 囊胚）、VavCre/RorcCre/CreERT2 的杂交方式与他莫昔芬给药。对一篇以"PP 数目"为主要终点的论文，PP 计数是否盲法尤其重要：PP 在解剖显微镜下肉眼可数，知道基因型的研究者很容易在边界病例上产生偏差。按 ARRIVE 2.0 的关键项逐条对照，本文缺失的正是随机化、盲法与样本量依据三项。

### 数据开放，代码不开放

Data and code availability 一节写 "The RNA-Seq, DNase-Seq, ChIC-Seq and scRNA-Seq datasets have been deposited ... under the accession number GSE190302"，四类数据都给了登录号，这是合格的；但同一节的标题包含 "code"，正文却只字未提分析代码。轨迹、聚类、差异表达与 ChIC-seq 峰调用的参数散落在 STAR Methods 里，读者若想复算，仍需自行重写。考虑到本文核心结论依赖"PP LTi 与 siLP LTi 表达谱不同"这一比较，而该比较对标准化与批次校正高度敏感，代码缺失实质影响可复现性。

### 关键资源表做得规范，但引物与探针不完全

重复资源表给出了抗体克隆号与 RRID（如 anti-CD117 BUV395 2B8，Cat# 564011；anti-PLZF Alexa Fluor 647 R17-809，Cat# 563490），符合 Cell Press 的要求。但正文提到的基因分型引物、qPCR 引物与 ChIC-seq 建库接头若只列在补充表内，正文没有索引指向具体表号；ChIC-seq 与 DNase-seq 的文库构建细节也仅有概述。对机制类论文，这些细节决定了别人能否重复出"modest binding"这一关键观察。

### 结构与行文的可取与可改之处

文章把 Limitations 单列在 Discussion 末尾，明确写出"不能断定 PP 缺陷仅由 Lta 降低所致"以及"条件敲除与 germline KO 的差异未解"，这在同类论文中属于诚实做法。问题在于紧接着的一句 "Nevertheless, these limitations should not alter the main conclusions of our current study"——作者自己列出了可能动摇结论的两种情形，却用一句话宣布它们不影响结论，缺少论证。另有多处缩写首次出现未展开（rChILPs、EILP、LTiP），"LTi-like"与"LTi"混用，"Tcf7fl/flVavCre"与"Tcf7fl/fl-VavCre"两种写法并存。

### 统计报告的粒度

全文以星号呈现显著性，几乎不写精确 P 值；少数地方（如 "****p < 0.0001"）只有阈值没有数值。没有效应量与置信区间，也没有说明方差齐性与正态性是否检查过。对 Fig. 1A 中"LTiP 比例与绝对数升高"这类反直觉结果，给出倍数变化与区间比给星号更有说服力。作者声明使用 Prism 7，但未说明是否对多面板、多时间点的比较做过整体校正。

## 版本与同行评审状态

所据文本为 PMC 全文，对应 *Cell Reports* 的期刊版本，含 SUMMARY、INTRODUCTION、RESULTS、DISCUSSION（内含 Limitations of the study）、STAR★METHODS、Supplementary Material、DECLARATION OF INTERESTS 与参考文献。文本中未见投稿、修回、接受日期，未见公开的评审意见、作者回复或编辑决定信；评审轮次与审稿人身份无法确认。文中未出现预印本声明，也未见更正或撤稿记录，相关状态无法核实。正文多处引文位置显示为空方括号（如 "as previously reported by" 后），属全文抽取时上标编号丢失，不宜据此判断原文缺引。DOI 为 10.1016/j.celrep.2023.112924，与文本一致。

DeepSeek
